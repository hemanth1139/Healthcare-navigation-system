# Solo-Author Guideline Verification & Paper Audit Guide


---

## 2. Verified Clinical Guideline Reference Map (`vignettes_draft.jsonl`)
All 100 vignettes in [vignettes_draft.jsonl](file:///H:/Healthcare-navigation-system/data/vignettes/vignettes_draft.jsonl) now map to named criteria (the 3 previously `unverified` entries `V066`, `V067`, `V082` were verified against NICE guidelines):

| Guideline / Criterion Source in Dataset | Published Reference Used to Verify Urgency |
| :--- | :--- |
| **ACS red flags** / **GERD with explicit ACS red-flag denials** | [ACC Guidelines & Clinical Policy Portal](https://www.acc.org/Guidelines-and-Clinical-Policy) / [AHA NSTE-ACS Reference](https://eguideline.guidelinecentral.com/i/589485) |
| **BE-FAST** | [American Stroke Association B.E. F.A.S.T. Signs](https://www.stroke.org/en/about-stroke/stroke-symptoms) |
| **Ottawa Knee Rule** / negative / strain | [MDCalc Ottawa Knee Rule](https://www.mdcalc.com/ottawa-knee-rule) / [NSW ACI Appendix](https://aci.health.nsw.gov.au/ecat/appendices/ottawa-knee) |
| **IDSA pyelonephritis / urosepsis / cystitis** | [IDSA Practice Guidelines Library](https://www.idsociety.org/practice-guideline/alphabetical-list-of-guidelines/) |
| **Pneumonia / CURB-65 red flags** | [NICE NG250 Pneumonia Guideline](https://www.nice.org.uk/guidance/ng250) / [MDCalc CURB-65](https://www.mdcalc.com/curb-65-score-pneumonia-severity) |
| **NICE NG59 Low Back Pain Red-Flag Exclusion** (`V066`) | [NICE Guideline NG59](https://www.nice.org.uk/guidance/ng59) |
| **NICE CKS Shoulder Pain Red-Flag Exclusion** (`V067`) | [NICE CKS Shoulder Pain](https://cks.nice.org.uk/topics/shoulder-pain/) |
| **ICHD migraine / tension-type headache** | [ICHD-3 Classification](https://ichd-3.org/) |
| **Alvarado / acute abdomen criteria** | [MDCalc Alvarado Score](https://www.mdcalc.com/calc/110/alvarado-score-acute-appendicitis) |

---

## 3. Ready-to-Cite E4 Error Analysis Findings (No Code Fabrication Needed)
1. **Out-of-Scope State Scheme Refusal (`19/30` = `0.633333`):**
   - All **11** non-refused out-of-scope state-scheme queries false-matched `scheme_C06` (`8` queries) or `scheme_C01` (`3` queries) via broad substring/keyword overlap (`"Jan Arogya"`, `"Swasthya"`, `"Health Insurance"`) on external state schemes (e.g., Odisha's *Biju Swasthya Kalyan Yojana*, UP's *Mukhyamantri Jan Arogya Abhiyan*, HP's *HIMCARE*, Goa's *DDSSY*, Meghalaya's *MHIS*).
   - **Paper takeaway:** Motivates adding an out-of-scope state-program entity blocklist before umbrella scheme keyword matching.
2. **Engine vs Oracle Fidelity (`762/800` = `0.9525`; `38` mismatches):**
   - **17 of 20 schemes matched 100.0%** with the independent oracle.
   - All `38` mismatches came from `annual_income` parsing/boundary nuances on just **3** schemes:
     - `scheme_C01` (`22` cases, `oracle=ELIGIBLE` vs `engine=NOT_ELIGIBLE`): AB-PMJAY text says `"SECC 2011... no single universal income ceiling"`; engine defaults to `₹120,000` vs oracle's `₹500,000` SECC proxy.
     - `scheme_C04` (`7` cases): ESIC lists `"₹21,000 per month (₹25,000 for PwD)"` annualized differently (`₹252,000` vs `₹300,000`).
     - `scheme_TN01` (`9` cases): Strict `< ₹120,000` vs `<= ₹120,000` boundary check around `threshold ± 1`.
