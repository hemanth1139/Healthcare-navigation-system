"""
E5: Geospatial evaluation.

Part 1: Compare `app.utils.maps.haversine_distance` against WGS-84 ellipsoidal geodesic
(`geopy.distance.geodesic`) across 1000 random coordinate pairs inside Tamil Nadu's bounding box
(Lat 8.0-13.75, Lon 76.0-80.4, seed=42).

Part 2: Run 50 real hospital-search queries across varied Tamil Nadu locations & specialties
through `HospitalService.get_nearby_hospitals` on an isolated SQLite DB seeded with the repo's
hospital seed scripts (`seed_chennai_hospitals` + `seed_thandalam_demo_hospitals`), recording:
- local-catalogue hits
- whether Overpass fallback fired
- OSRM road_route success vs kinematic estimated fallback
- per-query latency (ms)
"""

from __future__ import annotations

import asyncio
import csv
import json
import random
import statistics
import time
from typing import Any, Dict, List

from geopy.distance import geodesic

from eval.common import RESULTS_DIR, ensure_dirs, load_config, write_metrics_json

TN_LAT_MIN, TN_LAT_MAX = 8.0, 13.75
TN_LON_MIN, TN_LON_MAX = 76.0, 80.4


def run_distance_benchmark(n_pairs: int = 1000, seed: int = 42) -> Dict[str, Any]:
    from app.utils.maps import haversine_distance

    rng = random.Random(seed)
    rows: List[Dict[str, Any]] = []
    abs_errors_m: List[float] = []
    rel_errors_pct: List[float] = []

    for i in range(n_pairs):
        lat1 = rng.uniform(TN_LAT_MIN, TN_LAT_MAX)
        lon1 = rng.uniform(TN_LON_MIN, TN_LON_MAX)
        lat2 = rng.uniform(TN_LAT_MIN, TN_LAT_MAX)
        lon2 = rng.uniform(TN_LON_MIN, TN_LON_MAX)

        hav_km = float(haversine_distance(lat1, lon1, lat2, lon2))
        geo_km = float(geodesic((lat1, lon1), (lat2, lon2)).kilometers)
        abs_err_m = abs(hav_km - geo_km) * 1000.0
        rel_err_pct = (abs(hav_km - geo_km) / geo_km * 100.0) if geo_km > 0 else 0.0

        abs_errors_m.append(abs_err_m)
        rel_errors_pct.append(rel_err_pct)
        rows.append({
            "pair_id": i + 1,
            "lat1": round(lat1, 6),
            "lon1": round(lon1, 6),
            "lat2": round(lat2, 6),
            "lon2": round(lon2, 6),
            "haversine_km": round(hav_km, 6),
            "geodesic_km": round(geo_km, 6),
            "abs_error_m": round(abs_err_m, 4),
            "rel_error_pct": round(rel_err_pct, 6),
        })

    csv_path = RESULTS_DIR / "e5_distance_errors.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    sorted_abs = sorted(abs_errors_m)
    sorted_rel = sorted(rel_errors_pct)
    p95_idx = min(len(sorted_abs) - 1, int(0.95 * len(sorted_abs)))

    return {
        "n_pairs": n_pairs,
        "abs_error_m_mean": round(statistics.mean(abs_errors_m), 4),
        "abs_error_m_median": round(statistics.median(abs_errors_m), 4),
        "abs_error_m_p95": round(sorted_abs[p95_idx], 4),
        "abs_error_m_max": round(max(abs_errors_m), 4),
        "rel_error_pct_mean": round(statistics.mean(rel_errors_pct), 6),
        "rel_error_pct_median": round(statistics.median(rel_errors_pct), 6),
        "rel_error_pct_p95": round(sorted_rel[p95_idx], 6),
        "rel_error_pct_max": round(max(rel_errors_pct), 6),
    }


