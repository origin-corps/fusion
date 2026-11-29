# -*- coding: utf-8 -*-
"""STEP 1 acceptance check (independent re-derivation).

Re-reads the 8 sources from disk, re-parses the WRITTEN master plan, and asserts:
  1. every source heading has EXACTLY one §10X table row
  2. every row's status is one of covered/partial/missing
  3. every partial/missing row references >=1 gap id that exists
  4. every gap id in the G-list is referenced by >=1 row (no orphan gaps)
  5. the G-list has exactly 13 entries, G-1..G-13
  6. §9b.1 no longer carries the stale claims
  7. §9b.2 exists and names both quant tracks
  8. the new Phase-0 bullets exist
  9. §16 carries the Step-1 entry
 10. H2 sequence is contiguous
"""
import re, os, sys

PLAN = r'C:\Users\thaku\Workspaces\fusion\.plan\pasted-content-id-43ed-ye-aur-melodic-puddle.md'
SRC = [
    ('SPEC-INFERNO', r'C:\Users\thaku\Workspaces\fusion\transformers\INFERNO.md'),
    ('DEFECTS', r'C:\Users\thaku\Workspaces\fusion\.plan\review-tracking\DEFECTS.md'),
    ('OC-MASTER', r'C:\Users\thaku\Workspaces\fusion\.plan\review-tracking\MASTER_PLAN.md'),
    ('OC-PLAN', r'C:\Users\thaku\Workspaces\fusion\.plan\docs\operation-clean\PLAN.md'),
    ('OC-LADDER', r'C:\Users\thaku\Workspaces\fusion\.plan\docs\operation-clean\LADDER.md'),
    ('OC-DECISIONS', r'C:\Users\thaku\Workspaces\fusion\.plan\docs\operation-clean\DECISIONS.md'),
    ('OC-WORKTREE', r'C:\Users\thaku\Workspaces\fusion\.plan\docs\operation-clean\WORKING-TREE.md'),
    ('TF-PROGRESS', r'C:\Users\thaku\Workspaces\fusion\transformers\PROGRESS.md'),
]

fails = []
def check(cond, msg):
    print(('  PASS  ' if cond else '  FAIL  ') + msg)
    if not cond:
        fails.append(msg)


def norm_key(txt):
    key = re.sub(r'^\d+(\.\d+)*\s*[.—–-]?\s*', '', txt)
    key = re.sub(r'^D-\d+\s*[·—-]\s*', '', key)
    return key.strip()


# ---- 1. re-derive headings from disk
want = set()
for tag, path in SRC:
    for l in open(path, encoding='utf-8', errors='replace').read().split('\n'):
        m = re.match(r'^(#{2,4})\s+(.*)$', l)
        if m:
            want.add((tag, norm_key(m.group(2))))
print('source headings re-derived from disk: %d' % len(want))

# ---- 2. read the written plan
txt = open(PLAN, encoding='utf-8').read()
lines = txt.split('\n')
print('plan bytes=%d lines=%d\n' % (len(txt.encode('utf-8')), len(lines)))

# ---- 3. locate §10X and parse its table rows
i0 = next((i for i, l in enumerate(lines) if l.startswith('## 10X.')), None)
i1 = next((i for i, l in enumerate(lines)
            if i > (i0 or 0) and l.startswith('## ') and not l.startswith('## 10X.')), None)
check(i0 is not None and i1 is not None, '§10X section exists and is followed by the next H2 (§10Y)')
if i0 is None or i1 is None:
    print('\nABORT'); sys.exit(1)
sec = lines[i0:i1]

rows = {}
dupes = []
for l in sec:
    if not l.startswith('|'):
        continue
    p = [c.strip() for c in l.strip().strip('|').split('|', 4)]
    if len(p) != 5:
        continue
    if p[0] not in {t for t, _ in SRC}:
        continue
    key = p[1].strip('`')
    if (p[0], key) in rows:
        dupes.append((p[0], key))
    rows[(p[0], key)] = (p[2].strip('*'), p[3], p[4])

print('\n--- 1. coverage ---')
print('  table rows parsed: %d' % len(rows))
missing_rows = sorted(want - set(rows))
extra_rows = sorted(set(rows) - want)
check(not missing_rows, 'every source heading has a row  (%d unmapped)' % len(missing_rows))
for r in missing_rows[:15]:
    print('        MISSING ROW: %s | %s' % r)
check(not extra_rows, 'no row refers to a non-existent heading  (%d extras)' % len(extra_rows))
for r in extra_rows[:15]:
    print('        EXTRA ROW: %s | %s' % r)
check(not dupes, 'no duplicate rows  (%d dupes)' % len(dupes))

print('\n--- 2. statuses ---')
bad = [(k, v[0]) for k, v in rows.items() if v[0] not in ('covered', 'partial', 'missing')]
check(not bad, 'every status is covered/partial/missing  (%d bad)' % len(bad))
empty_notes = [k for k, v in rows.items() if len(v[2]) < 8]
check(not empty_notes, 'every row carries a note  (%d empty)' % len(empty_notes))
for k in empty_notes[:10]:
    print('        SHORT NOTE: %s | %s  ->  %r' % (k[0], k[1], rows[k][2]))

