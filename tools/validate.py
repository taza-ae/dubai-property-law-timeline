#!/usr/bin/env python3
"""Check data/timeline.csv: required fields, dates, ids, and that every amends / amended_by / replaced_by / related
reference points to an existing row and is mirrored on the other side; timeline.json holds the same rows; the notes
are written for readers.
With --check-links, also fetch every official link (English, Arabic, DLD book) and report any that does not answer
with HTTP 200; add --archive to fetch the Wayback Machine copies too. Standard library only. MIT licence, see tools/LICENSE."""
import csv, json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'timeline.csv'), encoding='utf-8')))
by = {r['id']: r for r in rows}; bad = []
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
STATUS = {'current', 'amended', 'amending', 'repealed', 'time-limited', 'unclear', 'explanatory note'}
if len(by) != len(rows): bad.append('duplicate ids')
for r in rows:
    i = r['id']
    for f in ('id', 'type', 'year', 'title_ar', 'what_changed', 'status', 'subject'):
        if not r[f].strip(): bad.append(f'{i}: empty {f}')
    if not (r['title_en'] or r['title_ar']): bad.append(f'{i}: no title')
    for f in ('date_issued', 'date_published', 'in_force_date'):
        if r[f] and not DATE.match(r[f]): bad.append(f'{i}: bad {f} {r[f]}')
    if not (r['date_issued'] or r['date_published']): bad.append(f'{i}: no date')
    if r['date_issued'] and r['date_issued'][:4] != r['year']: bad.append(f'{i}: year differs from date_issued')
    if r['status'] not in STATUS: bad.append(f'{i}: unknown status {r["status"]}')
    if not (r['url_en'] or r['url_ar'] or r['url_dld_compilation']): bad.append(f'{i}: no official link')
    for f, back in (('amends', 'amended_by'), ('amended_by', 'amends'), ('replaced_by', 'repeals'), ('related', None)):
        for t in filter(None, r[f].split(';')):
            if t not in by: bad.append(f'{i}: {f} -> {t} is not a row'); continue
            if back and i not in by[t][back].split(';'): bad.append(f'{i}: {f} -> {t} is not mirrored in {t}.{back}')
# the two editions hold the same rows
with open(os.path.join(ROOT, 'data', 'timeline.json'), encoding='utf-8') as f:
    same = [v for v in json.load(f).values() if isinstance(v, list) and v and isinstance(v[0], dict)][0]
if [r['id'] for r in rows] != [r['id'] for r in same]: bad.append('timeline.csv and timeline.json list different rows')
for r, j in zip(rows, same):
    for f in ('title_en', 'title_ar', 'date_issued', 'what_changed', 'in_force', 'status', 'note'):
        if r[f] != (j.get(f) or ''): bad.append(f'{r["id"]}: {f} differs between timeline.csv and timeline.json')
# a note is written for the reader: no answer codes, file handling or column names
OURS = re.compile(r'\b(?:40[0-9]|200|guess\w*|scrap\w*|crawl\w*|search hit|HTML|DLP)\b|\b[a-z]+_[a-z_]+\b|\bx-[a-z]', re.I)
for r in rows:
    m = OURS.search(r['note'])
    if m: bad.append(f'{r["id"]}: working note "{m.group(0)}" in the note')
if '--check-links' in sys.argv:
    urls = sorted({(r['id'], r[f]) for r in rows for f in ('url_en', 'url_ar', 'url_dld_compilation') + (('url_archive',) if '--archive' in sys.argv else ()) if r[f]})
    for i, u in urls:
        try:
            q = urllib.request.Request(u.split('#')[0], headers={'User-Agent': 'Mozilla/5.0 (link check)'})
            code = urllib.request.urlopen(q, timeout=60).status
        except Exception as e:
            code = getattr(e, 'code', str(e)[:60])
        if code != 200: bad.append(f'{i}: {u} answered {code}')
    print(f'{len(urls)} links fetched')
for b in bad: print(b)
print(f'{len(rows)} instruments checked, {len(bad)} problems')
sys.exit(1 if bad else 0)
