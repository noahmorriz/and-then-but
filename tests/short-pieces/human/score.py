"""Decode the human blind vote and compare it with the two AI judges."""
import json, pathlib
H = pathlib.Path(__file__).parent
votes = json.loads((H / 'votes.json').read_text())
ranks = json.loads((H.parent / 'rankings.json').read_text())
pick = {t: v.get(v['vote'], 'same') for t, v in votes.items()}
for t, p in pick.items():
    print(f'{t:20}{p}')
print({k: list(pick.values()).count(k) for k in ('skill', 'none', 'same')})
real = {t: p for t, p in pick.items() if p != 'same'}
for judge, r in ranks.items():
    same = sum((r[t].index('skill') < r[t].index('none')) == (p == 'skill') for t, p in real.items())
    print(f'{judge} agrees with the human on {same} of {len(real)}')