# ---- 4. gap list
gaps = set(re.findall(r'\*\*(GAP-\d+)\s+—', '\n'.join(sec)))
gap_ids_in_list = sorted(gaps, key=lambda g: int(g.split('-')[1]))
print('\n--- 3. gap list ---')
print('  gaps defined: %s' % gap_ids_in_list)
check(len(gap_ids_in_list) == 13, 'exactly 13 gaps defined (found %d)' % len(gap_ids_in_list))
check(gap_ids_in_list == ['GAP-%d' % i for i in range(1, 14)], 'gaps are G-1..G-13 with no gaps in the sequence')

referenced = set()
for k, v in rows.items():
    referenced |= set(re.findall(r'GAP-\d+', v[1]))
print('  gaps referenced by rows: %s' % sorted(referenced, key=lambda g: int(g.split('-')[1])))
check(referenced <= gaps, 'every gap referenced by a row is defined  (%s)' % (referenced - gaps))
orphan = gaps - referenced
check(not orphan, 'no orphan gap (defined but never referenced)  %s' % sorted(orphan))

unref = []
for k, v in rows.items():
    if v[0] in ('partial', 'missing') and not re.search(r'GAP-\d+', v[1]):
        unref.append(k)
check(not unref, 'every partial/missing row cites a gap  (%d without)' % len(unref))
for k in unref[:10]:
    print('        NO GAP CITED: %s | %s' % k)

covered_with_gap = [k for k, v in rows.items() if v[0] == 'covered' and re.search(r'GAP-\d+', v[1])]
print('  (info) rows marked covered that also cite a gap: %d' % len(covered_with_gap))

print('\n--- 4. §9b.1 staleness cleared ---')
# scope the check to the §9b.1 section only — §10X intentionally QUOTES the stale claim (gap G-11)
ia = next((i for i, l in enumerate(lines) if l.startswith('### 9b.1')), None)
ib = next((i for i, l in enumerate(lines) if i > (ia or 0) and l.startswith('### 9b.2')), None)
check(ia is not None and ib is not None, '§9b.1 and §9b.2 sections are locatable')
sec_9b1 = '\n'.join(lines[ia:ib]) if (ia is not None and ib is not None) else ''
# a stale string is only allowed inside the sentence that ATTRIBUTES it to the old version
sents = re.split(r'(?<=[.\n])\s+', sec_9b1)
for bad_str in ['all return **1.0f**', '`types.h:200`', '`types.h:222`', '`types.h:223**',
                '`types.h:197`', 'uncommitted in-flight work']:
    if bad_str.endswith('**'):
        continue
    hits = [s for s in sents if bad_str in s]
    attributed = all(('previous version' in s or 'claimed' in s or 'The previous' in s) for s in hits)
    check(attributed, '§9b.1: "%s" appears only as an attributed quote (%d hits)' % (bad_str, len(hits)))
check('The previous version of this section claimed' in sec_9b1,
      '§9b.1 explicitly attributes the old claim instead of repeating it')
check('RE-BASED 2026-11-10' in sec_9b1, '§9b.1 carries the RE-BASED marker')
check('types.h:295' in sec_9b1 and 'types.h:48' in sec_9b1, '§9b.1 cites the verified live anchors 295 / 48')
check('no (retired id)' in sec_9b1, '§9b.1 marks Q_1_5 / Q_G_1_5 as retired ids')

print('\n--- 5. §9b.2 both quant tracks ---')
check('### 9b.2 Both quant tracks' in txt, '§9b.2 exists')
check('Track A' in txt and 'Track B' in txt, 'both tracks are named')
check('1.5 BPW *on a looped* model' in txt, 'the intersection gap is stated')
for pid in ['2605.16343', '2610.16368', '2609.30820']:
    check(pid in txt, 'loop-quant paper %s cited' % pid)

print('\n--- 6. Phase-0 bullets ---')
for b in ['State the 32× Inferno speed bar as a V-gate',
          'Correct the backend count and adopt the fail-loud contract',
          'Decide the training-engine scope',
          'Add the missed sweep site',
          'Decide MTP vs DSpine',
          'Decide the modality + decisions-model scope',
          'Carry the Operation Clean quality gates into this plan']:
    check(b in txt, 'Phase-0 bullet present: %s' % b[:46])

print('\n--- 7. §16 entry ---')
check('### 2026-11-10 (Step 1)' in txt, '§16 carries the Step-1 entry')

print('\n--- 8. H2 contiguity ---')
h2 = [l for l in lines if l.startswith('## ')]
keys = [l[3:].split('.')[0].strip() for l in h2]
print('  ' + ' -> '.join(keys))
expected = ['Context', '1', '2', '3', '3b', '3c', '4', '5', '5c', '5d', '5e', '5f',
            '6', '7', '8', '9', '9b', '10', '10X', '10Y', '11', '12', '13', '14', '15', '16']
check(keys == expected, 'H2 sequence matches the expected order (10X/10Y sit as §10 siblings)')

print('\n--- 9. structural ---')
check(txt.count(chr(96)) % 2 == 0, 'backticks balanced (%d)' % txt.count(chr(96)))
check('## 4. Neurons — Req 1' in txt, '§4 heading still present')

print('\n' + '=' * 70)
if fails:
    print('FAILED (%d):' % len(fails))
    for f in fails:
        print('  - ' + f)
    sys.exit(1)
print('ALL CHECKS PASSED')
print('  rows=%d  headings=%d  gaps=%d' % (len(rows), len(want), len(gap_ids_in_list)))
