"""Build blind judge packets: 4 versions per prompt in a random order, bold markers removed from all."""
import json, pathlib, random, re
B=pathlib.Path(__file__).parent
T=[p.stem for p in sorted((B/'outputs/none').glob('*.md'))]
key={}
(B/'judges').mkdir(exist_ok=True)
for judge,seed in (('opus',4101),('sonnet',9207)):
    r=random.Random(seed); key[judge]={}
    for half,ts in (('a',T[:5]),('b',T[5:])):
        s=[]
        for t in ts:
            arms=['none','line','placebo','skill']; r.shuffle(arms)
            key[judge][t]=dict(zip('PQRS',arms))
            s.append(f'##### {t[:3]}')
            for L,a in zip('PQRS',arms):
                x=(B/f'outputs/{a}/{t}.md').read_text().strip().replace('**','')
                x=re.sub(r'\n{2,}','\n',x)
                x=re.sub(r'^\|[-| ]+\|$\n?','',x,flags=re.M)
                s.append(f'--- {L}\n{x}')
        (B/f'judges/packet-{judge}-{half}.txt').write_text('\n'.join(s)+'\n')
(B/'judges/key.json').write_text(json.dumps(key,indent=1))
