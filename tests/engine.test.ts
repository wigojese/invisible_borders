import { describe, expect, it } from 'vitest';
import { scoreFromCounts, evaluateRound, initialRun, reduceRun } from '../src/game/engine';

const round = {
  id: 'test-fixture',
  eligible: ['US','CA','MX','BR','JP','KR','IN','SG','GB','FR','DE','GE','IT','ES','TR','IR'],
  answers: ['US','CA','MX','BR','JP'],
} as const;

describe('approved baseline-adjusted F0.7 scoring', () => {
  it('matches stage 2 reference scores', () => {
    expect(scoreFromCounts(16,5,5,0)).toBe(1000);
    expect(scoreFromCounts(16,5,5,1)).toBe(802);
    expect(scoreFromCounts(16,5,4,0)).toBe(873);
    expect(scoreFromCounts(16,5,4,1)).toBe(665);
    expect(scoreFromCounts(16,5,5,11)).toBe(0);
  });
  it('classifies hits, extras, and misses consistently', () => {
    const result = evaluateRound(round, ['US','CA','DE']);
    expect([result.tp,result.fp,result.fn,result.tn]).toEqual([2,1,3,10]);
    expect(result.stateByCode.US).toBe('hit');
    expect(result.stateByCode.DE).toBe('extra');
    expect(result.stateByCode.MX).toBe('missed');
  });
  it('does not allow updates after locking', () => {
    const start = initialRun([round]);
    const chosen = reduceRun(start,{type:'TOGGLE',code:'US'},[round]);
    const locked = reduceRun(chosen,{type:'LOCK'},[round]);
    expect(locked.phase).toBe('revealed');
    expect(reduceRun(locked,{type:'TOGGLE',code:'CA'},[round])).toBe(locked);
  });
});
