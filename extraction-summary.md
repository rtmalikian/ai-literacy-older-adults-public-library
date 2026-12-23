# Extraction summary: Week 8, Teaching AI literacy to older adults at a public library

Extraction date: 2 December 2026. Source: GitHub REST API through
`~/workspace/bin/gh-api-throttled`, calls run one at a time. This extraction
is COMPLETE: 265 of 265 pull requests fetched across three pages. Every number
in the manuscript must trace to the files listed here.

## Author record

Query `author:rtmalikian type:pr`. The count check (`search_all_count.json`)
returned a total count of 265 pull requests. Page 1 fetched cleanly
(`search_all_p1.json`, 100 items). Page 2 first hit HTTP 403, "You have
exceeded a secondary rate limit" (the original `search_all_p2.err` was
overwritten on the successful retry at about 10:30 PST on 2 December 2026;
the retry fetched cleanly, 100 items, 0-byte error file). The 403 is
evidenced by this prose record and the wrapper's exit code 3, not by a
retained error file. Page 3 fetched
cleanly (`search_all_p3.json`, 65 items). All three pages agree on
`total_count` 265, and the combined 265 items carry 265 unique ids.

Verified Week 8 figures:

- Total pull requests: 265
- Merged: 88
- Closed unmerged: 70
- Open: 107
- Distinct repositories: 105
- Merged share of all requests: 33.2% (88 of 265). Merged among closed requests: 55.7% (88 of 158).

The file `week8_pr_dataset.csv` holds all 265 rows (SHA-256
a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0).

## Comparison with the Week 7 extraction

The Week 7 extraction (25 November 2026) found 256 pull requests across 105
repositories: 84 merged, 68 closed unmerged, 104 open. Source:
`~/workspace/publications/weekly-series/week7-embedded-ai-endpoints/extraction-summary.md`.

The Week 8 count check shows 265 pull requests, a rise of 9 in the week
between extractions. Merged rose 84 to 88 (+4), closed unmerged 68 to 70
(+2), open 104 to 107 (+3), repositories 105 to 105 (unchanged).

## The nine new pull requests (visible in page 1)

Page 1 holds exactly 9 pull requests created after 25 November 2026, which
matches the rise of 9 in the total count. The full fetch confirms it: 9
requests in the whole 265-item dataset were created after 25 November 2026,
so these are the 9 new requests. Each row below traces to
`search_all_p1.json` and to `week8_pr_dataset.csv`.

| Created (UTC) | Repository | PR | State | Merged |
|---|---|---|---|---|
| 2026-11-26 16:32 | huggingface/sentence-transformers | #4452 | closed | 2026-11-26 19:48 |
| 2026-11-27 16:27 | StarTrail-org/LEANN | #497 | open | |
| 2026-11-28 17:15 | neuml/txtai | #1722 | open | |
| 2026-11-29 00:50 | Mintplex-Labs/anything-llm | #7376 | open | |
| 2026-11-30 00:47 | sunlabuiuc/PyHealth | #1738 | closed | 2026-12-01 03:20 |
| 2026-11-30 18:07 | huggingface/sentence-transformers | #4495 | closed | |
| 2026-12-01 00:58 | Project-MONAI/MONAI | #9339 | open | |
| 2026-12-01 17:32 | HKUDS/LightRAG | #4819 | closed | |
| 2026-12-02 16:25 | thedotmack/claude-mem | #6717 | open | |