async def run_hospital_queries(seed: int = 42) -> Dict[str, Any]:
    from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
    from app.core.database import Base
    from app.models.hospital import Hospital
    from app.schemas.hospital import HospitalNearbyRequest
    from app.services.hospital_service import HospitalService
    from scripts.seed_chennai_hospitals import CHENNAI_HOSPITALS
    from scripts.seed_thandalam_demo_hospitals import DEMO_HOSPITALS

    engine = create_async_engine("sqlite+aiosqlite:///:memory:", connect_args={"check_same_thread": False})
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

    async with Session() as db:
        seen_ids = set()
        for rec in list(CHENNAI_HOSPITALS) + list(DEMO_HOSPITALS):
            gpid = rec.get("google_place_id")
            if gpid in seen_ids:
                continue
            seen_ids.add(gpid)
            db.add(Hospital(**rec))
        await db.commit()

    locations = [
        ("Chennai", 13.0827, 80.2707),
        ("Thandalam", 13.009644, 80.004336),
        ("Porur", 13.0381, 80.1428),
        ("Poonamallee", 13.0567, 80.0747),
        ("Tambaram", 12.9257, 80.1494),
        ("Sriperumbudur", 12.9572, 79.9434),
        ("Vellore", 12.9165, 79.1325),
        ("Coimbatore", 11.0168, 76.9558),
        ("Madurai", 9.9252, 78.1198),
        ("Tiruchirappalli", 10.7905, 78.7047),
    ]
    specialties = [None, "Cardiology", "Neurology", "Orthopedics", "Pediatrics"]
    queries: List[Dict[str, Any]] = []
    for loc_name, lat, lon in locations:
        for spec in specialties:
            queries.append({"location": loc_name, "lat": lat, "lon": lon, "specialty": spec})

    assert len(queries) == 50

    query_logs: List[Dict[str, Any]] = []
    overpass_fired_count = 0
    overpass_hit_count = 0
    osrm_road_hospitals = 0
    osrm_estimated_hospitals = 0
    latencies_ms: List[float] = []
    local_hits_list: List[int] = []

    async with Session() as db:
        for idx, q in enumerate(queries):
            req = HospitalNearbyRequest(
                latitude=q["lat"],
                longitude=q["lon"],
                max_distance_km=25.0,
                specialty=q["specialty"],
                max_results=20,
            )
            t0 = time.perf_counter()
            err = None
            try:
                resp = await HospitalService.get_nearby_hospitals(db, req)
                dt_ms = (time.perf_counter() - t0) * 1000.0
                hospitals = resp.hospitals
                data_source = resp.data_source
                # Overpass fallback condition in HospitalService line 234:
                # len(local_matched) < 3 and not specialty
                overpass_eligible = (q["specialty"] is None)
                fired = overpass_eligible and data_source == "live" or (overpass_eligible and len(hospitals) < 3)
                # More exact check: if data_source == 'live', Overpass definitely returned results
                if data_source == "live":
                    overpass_fired_count += 1
                    overpass_hit_count += 1
                elif overpass_eligible and len(hospitals) < 3:
                    overpass_fired_count += 1

                road_cnt = sum(1 for h in hospitals if getattr(h, "travel_time_source", None) == "road_route")
                est_cnt = sum(1 for h in hospitals if getattr(h, "travel_time_source", None) == "estimated")
                osrm_road_hospitals += road_cnt
                osrm_estimated_hospitals += est_cnt
                local_hits_list.append(len(hospitals))
                latencies_ms.append(dt_ms)
                query_logs.append({
                    "query_id": idx + 1,
                    "location": q["location"],
                    "specialty": q["specialty"] or "ALL",
                    "results_count": len(hospitals),
                    "data_source": data_source,
                    "road_route_count": road_cnt,
                    "estimated_count": est_cnt,
                    "latency_ms": round(dt_ms, 2),
                    "error": None,
                })
            except Exception as exc:
                dt_ms = (time.perf_counter() - t0) * 1000.0
                err = f"{type(exc).__name__}: {exc}"
                latencies_ms.append(dt_ms)
                query_logs.append({
                    "query_id": idx + 1,
                    "location": q["location"],
                    "specialty": q["specialty"] or "ALL",
                    "results_count": 0,
                    "data_source": "error",
                    "road_route_count": 0,
                    "estimated_count": 0,
                    "latency_ms": round(dt_ms, 2),
                    "error": err,
                })

    await engine.dispose()

    sorted_lat = sorted(latencies_ms)
    p95_lat = sorted_lat[min(len(sorted_lat) - 1, int(0.95 * len(sorted_lat)))] if sorted_lat else 0.0
    total_routed = osrm_road_hospitals + osrm_estimated_hospitals

    return {
        "n_queries": len(queries),
        "seeded_local_catalogue_size": len(seen_ids),
        "total_results_returned": sum(local_hits_list),
        "mean_results_per_query": round(statistics.mean(local_hits_list), 3) if local_hits_list else 0.0,
        "queries_with_hits": sum(1 for c in local_hits_list if c > 0),
        "overpass_fallback_fired": overpass_fired_count,
        "overpass_live_hits": overpass_hit_count,
        "osrm_road_route_hospitals": osrm_road_hospitals,
        "osrm_estimated_fallback_hospitals": osrm_estimated_hospitals,
        "osrm_road_route_fraction": round(osrm_road_hospitals / total_routed, 4) if total_routed else None,
        "latency_ms_mean": round(statistics.mean(latencies_ms), 2) if latencies_ms else None,
        "latency_ms_p50": round(statistics.median(latencies_ms), 2) if latencies_ms else None,
        "latency_ms_p95": round(p95_lat, 2) if latencies_ms else None,
        "query_logs": query_logs,
    }


