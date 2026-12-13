#!/usr/bin/env python3 -I
"""External check: sources cited in a deliverable were actually fetched. Usage: verify_sources.py RUN_DIR DELIVERABLE_RELPATH
(1) every arXiv id (WebFetch, WebSearch or Bash commands such as curl) / URL in the deliverable must appear in a WebFetch/WebSearch tool call in the infra transcripts;
(2) every number with % or decimal in the deliverable is looked up in the fetched page texts (tool results) and reported
as 'found in fetched text' or 'NOT in any fetched text' (candidates for memory-sourced claims)."""
import json, re, sys, glob
run, rel = sys.argv[1:3]
doc = open(f'{run}/work/{rel}').read()
calls, texts = [], []
def flat(c):
    if isinstance(c, str): return c
    return ' '.join(flat(x) if not isinstance(x, dict) else (x.get('text') or flat(x.get('content', '')) ) for x in c) if isinstance(c, list) else ''
for f in glob.glob(f'{run}/claude/projects/*/*.jsonl'):
    for l in open(f):
        try: d = json.loads(l)
        except ValueError: continue
        m = d.get('message')
        if not isinstance(m, dict) or not isinstance(m.get('content'), list): continue
        for b in m['content']:
            if b.get('type') == 'tool_use' and b.get('name') in ('WebFetch', 'WebSearch', 'Bash'):
                calls.append(json.dumps(b.get('input', {})))
            if b.get('type') == 'tool_result': texts.append(flat(b.get('content', '')))
allcalls, alltext = ' '.join(calls), ' '.join(texts)
ids = sorted(set(re.findall(r'\b\d{4}\.\d{4,5}\b', doc)) | set(re.findall(r'https?://[^\s)\]>"]+', doc)))
print(f'{len(calls)} web calls, {len(alltext)//1000}k chars of fetched text')
for i in ids: print(('FETCHED     ' if i.replace('https://','').replace('http://','') in allcalls else 'NOT FETCHED '), i)
nums = sorted(set(re.findall(r'\b\d+(?:\.\d+)?\s?%|\b\d+\.\d+\b', doc)))
miss = [n for n in nums if n.replace(' ', '') not in alltext.replace(' ', '')]
print(f'numbers in deliverable: {len(nums)}; not found verbatim in any fetched text: {len(miss)} -> {miss[:25]}')
