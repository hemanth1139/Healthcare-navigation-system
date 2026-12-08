"""
Pytest configuration and shared fixtures.
"""

import os
import shutil
import pytest
import asyncio
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from app.config import settings
from app.core.database import Base, get_db
from app.main import app

# Use a separate in-memory SQLite database for testing
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

TestingSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
# ─── DB session factory ───────────────────────────────────────────────────────


@pytest.fixture(scope="session", autouse=True)
def isolate_vector_store(tmp_path_factory):
    """Isolate VectorStore writes during tests so production vector_store.json is never mutated."""
    orig_dir = settings.VECTOR_STORE_DIRECTORY
    test_vs_dir = tmp_path_factory.mktemp("vector_store")
    orig_file = os.path.join(os.path.abspath(orig_dir), "vector_store.json")
    if os.path.exists(orig_file):
        shutil.copy2(orig_file, test_vs_dir / "vector_store.json")
    orig_guide_file = os.path.join(os.path.abspath(orig_dir), "guidelines_store.json")
    if os.path.exists(orig_guide_file):
        shutil.copy2(orig_guide_file, test_vs_dir / "guidelines_store.json")
    settings.VECTOR_STORE_DIRECTORY = str(test_vs_dir)
    import app.rag.pipeline as rag_pipeline
    rag_pipeline._vector_store = None
    rag_pipeline._guidelines_store = None
    yield
    rag_pipeline._vector_store = None
    rag_pipeline._guidelines_store = None
    settings.VECTOR_STORE_DIRECTORY = orig_dir


@pytest.fixture(scope="session", autouse=True)
async def init_db():
    """Create all tables in the test database once per session."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def db_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield a database session and clean up data after each test."""
    async with TestingSessionLocal() as session:
        yield session
        # Roll back to ensure test isolation
        await session.rollback()


@pytest.fixture(autouse=True)
def override_db_dependency(db_session: AsyncSession):
    """Override get_db dependency with test database session."""
    async def _get_test_db():
        yield db_session

    app.dependency_overrides[get_db] = _get_test_db
    yield
    app.dependency_overrides.clear()
