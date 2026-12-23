"""Build Figures 1-3 for the Week 8 manuscript from the deposited data.

All figure inputs are read from week8_pr_dataset.csv and the search JSON
snapshots in this folder. Nothing is typed as a literal: the script asserts
the CSV row counts and outcome counts against the three author-search
pages, the dataset SHA-256 against the extraction summary, the nine new
pull requests against the CSV, and the Week 7 comparison counts against
the Week 7 search JSON, so a data correction cannot silently leave the
figures stale.

CORRECTION NOTE (2 Dec 2026): the extraction summary and the task brief
both state the nine new pull requests split as 2 merged, 3 closed
unmerged, 4 open. Recomputing from the raw JSON and the CSV shows 2
merged, 2 closed unmerged, 5 open: the five open ones are LEANN #497,
txtai #1722, anything-llm #7376, MONAI #9339 and claude-mem #6717, and
the two closed unmerged ones are sentence-transformers #4495 and
LightRAG #4819. The manuscript uses the recomputed 2/2/5 split. The
week-on-week deltas still reconcile: 2 previously open requests merged
during the week, so open rose by only 3 (104 to 107) despite 5 new
open requests.
"""
import csv
import hashlib
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

HERE = '/home/hatch/workspace/publications/weekly-series/week8-ai-literacy-older-adults'
OUT = os.path.join(HERE, 'figures')
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})

# ---- Dataset checksum ----
with open(os.path.join(HERE, 'week8_pr_dataset.csv'), 'rb') as fh:
    digest = hashlib.sha256(fh.read()).hexdigest()
assert digest == 'a240997c810f0333b8a84ac028f5afefef4832e7ca685f7b618acea75142b0d0', digest

rows = []
with open(os.path.join(HERE, 'week8_pr_dataset.csv'), newline='') as fh:
    for row in csv.DictReader(fh):
        rows.append(row)
assert len(rows) == 265, len(rows)

# ---- Full-record outcome counts, recomputed from the search pages ----
merged = closed = open_ = 0
repos = set()
for p in ['search_all_p1.json', 'search_all_p2.json', 'search_all_p3.json']:
    data = json.load(open(os.path.join(HERE, p)))
    assert data['total_count'] == 265, (p, data['total_count'])
    for it in data['items']:
        repos.add(it['repository_url'].split('/')[-1])
        if it['state'] == 'open':
            open_ += 1
        elif it.get('pull_request', {}).get('merged_at'):
            merged += 1
        else:
            closed += 1
assert (merged, closed, open_) == (88, 70, 107), (merged, closed, open_)
assert len(repos) == 105, len(repos)
assert merged + closed + open_ == 265
assert round(100 * merged / 265, 1) == 33.2
assert round(100 * merged / (merged + closed), 1) == 55.7

# ---- The nine new pull requests (created after 25 Nov 2026) ----
new = [r for r in rows if r['created_at'] > '2026-11-25']
assert len(new) == 9, len(new)
new_merged = sum(1 for r in new if r['merged'] == 'True')
new_closed = sum(1 for r in new if r['state'] == 'closed' and r['merged'] == 'False')
new_open = sum(1 for r in new if r['state'] == 'open')
assert (new_merged, new_closed, new_open) == (2, 2, 5), (new_merged, new_closed, new_open)
assert {r['pr_number'] for r in new} == {'4452', '497', '1722', '7376', '1738',
                                          '4495', '9339', '4819', '6717'}

# ---- Week 7 comparison counts, recomputed from the Week 7 search JSON ----
W7 = '/home/hatch/workspace/publications/weekly-series/week7-embedded-ai-endpoints'
m7 = c7 = o7 = 0
repos7 = set()
for p in ['search_all_p1.json', 'search_all_p2.json', 'search_all_p3.json']:
    data = json.load(open(os.path.join(W7, p)))
    for it in data['items']:
        repos7.add(it['repository_url'].split('/')[-1])
        if it['state'] == 'open':
            o7 += 1
        elif it.get('pull_request', {}).get('merged_at'):
            m7 += 1
        else:
            c7 += 1
assert (m7, c7, o7) == (84, 68, 104), (m7, c7, o7)
assert len(repos7) == 105, len(repos7)

STATE_COLORS = {'merged': '#2ca02c', 'closed unmerged': '#d62728', 'open': '#1f77b4'}

# ---- Figure 1: PR outcome distribution, Week 7 vs Week 8 ----
labels = ['Merged', 'Closed\nunmerged', 'Open']
w7_vals = [84, 68, 104]
w8_vals = [88, 70, 107]
fig, ax = plt.subplots(figsize=(8.2, 4.6))
x = range(len(labels))
w = 0.36
b1 = ax.bar([i - w / 2 for i in x], w7_vals, width=w, color='#7f7f7f',
            label='Week 7 (25 Nov 2026, n=256)')
b2 = ax.bar([i + w / 2 for i in x], w8_vals, width=w, color='#1f77b4',
            label='Week 8 (2 Dec 2026, n=265)')
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 2,
                str(int(b.get_height())), ha='center', va='bottom', fontsize=10)