Of the 9, 2 are merged, 2 are closed unmerged, and 5 are open, as the
full fetch confirms. (Correction, 2 December 2026: the first extraction
note said 3 closed unmerged and 4 open; recomputation from the raw JSON
shows 2 and 5. The two closed unmerged are sentence-transformers #4495 and
LightRAG #4819.) Sentence-transformers #4495 closed unmerged; PyHealth
#1738 merged 1 December. The week-on-week deltas still reconcile: 2
previously open requests merged during the week, so open rose only 3
(104 to 107) despite 5 new open requests.

## Raphael's library practice (verified)

The paper's grounding was checked against memory and workspace files on
2 December 2026.

Verified, with sources:

- He tutors walk-ins at Palmdale City Library on Wednesdays, 1:00 to 3:00 PM,
  and on Saturdays, 1:00 to 2:30 PM. Sources: `~/memory/2026-11-25.md`
  (Wednesday 25 November walk-in 1:00 to 3:00 PM; Saturday walk-in 1:00 to
  2:30 PM) and `~/memory/2026-11-29.md` (Wednesday 2 December walk-in
  1:00 to 3:00 PM).
- He leads a US citizenship test prep course at Palmdale City Library on
  Monday evenings with Ashley, who co-leads. The class has gone through all
  the official USCIS questions. Sources: `~/MEMORY.md` and
  `~/memory/2026-11-26.md` (course, Monday evenings, Ashley co-leads, all
  questions covered; study book "Becoming American", November 2026, English
  and Spanish, standard and large print).
- Danae Santana is the library volunteer coordinator and the contact named in
  the citizenship book acknowledgements. Source: `~/memory/2026-11-26.md`.
- He builds clinical AI as an independent researcher. Source: standing record
  in `~/MEMORY.md` and the weekly series itself.
- Some citizenship-course learners speak Spanish, and some have clear literacy
  barriers. The book and packet were written in plain, simple language for
  that reason. Source: `~/memory/2026-11-26.md`.

## What this dataset does not contain

- No verified workshop attendance figures. No file in memory, in
  `~/workspace/goals/weekly-research-publication-series/`, or in
  `~/workspace/publications/weekly-series/` records how many learners attend
  the Wednesday walk-ins, the Saturday walk-ins, or the Monday citizenship
  class. Grep for "citizenship", "library workshop", "attendance", and
  "learner" across those trees on 2 December 2026 returned no counts.
- No learner outcomes. No pre/post scores, no comprehension checks, no
  completion counts, and no learner quotes exist on record for any library
  session.
- No AI-literacy workshop dates. No AI-literacy session at Palmdale City
  Library has a recorded date, because no such session has been held on
  record. The AI-literacy workshop in this paper is a proposal, not a past
  event.
- No merged, closed-unmerged, open, or repository totals for Week 8: none.
  All are now verified (see Author record above).
- No additions, deletions, changed-file, or commit counts. The search API
  does not return them, and no per-request fetch was run.
- No commit counts, traffic, or clone data. Same reason as Week 7.

## Framing consequence

With no attendance figures, no learner outcomes, and no workshop dates on
record, the paper must be framed as a design and evidence-review paper: a
curriculum design grounded in the published literature plus his documented
library practice. It must NOT be framed as an evaluated intervention. No
counts, pre/post scores, quotes, or dates for a Palmdale AI-literacy workshop
may appear in the manuscript unless Raphael supplies them from his own
records first.

## IMLS funding figures (verified, with two corrections)

The gap-scan figures were checked against the sources on 2 December 2026.
Full detail sits in `literature-search.md`.

- IMLS $4,184,695 in FY2025 across 8 projects for AI literacy in museums and
  libraries: VERIFIED. Institute of Museum and Library Services press
  release, 18 February 2026, "Institute of Museum and Library Services
  Awards Over $4.1 Million to Support the Trump AI Action Plan". The awards
  are framed around K-12 and youth, not older adults. One update: the
  programme listing now shows closed, with the original IMLS listing dead as
  of 12 November 2026, so "funding live" no longer holds as written.
- LSU "Smart Tech, Wise Elders", $393,233: VERIFIED with a $1 correction.
  The LSU news release (22 January 2026) states $393,233. The IMLS award
  database lists the same award, log number RE-259041-OLS-25, at $393,232.
  Cite $393,232 from the IMLS database, or $393,233 from LSU, and do not mix
  the two. The grant is a three-year Laura Bush 21st Century Librarian
  Program Early Career Research Development award to Dr. Kristina Shiroma,
  LSU School of Information Studies, to study AI literacy among rural older
  adults in Louisiana and build a workshop framework for libraries. Do not
  confuse it with a second Shiroma IMLS award, RE-259020-OLS-25, $389,974,
  for a study of rural libraries in Louisiana.
- The gap-scan line "17 library hits, about zero on-topic" was re-run in
  PubMed on 2 December 2026. The same query, ("AI literacy") AND (library OR
  libraries), now returns 21 unique results (count verified 20 December
  2026), with 14 of them from 2026. None of the
  first-page hits concerns a public-library programme for older adults. The
  gap claim still holds: no programme-outcomes literature for AI literacy,
  older adults, public libraries, and health use in PubMed.

## Files deposited with this paper

- `search_all_count.json` (total count 265, plus one item) and
  `search_all_count.err` (0 bytes)
- `search_all_p1.json` (100 items) and `search_all_p1.err` (0 bytes)
- `search_all_p2.json` (100 items) and `search_all_p2.err` (0 bytes; the
  first attempt hit the secondary rate limit and was retried successfully)
- `search_all_p3.json` (65 items) and `search_all_p3.err` (0 bytes)
- `week8_pr_dataset.csv` (COMPLETE, 265 rows, SHA-256
  a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0)
  and `week8_pr_dataset_README.md`
- `extraction-summary.md` (this file)
- `literature-search.md` (fresh literature search for the Week 8 topic)

## To finish this extraction

Complete. Pages 2 and 3 were fetched on retry at about 10:30 PST on
2 December 2026 after the secondary-rate-limit window cleared. The CSV was
rebuilt from all three pages (265 rows, checksum above) and the PARTIAL
markers in this file and in the dataset README were replaced with final
figures. The manuscript may use the verified totals: 265 PRs, 88 merged,
70 closed unmerged, 107 open, 105 repositories.
