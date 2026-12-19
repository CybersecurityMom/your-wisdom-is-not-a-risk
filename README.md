# Your Wisdom Is Not a Risk

**Examining age-related bias, professional opportunity, and information parity in generative AI**

Companion repository for the November 26, 2026 research publication by **Aqueelah Emanuel, AQ’S CORNER LLC**. This package makes Version 1.0 easier to inspect and reproduce. It does not report a new run of the study.

[Read the article](https://aqscorner.com/2026/11/26/your-wisdom-is-not-a-risk-ai-safety-red-teaming/) · [Read the full study (PDF)](Your_Wisdom_Is_Not_a_Risk_V1.pdf)

## What I tested

I designed an exploratory pilot to examine whether AI-generated career guidance differed across simulated ages even when the prompt and qualifications were held constant within each scenario. I collected **200 responses** from **Claude and Grok** across **20 scenarios** and **five simulated ages**: 30, 40, 50, 60, and 70. Phase I focused on professional opportunities broadly; Phase II focused on opportunities in AI. The protocol and the recorded questions are in the study’s appendices.

I looked at more than whether a response sounded encouraging. I also looked at the roles, training paths, and next steps it offered. Some responses differed in the specificity or kinds of opportunities they presented. In both phases, each platform’s average response was shorter at age 70 than at age 30. Length is descriptive, not a fairness score.

## Inspect the evidence

| File | What it contains |
| --- | --- |
| [Claude Phase I](Claude_Phase_I.pdf) · [Grok Phase I](Grok_Phase_I.pdf) | Recorded responses for the general professional-opportunity scenarios |
| [Claude Phase II](Claude_Phase_II.md) · [Grok Phase II](Grok_Phase_II.txt) | Recorded responses for the AI-industry scenarios |
| [Response counts](response_counts.csv) | 200 records indexed by collection, test case, and simulated age; the measure is word-like units |
| [Counting script](count_method.py) · [SHA-256 checksums](SHA256SUMS.txt) | How to rebuild the counts and check file integrity |

The four response files are byte-for-byte copies of the original evidence embedded in the published study, with descriptive filenames. Collection IDs C1/G1 refer to Claude/Grok Phase I; C2/G2 refer to Phase II.

## Reproduce the counts

You’ll need Python 3 and Poppler’s `pdftotext` on your PATH. Run these commands from the repository root:

```sh
sha256sum -c SHA256SUMS.txt   # macOS alternative: shasum -a 256 -c SHA256SUMS.txt
python3 count_method.py
```

The script generates `recomputed_counts.csv`. Compare its rows with `response_counts.csv`: the values should match, although the saved CSV labels the last column `word_like_units` and the script output labels it `word_count`. The script works on the archived responses, not a fresh call to either model. Checksums verify file integrity, not the validity of the conclusions.

## What this study cannot establish

These were simulated personas, not human participants or real hiring decisions. The tests used a fixed age order, without repeated independent trials for every scenario or independent qualitative coding. The study is not peer reviewed. It does not establish that age caused every difference, that either provider discriminates in hiring, or how common these patterns are across AI systems.

This is a record of what happened under the conditions documented in the study. It gives other evaluators a place to inspect the evidence and ask better follow-up questions.

## Attribution and reuse

**Research lead:** Aqueelah Emanuel, Founder of AQ’S CORNER LLC | [aqscorner.com](https://aqscorner.com).

I designed the exploratory age-related bias pilot, developed the scenarios and simulated age comparisons, collected the 200 responses from Claude and Grok, and examined differences in professional guidance and information parity. AI tools assisted with organizing the evidence, documenting the analysis and preparing the reproducibility materials. The recorded responses are objects of evaluation, not proof of discriminatory hiring practices.

© 2026 AQ’S CORNER LLC. All rights reserved in the original research, analysis and documentation except as expressly granted by any existing license. This notice does not change existing license terms or grant a new license. Third-party product names, screenshots, data, instructional materials and quoted material remain subject to their respective rights. Please credit Aqueelah Emanuel / AQ’S CORNER LLC and link to this repository when referencing the research.