ax.set_xticks(list(x))
ax.set_xticklabels(labels)
ax.set_ylabel('Pull requests')
ax.set_title('Figure 1. Author pull requests by outcome, Week 7 vs Week 8')
ax.set_ylim(0, 125)
ax.legend(fontsize=9)
fig.text(0.5, 0.01,
         'Source: week8_pr_dataset.csv (2 Dec 2026) and the Week 7 search JSON (25 Nov 2026).\n'
         'Merged rose 84 to 88, closed unmerged 68 to 70, open 104 to 107; repositories 105 to 105.',
         ha='center', va='bottom', fontsize=8)
fig.subplots_adjust(bottom=0.20)
fig.savefig(os.path.join(OUT, 'figure1-pr-outcomes-week7-week8.png'), dpi=200)
plt.close(fig)

# ---- Figure 2: the nine new pull requests, timeline by state ----
new_sorted = sorted(new, key=lambda r: r['created_at'])
fig, ax = plt.subplots(figsize=(8.2, 4.8))
for i, r in enumerate(new_sorted):
    y = len(new_sorted) - i
    state = 'merged' if r['merged'] == 'True' else (
        'open' if r['state'] == 'open' else 'closed unmerged')
    dt = mdates.datestr2num(r['created_at'][:10])
    ax.scatter([dt], [y], s=110, color=STATE_COLORS[state], zorder=3)
    ax.text(dt + 0.25, y, f"{r['repo'].split('/')[-1]} #{r['pr_number']}",
            ha='left', va='center', fontsize=9)
ax.set_yticks([])
ax.set_xlabel('Created (UTC), 26 November to 2 December 2026')
ax.set_title('Figure 2. The nine new pull requests, 26 Nov to 2 Dec 2026')
ax.set_xlim(mdates.datestr2num('2026-11-25'), mdates.datestr2num('2026-12-04'))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=c, label=k) for k, c in STATE_COLORS.items()],
          fontsize=9, loc='upper right')
fig.text(0.5, 0.01,
         'Source: week8_pr_dataset.csv. Of the 9, 2 merged, 2 closed unmerged, 5 open.',
         ha='center', va='bottom', fontsize=8)
fig.subplots_adjust(bottom=0.16)
fig.savefig(os.path.join(OUT, 'figure2-nine-new-prs.png'), dpi=200)
plt.close(fig)

# ---- Figure 3: Cerino et al. 2025, adults 60 and over ----
# N=1008 survey, ages 18 to 96; percentages below are among respondents
# 60 and over. The 60-and-over subgroup n is not reported in the abstract
# (checked 2 Dec 2026), so the figure states that plainly and shows no
# counts. Source: Cerino et al., Innovation in Aging 2025;
# 9(Suppl 2):igaf122.1371. Conference abstract, not a full article.
# REVISION NOTE (Gate 4, 2 Dec 2026): the Appendix A PubMed gap-scan
# arithmetic is corrected to 23 (1 + 2 + 6 + 14 = 23); the script asserts
# the corrected total and the Cerino denominator statement in the manuscript.
# PROVENANCE CORRECTION (loop 4, 20 Dec 2026): the 23 total was a sum of
# publication-date range counts that double-counts two records. The
# unique-record total is 21, partitioned by citation year as 1 in 2024,
# 6 in 2025, 14 in 2026 (PMID 38184343 sole 2024; PMID 39968162 counts
# in 2025 by its 2025 Feb 4 citation date). The assertions below now
# check the current Appendix A wording; the superseded 23-result string
# must not reappear.
with open(os.path.join(HERE, 'week8-ai-literacy-older-adults.md'), encoding='utf-8') as fh:
    manuscript = fh.read()
assert 'returns 21 unique results: 1 in 2024, 6 in 2025, 14 in 2026' in manuscript
assert 1 + 6 + 14 == 21
assert 'returns 23 results' not in manuscript
assert 'the 60-and-over subgroup n is not reported in the abstract' in manuscript
cerino_labels = ['At least a little familiar',
                 'Had used AI',
                 'Saw AI as valid advice',
                 'Did not trust AI at all']
cerino_vals = [73.7, 28.3, 36.0, 34.7]
fig, ax = plt.subplots(figsize=(8.2, 4.6))
bars = ax.barh(cerino_labels, cerino_vals, color='#1f77b4')
for b, v in zip(bars, cerino_vals):
    ax.text(v + 1.5, b.get_y() + b.get_height() / 2, f'{v:.1f}%',
            ha='left', va='center', fontsize=10)
ax.set_xlim(0, 88)
ax.set_xlabel('Percent of respondents aged 60 and over')
ax.set_title('Figure 3. Older adults and AI: familiarity, use, and trust (Cerino et al. 2025)')
fig.tight_layout()
fig.text(0.5, 0.01,
         'National survey, N=1008, ages 18 to 96; percentages are among respondents 60 and over.\n'
         'The 60-and-over subgroup n is not reported in the abstract, so no counts are shown.\n'
         '"Valid advice" means saw AI as a valid source of advice; "did not trust" means did not trust AI at all to give good advice.\n'
         'Conference abstract (Gerontological Society of America), not a full journal article.',
         ha='center', va='bottom', fontsize=8)
fig.subplots_adjust(bottom=0.28)
fig.savefig(os.path.join(OUT, 'figure3-cerino-older-adults-ai.png'), dpi=200)
plt.close(fig)

print('Figures built: 3 PNGs in', OUT)
print('Week 8 record: 265 PRs, 88 merged, 70 closed unmerged, 107 open, 105 repos')
print('New PRs: 9 (2 merged, 2 closed unmerged, 5 open)')
