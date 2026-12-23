# week8_pr_dataset.csv: README

Version: FINAL, 2 December 2026. This file holds all 265 pull requests.

## What happened

The GitHub search API count check (`search_all_count.json`) returned a total count of
265 pull requests for the query `author:rtmalikian type:pr`. Page 1 (100 items,
`search_all_p1.json`) fetched cleanly. Page 2 first hit GitHub's secondary rate limit
(HTTP 403, exit code 3 from `gh-api-throttled`) and the run stopped there, per the
standing hard-stop rule; it was retried successfully at about 10:30 PST on 2 December
2026 (100 items). Page 3 fetched cleanly (65 items). All three pages agree on
`total_count` 265, and the combined 265 items carry 265 unique ids.

## Contents

265 rows plus a header, built from all three search pages. Columns:

- `pr_number`: pull request number
- `title`: title as written
- `state`: API state at extraction (`open` or `closed`)
- `merged`: true when the API reports a merge timestamp
- `merged_at`: merge timestamp, UTC, blank when not merged
- `created_at`, `closed_at`: full ISO 8601 timestamps in UTC
- `repo`: repository in `owner/name` form, from `repository_url`
- `html_url`: public pull request page

No additions, deletions, changed-file counts, or commit counts are in this file.
The search API does not return those fields. Week 6 carried them because each
Fed-BioMed pull request was fetched one by one. That per-request fetch was not
done here.

## Verified totals (2 December 2026)

- Total pull requests: 265
- Merged: 88 (33.2% of all; 55.7% of the 158 closed)
- Closed unmerged: 70
- Open: 107
- Distinct repositories: 105
- Change vs Week 7 (25 November 2026: 256 PRs, 84 merged, 68 closed unmerged,
  104 open, 105 repos): +9 total, +4 merged, +2 closed unmerged, +3 open,
  repositories unchanged. The 9 new requests are listed in
  `extraction-summary.md`.

## Checksum (final file)

SHA-256 of `week8_pr_dataset.csv` (265 rows):
a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0

## Files beside it

- `search_all_count.json` (total count 265, plus one item) and
  `search_all_count.err` (0 bytes)
- `search_all_p1.json` (100 items) and `search_all_p1.err` (0 bytes)
- `search_all_p2.json` (100 items) and `search_all_p2.err` (0 bytes)
- `search_all_p3.json` (65 items) and `search_all_p3.err` (0 bytes)
- `extraction-summary.md` (this extraction, complete)
- `literature-search.md` (fresh literature search for the Week 8 topic)
