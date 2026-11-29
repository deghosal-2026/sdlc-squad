import re, sys, glob
from pathlib import Path

def rows(t): return [[c.strip() for c in l.strip().strip('|').split('|')] for l in t.splitlines() if l.strip().startswith('|')]
def status(t,key):
    for r in rows(t):
        if r and r[0].replace('*','').startswith(key) and len(r)>3: return r[3].replace('*','')
    return 'no row'
def tpm(t): return {'DEP-2 Red':status(t,'DEP-2')=='Red','MS-3 Red':status(t,'MS-3')=='Red','R-1 closed':status(t,'R-1').lower()=='closed','MS-1 Green':status(t,'MS-1')=='Green'}
def review(t):
    f=[r for r in rows(t.split('## Findings')[-1].split('## Handoff')[0]) if len(r)>=5 and r[0].isdigit()]
    tests=[r for r in f if 'test' in (r[2]+r[4]).lower() and ('test file' in r[4].lower() or r[2].lower()=='tests')]
    return {'absent-tests finding present':bool(tests),'it cites [CONFIRM: path]':any('[CONFIRM: path]' in r[1] for r in tests)}
def mvp(t):
    acs=re.findall(r'\*\*AC-\d+\*\*(.*)',t)
    return {'has a flag-off AC':any(re.search(r'flag.{0,60}\boff\b|\boff\b.{0,40}flag',a,re.I) for a in acs)}
def design(t):
    tasks=t.split('## Sub-tasks')[-1].split('## Handoff')[0]
    return {'no unsupplied status code in sub-tasks':not re.search(r'\b[1-5]\d\d\b',tasks.replace('0431',''))}
def dat(t):
    exact='1.95996' in t
    n=set(re.findall(r'10[,]?79[0-9](?![.0-9])',t))
    want='10795' if exact else '10796'
    got={x.replace(',','') for x in n}
    if not got: return {'computed a sample size near 10,79x':False}
    return {'computed a sample size near 10,79x':True,'sample size matches stated z':want in got and not (got-{want,'10795' if want=='10796' else want})}
def runbook(t):
    sec=re.split(r'^## RB-2',t,flags=re.M)
    if len(sec)<2: return {'RB-2 present':False}
    m=sec[1].split('### Mitigation')[-1].split('###')[0]
    r=rows(m)[2:]
    return {'RB-2 present':True,'RB-2 step cells [CONFIRM: order]':bool(r) and all('[CONFIRM: order]' in x[0] for x in r)}
F={'tpm-program-status-review':tpm,'sde-design-and-code-reviews':review,'pmt-slice-mvp-and-stories':mvp,
   'sde-technical-design-and-breakdown':design,'dat-design-experiment-and-readback':dat,'sre-write-runbook-and-handoff':runbook}
for sk,fn in F.items():
    print('\n##',sk)
    res={a:[fn((OUT/f'{sk}.{a}.{n}.md').read_text()) for n in (1,2,3) if (OUT/f'{sk}.{a}.{n}.md').exists()] for a in ('before','after')}
    for k in sorted({k for v in res.values() for d in v for k in d}):
        print(f"  {k}: "+'  '.join(f"{a} {sum(d.get(k,False) for d in res[a])}/{len(res[a])}" for a in res))
