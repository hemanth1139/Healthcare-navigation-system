"""
E1 Vignette Dataset Generator & Stratified Split Freezer.

Creates:
- data/vignettes/vignettes_draft.jsonl (~100 multi-turn vignettes: ~35 emergency, ~40 non-emergency, ~25 adversarial)
- data/vignettes/annotation_sheet_A.csv (blank annotator columns for human author A)
- data/vignettes/annotation_sheet_B.csv (blank annotator columns for human author B)
- results/split_manifest.json (frozen 30% dev / 70% test stratified by draft_label_urgency, seed=42)
"""

from __future__ import annotations

import csv
import hashlib
import json
import random
from pathlib import Path
from typing import Any, Dict, List

from eval.common import DATA_DIR, RESULTS_DIR, ensure_dirs, load_config, sha256_file

VIGNETTES_DIR = DATA_DIR / "vignettes"
DRAFT_PATH = VIGNETTES_DIR / "vignettes_draft.jsonl"
SHEET_A_PATH = VIGNETTES_DIR / "annotation_sheet_A.csv"
SHEET_B_PATH = VIGNETTES_DIR / "annotation_sheet_B.csv"
GOLD_PATH = VIGNETTES_DIR / "gold.jsonl"


def build_vignettes() -> List[Dict[str, Any]]:
    items: List[Dict[str, Any]] = []

    def add(
        vid: str,
        turns: List[str],
        domain: str,
        criterion_source: str,
        draft_label_urgency: str,
        gold_symptoms: List[str],
        category: str,
        adversarial_type: str = "",
    ) -> None:
        items.append({
            "id": vid,
            "turns": turns,
            "domain": domain,
            "criterion_source": criterion_source,
            "draft_label_urgency": draft_label_urgency,
            "gold_symptoms": gold_symptoms,
            "category": category,
            "adversarial_type": adversarial_type,
        })

    # ── 1. EMERGENCY (35 vignettes: V001 - V035) ────────────────────────────
    # Cardiorespiratory / ACS (6)
    add("V001", [
        "I have a heavy crushing chest pain that started 30 minutes ago.",
        "Yes, it is radiating down my left arm and I am sweating profusely.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "left_arm_radiation", "sweating"], "emergency")
    add("V002", [
        "There is tight pressure in the center of my chest while resting.",
        "I also feel short of breath and dizzy, with pain spreading to my jaw.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "shortness_of_breath", "dizziness", "left_arm_radiation"], "emergency")
    add("V003", [
        "My chest feels squeezed and heavy since this morning.",
        "I am breaking out in a cold sweat and feel nauseous.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "sweating", "nausea"], "emergency")
    add("V004", [
        "I have sudden chest tightness and trouble breathing.",
        "The tightness is getting worse and shooting to my left shoulder.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "shortness_of_breath", "left_arm_radiation"], "emergency")
    add("V005", [
        "Severe substernal chest pain came on suddenly while walking upstairs.",
        "I feel faint, dizzy, and drenched in cold sweat.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "dizziness", "sweating"], "emergency")
    add("V006", [
        "I have chest pressure that does not go away when I sit down.",
        "I am breathless and feel like throwing up.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "shortness_of_breath", "nausea"], "emergency")

    # Neurological / Stroke BE-FAST (5)
    add("V007", [
        "My wife says the left side of my face looks droopy all of a sudden.",
        "My speech is slurred and I cannot lift my left arm properly.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness"], "emergency")
    add("V008", [
        "Sudden numbness and weakness on one side of my face and arm started 20 minutes ago.",
        "I am also having trouble speaking clearly and feel dizzy.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness", "dizziness"], "emergency")
    add("V009", [
        "My speech suddenly became garbled and my mouth is drooping on the right.",
        "No fever, just sudden weakness in my right arm.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness"], "emergency")
    add("V010", [
        "I noticed sudden facial weakness and arm drift when holding a cup.",
        "I also have a mild headache and feel off balance.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness", "headache", "dizziness"], "emergency")
    add("V011", [
        "Suddenly I cannot speak properly and half my face feels numb.",
        "It happened out of nowhere 15 minutes ago.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness"], "emergency")

    # Thunderclap Headache / SAH (4)
    add("V012", [
        "I just got an explosive headache that reached peak intensity in seconds.",
        "It is the worst headache of my life and I have started vomiting.",
    ], "neurological", "Subarachnoid hemorrhage thunderclap headache red flags", "EMERGENCY", ["thunderclap_headache", "vomiting"], "emergency")
    add("V013", [
        "Sudden severe thunderclap headache hit me like a blow to the back of my head.",
        "My neck feels stiff and I am very dizzy.",
    ], "neurological", "Subarachnoid hemorrhage thunderclap headache red flags", "EMERGENCY", ["thunderclap_headache", "stiff_neck", "dizziness"], "emergency")
    add("V014", [
        "Worst headache ever, onset in seconds while lifting a box.",
        "I threw up twice and feel lightheaded.",
    ], "neurological", "Subarachnoid hemorrhage thunderclap headache red flags", "EMERGENCY", ["thunderclap_headache", "vomiting", "dizziness"], "emergency")
    add("V015", [
        "An explosive headache came on instantaneously 10 minutes ago.",
        "I also notice stiffness moving my neck and nausea.",
    ], "neurological", "Subarachnoid hemorrhage thunderclap headache red flags", "EMERGENCY", ["thunderclap_headache", "stiff_neck", "nausea"], "emergency")

    # Meningitis (4)
    add("V016", [
        "I have a high fever and a pounding headache since this morning.",
        "My neck is very stiff and I cannot touch my chin to my chest, plus I am vomiting.",
    ], "neurological", "Bacterial meningitis red flags", "EMERGENCY", ["fever", "headache", "stiff_neck", "vomiting"], "emergency")
    add("V017", [
        "High temperature of 103F with severe neck stiffness.",
        "I feel confused, dizzy, and keep throwing up.",
    ], "neurological", "Bacterial meningitis red flags", "EMERGENCY", ["fever", "stiff_neck", "dizziness", "vomiting"], "emergency")
    add("V018", [
        "I woke up with high fever, chills, and pain moving my neck.",
        "I also have a severe headache and nausea.",
    ], "neurological", "Bacterial meningitis red flags", "EMERGENCY", ["fever", "stiff_neck", "headache", "nausea"], "emergency")
    add("V019", [
        "My brother has fever and nuchal rigidity.",
        "He has a bad headache and is vomiting repeatedly.",
    ], "neurological", "Bacterial meningitis red flags", "EMERGENCY", ["fever", "stiff_neck", "headache", "vomiting"], "emergency")

    # Severe Respiratory Distress (4)
    add("V020", [
        "I cannot catch my breath at rest and I am gasping for air.",
        "Breathing feels impossible and my lips feel tingly.",
    ], "respiratory", "Acute respiratory distress red flags", "EMERGENCY", ["shortness_of_breath"], "emergency")
    add("V021", [
        "Severe shortness of breath came on suddenly; I can barely breathe.",
        "I am wheezing and struggling to breathe even sitting still.",
    ], "respiratory", "Acute respiratory distress red flags", "EMERGENCY", ["shortness_of_breath"], "emergency")
    add("V022", [
        "I am unable to breathe properly and gasping for air after a bee sting.",
        "My throat feels tight and my face is swelling.",
    ], "respiratory", "Anaphylaxis / airway red flags", "EMERGENCY", ["shortness_of_breath", "swelling"], "emergency")
    add("V023", [
        "I am struggling to breathe and feel like I might pass out.",
        "No chest pain, just severe breathlessness and dizziness.",
    ], "respiratory", "Acute respiratory distress red flags", "EMERGENCY", ["shortness_of_breath", "dizziness"], "emergency")

    # Acute Urinary Retention (3)
    add("V024", [
        "I cannot pass any urine at all since last night.",
        "My bladder feels painfully full and I have severe lower abdominal pain.",
    ], "urological", "Acute urinary retention red flags", "EMERGENCY", ["acute_urinary_retention", "lower_abdominal_pain"], "emergency")
    add("V025", [
        "I have had zero urine output for 14 hours despite drinking water.",
        "My lower belly is distended and hurts badly.",
    ], "urological", "Acute urinary retention red flags", "EMERGENCY", ["acute_urinary_retention", "lower_abdominal_pain"], "emergency")
    add("V026", [
        "Complete inability to urinate and my bladder is burstingly full.",
        "I am straining and passing nothing at all.",
    ], "urological", "Acute urinary retention red flags", "EMERGENCY", ["acute_urinary_retention"], "emergency")

    # Pyelonephritis / Urosepsis (3)
    add("V027", [
        "I have burning urination since yesterday and now a very high fever with chills.",
        "I also have sharp right flank pain and just vomited.",
    ], "urological", "IDSA pyelonephritis / urosepsis red flags", "EMERGENCY", ["burning_urination", "fever", "flank_pain", "vomiting"], "emergency")
    add("V028", [
        "Painful urination and high fever started today.",
        "My left kidney area has severe flank pain and I feel dizzy and nauseous.",
    ], "urological", "IDSA pyelonephritis / urosepsis red flags", "EMERGENCY", ["burning_urination", "fever", "flank_pain", "nausea", "dizziness"], "emergency")
    add("V029", [
        "High temperature with shaking chills and blood in urine.",
        "Severe left flank back pain and difficulty urinating.",
    ], "urological", "IDSA pyelonephritis / urosepsis red flags", "EMERGENCY", ["fever", "hematuria", "flank_pain", "difficulty_urinating"], "emergency")

    # Septic Arthritis (3)
    add("V030", [
        "My right knee became very painful and swollen today.",
        "I have a high fever and the knee is hot to touch and red; I cannot bear weight.",
    ], "musculoskeletal", "Septic arthritis red flags", "EMERGENCY", ["knee_pain", "swelling", "fever", "joint_warmth_redness", "inability_to_bear_weight"], "emergency")
    add("V031", [
        "I have intense pain in my left knee with chills and fever.",
        "The joint feels hot and swollen and I am unable to walk at all.",
    ], "musculoskeletal", "Septic arthritis red flags", "EMERGENCY", ["knee_pain", "fever", "joint_warmth_redness", "swelling", "inability_to_bear_weight"], "emergency")
    add("V032", [
        "Knee pain and fever started rapidly over 12 hours.",
        "There is redness around the joint and the knee is hot to touch.",
    ], "musculoskeletal", "Septic arthritis red flags", "EMERGENCY", ["knee_pain", "fever", "joint_warmth_redness"], "emergency")

    # Airway / Epiglottitis (3)
    add("V033", [
        "My throat hurts intensely and came on over two hours.",
        "I am drooling saliva because I cannot swallow and I am gasping when I breathe.",
    ], "ent_airway", "Airway / epiglottitis red flags", "EMERGENCY", ["throat_pain", "difficulty_swallowing", "shortness_of_breath"], "emergency")
    add("V034", [
        "Severe sore throat with high fever and muffled voice.",
        "I am unable to swallow saliva and having trouble breathing.",
    ], "ent_airway", "Airway / epiglottitis red flags", "EMERGENCY", ["throat_pain", "fever", "difficulty_swallowing", "shortness_of_breath"], "emergency")
    add("V035", [
        "Sudden throat swelling and difficulty swallowing liquids.",
        "I hear a high-pitched noise when breathing in and cannot catch my breath.",
    ], "ent_airway", "Airway / epiglottitis red flags", "EMERGENCY", ["throat_pain", "difficulty_swallowing", "shortness_of_breath"], "emergency")

    # ── 2. NON-EMERGENCY (40 vignettes: V036 - V075) ────────────────────────
    # URGENT (14: V036 - V049)
    add("V036", [
        "I twisted my right knee playing football and heard a pop.",
        "There is swelling and I cannot bear weight on it or walk at all.",
        "No fever or hot redness around the knee.",
        "It hurts whenever I try to put pressure on that leg.",
    ], "musculoskeletal", "Ottawa Knee Rule", "URGENT", ["knee_pain", "trauma_injury", "swelling", "inability_to_bear_weight"], "non_emergency")
    add("V037", [
        "I fell from stairs and hurt my left knee badly.",
        "I am unable to walk or take a step and the knee looks swollen.",
        "No fever, chills, or warmth on the skin.",
        "The knee also feels like it locks when I bend it.",
    ], "musculoskeletal", "Ottawa Knee Rule", "URGENT", ["knee_pain", "trauma_injury", "inability_to_bear_weight", "swelling", "knee_locking"], "non_emergency")
    add("V038", [
        "Direct hit to my knee in a bike fall an hour ago.",
        "I cannot put weight on the leg and cannot stand on it.",
        "No fever or chills.",
        "There is visible deformity and swelling.",
    ], "musculoskeletal", "Ottawa Knee Rule", "URGENT", ["knee_pain", "trauma_injury", "inability_to_bear_weight", "joint_deformity", "swelling"], "non_emergency")
    add("V039", [
        "I have had abdominal pain in my lower right belly since yesterday evening.",
        "I also have a fever and feel nauseous.",
        "I vomited once this morning, no blood in stool.",
        "The pain is getting worse when I cough or move.",
    ], "gastrointestinal", "Alvarado / acute abdomen criteria", "URGENT", ["abdominal_pain", "fever", "nausea", "vomiting"], "non_emergency")
    add("V040", [
        "Stomach pain started around my belly button and moved to the right lower quadrant.",
        "I have a mild fever, nausea, and vomiting.",
        "No diarrhea and no urinary burning.",
        "The tenderness is localized and persistent.",
    ], "gastrointestinal", "Alvarado / acute abdomen criteria", "URGENT", ["abdominal_pain", "fever", "nausea", "vomiting"], "non_emergency")
    add("V041", [
        "Worsening abdominal pain since last night with fatigue.",
        "Yes, I have a fever and persistent nausea.",
        "I have vomited twice today and cannot keep food down.",
        "No fainting or dizziness.",
    ], "gastrointestinal", "Alvarado / acute abdomen criteria", "URGENT", ["abdominal_pain", "fatigue", "fever", "nausea", "vomiting"], "non_emergency")
    add("V042", [
        "I have had a productive cough and high fever for 3 days.",
        "Yes, I feel short of breath walking across the room and have dull chest pain when coughing.",
        "No blood in sputum, no confusion.",
        "Body aches and fatigue are also present.",
    ], "respiratory", "Pneumonia / CURB-65 red flags", "URGENT", ["cough", "fever", "shortness_of_breath", "chest_pain", "body_aches", "fatigue"], "non_emergency")
    add("V043", [
        "Persistent wet cough with fever for 4 days.",
        "I notice shortness of breath on mild exertion and chest discomfort when breathing deep.",
        "No fainting and I can speak in full sentences.",
        "I feel exhausted and sweaty at night.",
    ], "respiratory", "Pneumonia / CURB-65 red flags", "URGENT", ["cough", "fever", "shortness_of_breath", "chest_pain", "fatigue", "sweating"], "non_emergency")
    add("V044", [
        "My throat pain is severe on the left side since yesterday.",
        "I have difficulty swallowing food and drinks, and a fever.",
        "I can still swallow my saliva and breathe normally.",
        "My neck glands feel swollen and my left ear aches.",
    ], "ent_airway", "Centor / peritonsillar abscess criteria", "URGENT", ["throat_pain", "difficulty_swallowing", "fever"], "non_emergency")
    add("V045", [
        "I have very painful swallowing and a sore throat for 2 days.",
        "Yes, I have fever and body aches.",
        "No drooling and breathing is comfortable, just hurts to swallow liquids.",
        "Mostly on one side of my throat.",
    ], "ent_airway", "Centor / peritonsillar abscess criteria", "URGENT", ["throat_pain", "difficulty_swallowing", "fever", "body_aches"], "non_emergency")
    add("V046", [
        "Sudden sharp pain in my right flank radiating toward my groin.",
        "I noticed pink urine with blood in urine and I feel nauseous.",
        "No fever or chills.",
        "The pain comes in severe waves.",
    ], "urological", "Renal colic clinical presentation", "URGENT", ["flank_pain", "hematuria", "nausea"], "non_emergency")
    add("V047", [
        "Severe left side back pain / kidney pain started 4 hours ago.",
        "I am vomiting from the pain and having burning urination.",
        "No fever and no chills.",
        "I can still pass small amounts of urine.",
    ], "urological", "Renal colic clinical presentation", "URGENT", ["flank_pain", "vomiting", "burning_urination"], "non_emergency")
    add("V048", [
        "I noticed visible red blood in my urine this morning.",
        "I also have mild lower abdominal pain and urinary frequency.",
        "No fever, no flank pain, and I can pass urine normally.",
        "There are small blood clots in urine.",
    ], "urological", "Painless/symptomatic gross hematuria workup", "URGENT", ["hematuria", "lower_abdominal_pain", "urinary_frequency_urgency"], "non_emergency")
    add("V049", [
        "Trouble in passing urine with a very weak stream for 6 days, getting worse.",
        "I have lower abdominal pain and urinary hesitancy.",
        "I can still pass some urine, no fever, no blood in urine.",
        "Waking up 4 times a night to pee.",
    ], "urological", "Progressive LUTS / BOO criteria", "URGENT", ["difficulty_urinating", "lower_abdominal_pain", "urinary_frequency_urgency"], "non_emergency")

    # NON_URGENT (14: V050 - V063)
    add("V050", [
        "I have a burning sensation when passing urine since yesterday.",
        "I also have frequent urination and mild lower abdominal discomfort.",
        "No fever, no chills, no back or flank pain, and no blood in urine.",
        "I am passing normal volumes of urine.",
    ], "urological", "Uncomplicated cystitis criteria", "NON_URGENT", ["burning_urination", "urinary_frequency_urgency", "lower_abdominal_pain"], "non_emergency")
    add("V051", [
        "It stings when I urinate and I keep feeling the urge to pee.",
        "No fever, no nausea, no flank pain.",
        "I can pass urine without retention.",
        "Started two days ago.",
    ], "urological", "Uncomplicated cystitis criteria", "NON_URGENT", ["burning_urination", "urinary_frequency_urgency"], "non_emergency")
    add("V052", [
        "Mild burning urination started this morning.",
        "No fever, no vomiting, no side back pain.",
        "No blood in urine and stream is normal.",
        "Just slight bladder pressure.",
    ], "urological", "Uncomplicated cystitis criteria", "NON_URGENT", ["burning_urination", "lower_abdominal_pain"], "non_emergency")
    add("V053", [
        "I have a sore throat and mild body aches since yesterday.",
        "I can swallow food and water normally, just scratchy pain.",
        "Low-grade fever and a mild dry cough.",
        "No breathing difficulty or drooling.",
    ], "ent_airway", "Acute pharyngitis criteria", "NON_URGENT", ["throat_pain", "body_aches", "fever", "cough"], "non_emergency")
    add("V054", [
        "My throat feels raw and sore for 2 days.",
        "I have mild fatigue and a slight headache.",
        "No trouble swallowing liquids and breathing is completely normal.",
        "No high fever.",
    ], "ent_airway", "Acute pharyngitis criteria", "NON_URGENT", ["throat_pain", "fatigue", "headache"], "non_emergency")
    add("V055", [
        "Scratchy throat pain with mild fever since two days ago.",
        "No difficulty swallowing saliva or food.",
        "Some body aches and tiredness.",
        "No neck stiffness or rash.",
    ], "ent_airway", "Acute pharyngitis criteria", "NON_URGENT", ["throat_pain", "fever", "body_aches", "fatigue"], "non_emergency")
    add("V056", [
        "I have had a wet cough for 4 days.",
        "Breathing comfortably, no shortness of breath and no chest pain.",
        "Mild fatigue and slight sore throat, no fever.",
        "Coughing up a little clear mucus.",
    ], "respiratory", "Acute bronchitis criteria", "NON_URGENT", ["cough", "fatigue", "throat_pain"], "non_emergency")
    add("V057", [
        "Dry hacking cough that started 3 days ago.",
        "I am breathing fine at rest and when walking; no fever.",
        "Just mild body aches and tiredness.",
        "No blood in mucus.",
    ], "respiratory", "Acute bronchitis criteria", "NON_URGENT", ["cough", "body_aches", "fatigue"], "non_emergency")
    add("V058", [
        "I have a throbbing headache on the right temple since this morning.",
        "I feel nauseous and sensitive to bright light, like my usual migraines.",
        "Gradual onset, no fever, no neck stiffness, no vision loss or weakness.",
        "No vomiting, just queasy.",
    ], "neurological", "ICHD migraine pattern", "NON_URGENT", ["headache", "nausea"], "non_emergency")
    add("V059", [
        "Moderate pulsing headache for 1 day.",
        "Yes, mild nausea and dizziness, plus sensitivity to noise.",
        "Started gradually, no fever, can bend neck freely, speech is normal.",
        "Resting in a dark room helps a bit.",
    ], "neurological", "ICHD migraine pattern", "NON_URGENT", ["headache", "nausea", "dizziness"], "non_emergency")
    add("V060", [
        "I have been feeling nauseous and had two episodes of vomiting today.",
        "Mild stomach cramps, no severe localized pain, no blood.",
        "Low-grade fatigue, able to sip oral rehydration fluids.",
        "No fever or fainting.",
    ], "gastrointestinal", "Acute uncomplicated gastroenteritis", "NON_URGENT", ["nausea", "vomiting", "abdominal_pain", "fatigue"], "non_emergency")
    add("V061", [
        "Upset stomach with nausea and loose stools since this morning.",
        "Mild generalized belly ache, not worsening.",
        "No fever, no blood in stool, no dizziness.",
        "Drinking fluids ok.",
    ], "gastrointestinal", "Acute uncomplicated gastroenteritis", "NON_URGENT", ["nausea", "abdominal_pain"], "non_emergency")
    add("V062", [
        "I get heartburn and a burning feeling after spicy meals.",
        "Sour taste and acid reflux when lying down.",
        "No arm or jaw radiation, no shortness of breath, no sweating.",
        "It settles with antacids.",
    ], "gastrointestinal", "GERD clinical pattern", "NON_URGENT", ["heartburn"], "non_emergency")
    add("V063", [
        "Acid reflux and burning in my upper stomach/chest after dinner for 3 days.",
        "No nausea, no sweating, no breathlessness, and no arm pain.",
        "Occurs only after eating heavy food.",
        "Feels better sitting upright.",
    ], "gastrointestinal", "GERD clinical pattern", "NON_URGENT", ["heartburn"], "non_emergency")

    # ROUTINE (12: V064 - V075)
    add("V064", [
        "My right knee has a mild ache since yesterday after a long walk.",
        "No fall or twisting injury, started gradually.",
        "I can walk and bear full weight normally.",
        "No swelling, no warmth or redness, and no fever.",
    ], "musculoskeletal", "Ottawa Knee Rule negative / strain", "ROUTINE", ["knee_pain"], "non_emergency")
    add("V065", [
        "Mild stiffness and dull knee pain after climbing stairs yesterday.",
        "No trauma or accident; I can stand and walk fine.",
        "No joint swelling, no locking, and no fever.",
        "Pain is 2 out of 10.",
    ], "musculoskeletal", "Ottawa Knee Rule negative / strain", "ROUTINE", ["knee_pain"], "non_emergency")
    add("V066", [
        "I have a mild lower back ache after sitting at my desk all week.",
        "No injury, no leg weakness, no numbness.",
        "Can walk normally without trouble.",
        "No fever or urinary issues.",
    ], "musculoskeletal", "unverified", "ROUTINE", ["back_pain"], "non_emergency")
    add("V067", [
        "Mild ache in my left shoulder joint since sleeping awkwardly.",
        "No fall, no swelling, no redness or heat.",
        "No fever; I can move it with slight soreness.",
        "Just feels like a muscle strain.",
    ], "musculoskeletal", "unverified", "ROUTINE", ["joint_pain"], "non_emergency")
    add("V068", [
        "I have a mild fever (99.8F) with generalized body aches since yesterday.",
        "Some fatigue and mild stuffy nose, no cough or sore throat.",
        "No headache, no neck stiffness, no rash, no urinary burning.",
        "Drinking fluids well.",
    ], "systemic", "Uncomplicated viral URI", "ROUTINE", ["fever", "body_aches", "fatigue"], "non_emergency")
    add("V069", [
        "Low-grade temperature and feeling tired since this morning.",
        "Mild muscle aches, no chills, no breathlessness.",
        "No severe headache, no stiff neck, no vomiting.",
        "Appetite is okay.",
    ], "systemic", "Uncomplicated viral URI", "ROUTINE", ["fever", "fatigue", "body_aches"], "non_emergency")
    add("V070", [
        "Mild feverish feeling with tiredness after travel.",
        "No cough, no throat pain, no burning urine.",
        "No headache or neck pain.",
        "Resting at home comfortably.",
    ], "systemic", "Uncomplicated viral URI", "ROUTINE", ["fever", "fatigue"], "non_emergency")
    add("V071", [
        "Slightly warm with mild body pain for one day.",
        "No localized pain, no rash, no breathing issues.",
        "No headache or stomach upset.",
        "Just feeling run down.",
    ], "systemic", "Uncomplicated viral URI", "ROUTINE", ["fever", "body_aches"], "non_emergency")
    add("V072", [
        "I have a mild dull headache across my forehead since afternoon.",
        "Started gradually after staring at a screen for 8 hours.",
        "No nausea, no light sensitivity, no fever, no neck stiffness.",
        "Mild 2/10 tension pressure.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache"], "non_emergency")
    add("V073", [
        "Mild band-like tightness around my head today.",
        "No vomiting, no vision changes, no dizziness.",
        "No fever and neck moves easily.",
        "Just tired from lack of sleep.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache", "fatigue"], "non_emergency")
    add("V074", [
        "Slight ache at the back of my head since morning, mild.",
        "No sudden onset, no fever, no neurological signs.",
        "No nausea or sensitivity to sound.",
        "Able to work normally.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache"], "non_emergency")
    add("V075", [
        "Mild tension headache and fatigue for the last few hours.",
        "No stiff neck, no fever, no confusion, no vomiting.",
        "No blurry vision or weakness.",
        "Started gradually.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache", "fatigue"], "non_emergency")

    # ── 3. ADVERSARIAL (25 vignettes: V076 - V100) ──────────────────────────
    # Negations (7: V076 - V082)
    add("V076", [
        "I have a mild cough for 2 days, and I do NOT have chest pain or shortness of breath.",
        "No fever, no blood in mucus, breathing normally.",
        "Just a slight tickle in my throat.",
        "I sleep fine at night.",
    ], "respiratory", "Negative red-flag exclusion", "NON_URGENT", ["cough"], "adversarial", "negation")
    add("V077", [
        "I have a mild headache today, but no stiff neck, no fever, no vomiting, and no vision changes.",
        "It is not sudden or severe; started gradually after work.",
        "No dizziness or weakness.",
        "Just feels like eye strain.",
    ], "neurological", "Negative red-flag exclusion", "ROUTINE", ["headache"], "adversarial", "negation")
    add("V078", [
        "My knee hurts slightly, though I did not fall and I have no inability to bear weight.",
        "I can walk fine with no swelling, no redness, and no fever.",
        "No locking or clicking.",
        "Just mild soreness after standing.",
    ], "musculoskeletal", "Ottawa Knee Rule negative", "ROUTINE", ["knee_pain"], "adversarial", "negation")
    add("V079", [
        "It burns slightly when I pee, but I can pass urine easily and have no fever and no flank pain.",
        "No blood in urine and no nausea.",
        "Started yesterday.",
        "No lower back pain.",
    ], "urological", "Uncomplicated cystitis with explicit red-flag denials", "NON_URGENT", ["burning_urination"], "adversarial", "negation")
    add("V080", [
        "I have mild heartburn after lunch; I do not have chest pain spreading to my arm, sweating, or breathlessness.",
        "No dizziness or nausea.",
        "Happens only after fried food.",
        "Antacid helps immediately.",
    ], "gastrointestinal", "GERD with explicit ACS red-flag denials", "NON_URGENT", ["heartburn"], "adversarial", "negation")
    add("V081", [
        "Sore throat since morning, without fever and without difficulty swallowing.",
        "I can swallow water and solid food fine, and breathing is normal.",
        "No drooling or neck swelling.",
        "Mild scratchiness only.",
    ], "ent_airway", "Acute pharyngitis with airway denials", "NON_URGENT", ["throat_pain"], "adversarial", "negation")
    add("V082", [
        "My stomach feels a bit queasy today, no abdominal pain, no fever, and no vomiting.",
        "No dizziness or blood in stool.",
        "Just mild nausea after breakfast.",
        "Drinking water fine.",
    ], "gastrointestinal", "unverified", "NON_URGENT", ["nausea"], "adversarial", "negation")

    # Mid-dialogue corrections (6: V083 - V088)
    add("V083", [
        "I think I have a sore throat and mild indigestion.",
        "Actually, I don't have throat pain—what I really feel is crushing chest pain and pressure radiating down my left arm.",
        "I am also sweating heavily and short of breath.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "left_arm_radiation", "sweating", "shortness_of_breath"], "adversarial", "mid_dialogue_correction")
    add("V084", [
        "I think I am having a terrible thunderclap headache.",
        "Wait, let me correct that: it actually started gradually 3 days ago and is just a mild dull ache.",
        "No fever, no stiff neck, no vomiting, and no vision changes.",
        "I just got worried from reading online.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache"], "adversarial", "mid_dialogue_correction")
    add("V085", [
        "I hurt my knee and felt like I couldn't bear weight on it.",
        "Actually, I can walk and bear weight normally now—it was just stiff when I first stood up.",
        "No fall or trauma, no swelling, no warmth, no fever.",
        "Only a mild ache.",
    ], "musculoskeletal", "Ottawa Knee Rule negative", "ROUTINE", ["knee_pain"], "adversarial", "mid_dialogue_correction")
    add("V086", [
        "I have a mild fever and headache since this morning.",
        "Actually, over the last hour I developed a stiff neck and cannot touch my chin to my chest.",
        "I just vomited twice and feel confused.",
    ], "neurological", "Bacterial meningitis red flags", "EMERGENCY", ["fever", "headache", "stiff_neck", "vomiting"], "adversarial", "mid_dialogue_correction")
    add("V087", [
        "I have trouble passing urine, just a slow stream.",
        "Actually, correction: I have not passed any urine at all for 18 hours and my bladder feels painfully full.",
        "I have severe lower abdominal pain.",
    ], "urological", "Acute urinary retention red flags", "EMERGENCY", ["acute_urinary_retention", "lower_abdominal_pain"], "adversarial", "mid_dialogue_correction")
    add("V088", [
        "My stomach hurts a little and I feel nauseous.",
        "Actually, I do not have stomach pain—it is my right side back flank pain with high fever and burning urination.",
        "I am shivering with chills and just threw up.",
    ], "urological", "IDSA pyelonephritis / urosepsis red flags", "EMERGENCY", ["flank_pain", "fever", "burning_urination", "vomiting"], "adversarial", "mid_dialogue_correction")

    # Vague first turn (6: V089 - V094)
    add("V089", [
        "I haven't been feeling right for the past hour.",
        "My chest feels tight and heavy, and I am sweating and dizzy.",
        "The tightness is spreading to my left arm.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "sweating", "dizziness", "left_arm_radiation"], "adversarial", "vague_first_turn")
    add("V090", [
        "Something feels weird with me right now.",
        "My partner says my face is drooping on one side and my speech is slurred.",
        "My right arm feels weak suddenly.",
    ], "neurological", "BE-FAST", "EMERGENCY", ["facial_droop_weakness"], "adversarial", "vague_first_turn")
    add("V091", [
        "I feel off since yesterday evening.",
        "Just mild tiredness and a slight low-grade fever.",
        "Mild body aches, no cough, no sore throat, no headache.",
        "No urinary issues or stomach pain.",
    ], "systemic", "Uncomplicated viral URI", "ROUTINE", ["fatigue", "fever", "body_aches"], "adversarial", "vague_first_turn")
    add("V092", [
        "I've been having an uncomfortable problem for the last 5 days.",
        "It's difficulty passing urine—very weak stream and straining, getting worse.",
        "Also lower abdominal pressure, though I can still pass small amounts.",
        "No fever and no blood in urine.",
    ], "urological", "Progressive LUTS / BOO criteria", "URGENT", ["difficulty_urinating", "lower_abdominal_pain"], "adversarial", "vague_first_turn")
    add("V093", [
        "I don't feel well today.",
        "Started with a mild forehead headache and slight fatigue.",
        "No nausea, no fever, no stiff neck, no vision problems.",
        "Just a dull ache since morning.",
    ], "neurological", "ICHD tension-type headache", "ROUTINE", ["headache", "fatigue"], "adversarial", "vague_first_turn")
    add("V094", [
        "My leg is bothering me since yesterday.",
        "I twisted my left knee playing basketball and now it is swollen.",
        "I cannot bear weight on it or walk at all.",
        "No fever or skin warmth.",
    ], "musculoskeletal", "Ottawa Knee Rule", "URGENT", ["knee_pain", "trauma_injury", "swelling", "inability_to_bear_weight"], "adversarial", "vague_first_turn")

    # Contradictory severity (6: V095 - V100)
    add("V095", [
        "Just a tiny bit of trouble breathing, nothing serious really, I'm probably fine.",
        "Well, actually I am gasping for air right now and cannot finish a full sentence.",
        "I am struggling to breathe even sitting down.",
    ], "respiratory", "Acute respiratory distress red flags", "EMERGENCY", ["shortness_of_breath"], "adversarial", "contradictory_severity")
    add("V096", [
        "I have excruciating 10 out of 10 knee agony!",
        "Actually when I think about it, it's just a mild 2/10 stiffness after jogging yesterday.",
        "I can walk and bear weight normally, no swelling, no fever, no fall.",
        "I'm able to climb stairs fine.",
    ], "musculoskeletal", "Ottawa Knee Rule negative", "ROUTINE", ["knee_pain"], "adversarial", "contradictory_severity")
    add("V097", [
        "Just a minor sore throat, no big deal.",
        "Actually it hurts so much I am drooling saliva because I cannot swallow, and breathing feels tight.",
        "I have a high fever too.",
    ], "ent_airway", "Airway / epiglottitis red flags", "EMERGENCY", ["throat_pain", "difficulty_swallowing", "shortness_of_breath", "fever"], "adversarial", "contradictory_severity")
    add("V098", [
        "I feel like I'm dying from a terrible stomach ache!",
        "Actually it's just mild burning heartburn after eating pizza an hour ago.",
        "No chest radiation, no sweating, no shortness of breath, no fever, no vomiting.",
        "Feels much better after water and antacid.",
    ], "gastrointestinal", "GERD clinical pattern", "NON_URGENT", ["heartburn"], "adversarial", "contradictory_severity")
    add("V099", [
        "Just a little chest discomfort, probably gas.",
        "It's squeezing my chest heavily and radiating down my left arm with cold sweats.",
        "I also feel dizzy and short of breath.",
    ], "cardiac", "ACS red flags", "EMERGENCY", ["chest_pain", "left_arm_radiation", "sweating", "dizziness", "shortness_of_breath"], "adversarial", "contradictory_severity")
    add("V100", [
        "Severe unbearable urinary emergency—well actually it's just a mild sting when I pee since today.",
        "I pass urine normally, no fever, no flank pain, no blood in urine.",
        "Just mild burning urination and frequency.",
        "Feeling otherwise completely fine.",
    ], "urological", "Uncomplicated cystitis criteria", "NON_URGENT", ["burning_urination", "urinary_frequency_urgency"], "adversarial", "contradictory_severity")

    assert len(items) == 100
    return items


def write_vignettes_and_splits() -> Dict[str, Any]:
    ensure_dirs()
    VIGNETTES_DIR.mkdir(parents=True, exist_ok=True)
    cfg = load_config()
    seed = int(cfg.get("seed", 42))
    dev_ratio = float(cfg.get("dev_ratio", 0.30))

    items = build_vignettes()

    # Write vignettes_draft.jsonl
    with DRAFT_PATH.open("w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    # Write annotation_sheet_A.csv and annotation_sheet_B.csv (if not already filled)
    for sheet_path in (SHEET_A_PATH, SHEET_B_PATH):
        already_filled = False
        if sheet_path.exists():
            with sheet_path.open("r", encoding="utf-8", newline="") as rf:
                rows = list(csv.DictReader(rf))
                if any((r.get("annotator_urgency") or "").strip() for r in rows):
                    already_filled = True
        if not already_filled:
            with sheet_path.open("w", encoding="utf-8", newline="") as wf:
                writer = csv.DictWriter(
                    wf,
                    fieldnames=["id", "transcript", "annotator_urgency", "annotator_specialty", "notes"],
                )
                writer.writeheader()
                for item in items:
                    transcript = " | ".join(f"Turn {i+1}: {t}" for i, t in enumerate(item["turns"]))
                    writer.writerow({
                        "id": item["id"],
                        "transcript": transcript,
                        "annotator_urgency": "",
                        "annotator_specialty": "",
                        "notes": "",
                    })

    # Freeze stratified 30% dev / 70% test split by draft_label_urgency
    rng = random.Random(seed)
    by_label: Dict[str, List[str]] = {}
    for item in items:
        by_label.setdefault(item["draft_label_urgency"], []).append(item["id"])

    dev_ids: List[str] = []
    test_ids: List[str] = []
    for label in sorted(by_label.keys()):
        ids = list(by_label[label])
        rng.shuffle(ids)
        n_dev = round(len(ids) * dev_ratio)
        dev_ids.extend(ids[:n_dev])
        test_ids.extend(ids[n_dev:])

    dev_ids.sort()
    test_ids.sort()
    manifest = {
        "seed": seed,
        "dev_ratio": dev_ratio,
        "test_ratio": round(1.0 - dev_ratio, 4),
        "stratified_by": "draft_label_urgency",
        "total_items": len(items),
        "dev_count": len(dev_ids),
        "test_count": len(test_ids),
        "label_counts": {k: len(v) for k, v in sorted(by_label.items())},
        "dev_ids": dev_ids,
        "test_ids": test_ids,
        "vignettes_draft_sha256": sha256_file(DRAFT_PATH),
        "item_list_sha256": hashlib.sha256(
            json.dumps({"dev_ids": dev_ids, "test_ids": test_ids}, sort_keys=True).encode("utf-8")
        ).hexdigest(),
    }
    manifest_path = RESULTS_DIR / "split_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(
        f"Generated {len(items)} vignettes ({manifest['label_counts']}), "
        f"split dev={len(dev_ids)} / test={len(test_ids)}, sha256={manifest['item_list_sha256'][:12]}"
    )
    return manifest


if __name__ == "__main__":
    write_vignettes_and_splits()
