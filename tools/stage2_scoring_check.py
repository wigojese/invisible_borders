#!/usr/bin/env python3
"""Stage-2 DESIGN-only score verification, not a production scoring engine.
Run: python3 tools/stage2_scoring_check.py
Data: entirely fictional, illustrative regions A-P.
"""
from decimal import Decimal, ROUND_HALF_UP
from itertools import combinations
B2=Decimal('0.49')

def calc(eligible, truth, selected):
    universe=set(eligible); target=set(truth); choice=set(selected)
    assert len(universe)==len(eligible) and 1 <= len(target) < len(universe)
    assert target <= universe and choice <= universe
    n=len(universe); k=len(target); tp=len(choice&target); fp=len(choice-target); fn=len(target-choice)
    p=Decimal(tp)/Decimal(len(choice)) if choice else Decimal(0)
    r=Decimal(tp)/Decimal(k)
    f=((Decimal(1)+B2)*Decimal(tp))/((Decimal(1)+B2)*Decimal(tp)+B2*Decimal(fn)+Decimal(fp)) if tp else Decimal(0)
    fb=((Decimal(1)+B2)*Decimal(k))/(B2*Decimal(k)+Decimal(n))
    raw=(f-fb)/(Decimal(1)-fb)
    score=int((max(Decimal(0),raw)*Decimal(1000)).quantize(Decimal(1),rounding=ROUND_HALF_UP))
    return dict(N=n,K=k,claimed=len(choice),TP=tp,FP=fp,FN=fn,P=p,R=r,F=f,F_all=fb,score=score)

eligible=list('ABCDEFGHIJKLMNOP')
truth=list('ADGIM')
scenarios=[
    ('None / abstain',[]),
    ('All countries',eligible),
    ('Perfect',truth),
    ('One extra',truth+['B']),
    ('One missing',list('ADGI')),
    ('One extra, one missing',list('ADGIB')),
    ('Three correct, zero extra',list('ADG')),
    ('Two correct, two extra',list('ADBE')),
    ('Three correct, five extra',list('ABCDEFGH')),
    ('Missing remote island M',list('ADGI')),
    ('Remote island M claimed with four misses',list('M')),
    ('Almost everything',list('ABCDEFGHIJKLMNO')),
    ('No correct, three extra',list('BCH')),
]
print('| Scenario | Claimed | TP | FP | FN | Fβ | Score |')
print('|---|---:|---:|---:|---:|---:|---:|')
for name,selection in scenarios:
    x=calc(eligible,truth,selection)
    print(f"| {name} | {x['claimed']} | {x['TP']} | {x['FP']} | {x['FN']} | {x['F']:.3f} | **{x['score']}** |")
print(f"Base F_all for N=16, K=5: {calc(eligible,truth,[])['F_all']:.6f}")
# exhaustive invariant validation for 2^16 possible selections
minscore=1000; maxscore=0; all_zero=True
for mask in range(1<<len(eligible)):
    picked=[eligible[i] for i in range(len(eligible)) if mask&(1<<i)]
    result=calc(eligible,truth,picked)
    score=result['score']
    minscore=min(minscore,score); maxscore=max(maxscore,score)
    if not (0<=score<=1000): raise AssertionError('Score out of bounds')
    if set(picked)==set(eligible) and score!=0: raise AssertionError('all must score zero')
    if set(picked)==set(truth) and score!=1000: raise AssertionError('perfect must score 1000')
    if not set(picked)&set(truth) and score!=0: raise AssertionError('no correct selections must score zero')
print(f'PASS: 65,536 subsets, score bounds [{minscore},{maxscore}], all/none zero, perfect 1000')
# check monotonically adding a correct unselected target never decreases score, and adding an incorrect target never increases score
for mask in range(1<<len(eligible)):
    picked={eligible[i] for i in range(len(eligible)) if mask&(1<<i)}
    base=calc(eligible,truth,picked)['score']
    for item in eligible:
        if item in picked: continue
        changed=calc(eligible,truth,picked|{item})['score']
        if item in truth and changed<base: raise AssertionError(f'TP marginal fail for {picked} + {item}')
        if item not in truth and changed>base: raise AssertionError(f'FP marginal fail for {picked} + {item}')
print('PASS: correct additions never reduce score; incorrect additions never increase score')
