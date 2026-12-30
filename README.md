# Nav Rules Field Prep

Independent study site for U.S. Coast Guard Rules of the Road exam modules: https://navrules-prep.pages.dev/

For exam study only. Never use this site to navigate a real vessel. Not affiliated with or endorsed by the U.S. Coast Guard or the National Maritime Center.

## Contents

- `questions.js`: 209 practice questions. 111 are official NMC sample questions, word for word (`origin: "official"`). 98 were written for this site from the cited rule (`origin: "original"`). Each question is tagged `inland`, `international`, or `both`.
- `sources/parsed_samples.json`: parsed official sample questions.
- `build_questions.py`: rebuilds `questions.js`.
- `tools/build_pages.py`: rebuilds the static study pages.
- `test_navrules.py`: checks the bank against the parsed official source, plus pages, SEO, and unlock behavior.
- `api-export/`: question and reference JSON for a later API. Not deployed.

## Pro

Nav Rules Pro is $19, one payment. It unlocks the full bank in the app, unlimited timed 50-question practice exams, weak-area review, and missed-question review. The official questions are published free by the Coast Guard.
