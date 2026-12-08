# Tamil / Tanglish Prototype Assets

Language resources and synthetic evaluation data from the earlier Tamil/Tanglish
offline prototype of this system (referenced as future work in the paper).

- `tanglish_lexicon.yaml` — Romanised-Tamil to canonical-English symptom mappings
- `keywords.yaml` — multilingual negation cues and keyword lists (English,
  Tamil script, Tanglish)
- `ontology.yaml` — symptom ontology with `label_en` / `label_ta` /
  `synonyms_tanglish` entries
- `native_speaker_review.md` — native-speaker review sheet for the lexicon
- `prototype_eval_data/` — synthetic evaluation CSVs used by the prototype's
  evaluation harness (trilingual vignettes, households, scheme questions,
  facility scenarios, usability sample)
- `prototype_eval_prompts/` — zero-shot and guideline prompts used in that
  evaluation

All patient-facing records are synthetic; no real patient data.