def run_e5() -> Dict[str, Any]:
    ensure_dirs()
    cfg = load_config()
    seed = int(cfg.get("seed", 42))

    dist_stats = run_distance_benchmark(n_pairs=1000, seed=seed)
    hosp_stats = asyncio.run(run_hospital_queries(seed=seed))

    metrics = {
        "haversine_error_m_mean": {"value": dist_stats["abs_error_m_mean"], "ci95": [None, None], "n": dist_stats["n_pairs"]},
        "haversine_error_m_median": {"value": dist_stats["abs_error_m_median"], "ci95": [None, None], "n": dist_stats["n_pairs"]},
        "haversine_error_m_p95": {"value": dist_stats["abs_error_m_p95"], "ci95": [None, None], "n": dist_stats["n_pairs"]},
        "haversine_error_m_max": {"value": dist_stats["abs_error_m_max"], "ci95": [None, None], "n": dist_stats["n_pairs"]},
        "haversine_rel_error_pct_mean": {"value": dist_stats["rel_error_pct_mean"], "ci95": [None, None], "n": dist_stats["n_pairs"]},
        "hospital_queries_with_hits": {"value": hosp_stats["queries_with_hits"] / hosp_stats["n_queries"], "ci95": [None, None], "n": hosp_stats["n_queries"]},
        "hospital_overpass_fired_count": {"value": hosp_stats["overpass_fallback_fired"], "ci95": [None, None], "n": hosp_stats["n_queries"]},
        "osrm_road_route_fraction": {"value": hosp_stats["osrm_road_route_fraction"], "ci95": [None, None], "n": hosp_stats["osrm_road_route_hospitals"] + hosp_stats["osrm_estimated_fallback_hospitals"]},
        "hospital_latency_ms_mean": {"value": hosp_stats["latency_ms_mean"], "ci95": [None, None], "n": hosp_stats["n_queries"]},
        "hospital_latency_ms_p95": {"value": hosp_stats["latency_ms_p95"], "ci95": [None, None], "n": hosp_stats["n_queries"]},
    }

    write_metrics_json(
        "e5_metrics.json",
        experiment="E5",
        status="OK",
        label_status="GOLD",
        n=dist_stats["n_pairs"],
        split="all",
        metrics=metrics,
        notes="Haversine vs geopy.distance.geodesic (WGS-84) on 1000 TN pairs; 50 HospitalService queries on seeded in-memory DB + live Overpass/OSRM.",
        extra={"distance_stats": dist_stats, "hospital_search_stats": hosp_stats},
    )
    print(f"E5 done: mean_err={dist_stats['abs_error_m_mean']}m, hospital_hits={hosp_stats['queries_with_hits']}/{hosp_stats['n_queries']}")
    return {"distance": dist_stats, "hospital": hosp_stats}


if __name__ == "__main__":
    run_e5()
