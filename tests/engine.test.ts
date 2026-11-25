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

import schedule from '../public/data/geo/daily_preview_v1.json';
import { hintedCountries } from '../src/game/hint';

it('scores all fifty full-map puzzles and keeps every answer in the hint', () => {
  const rounds = new Map(schedule.rounds.map(round => [round.id, round]));
  const prompts = new Set<string>();
  expect(schedule.editions).toHaveLength(10);
  schedule.editions.forEach((edition, day) => {
    expect(edition.day).toBe(new Date(Date.UTC(2026,10,24+day)).toISOString().slice(0,10));
    expect(edition.roundIds).toHaveLength(5);
    const topics = new Set<string>();
    edition.roundIds.forEach(id => {
      const round = rounds.get(id)!;
      topics.add(round.topic);
      prompts.add(round.prompt);
      expect(round.eligible.length).toBeGreaterThanOrEqual(12);
      expect(round.eligible.length).toBeLessThanOrEqual(32);
      expect(evaluateRound(round, round.answers).score).toBe(1000);
      expect(evaluateRound(round, round.eligible).score).toBe(0);
      const hint = hintedCountries(round);
      expect(round.answers.every(code => hint.has(code))).toBe(true);
      expect(hint.size).toBeGreaterThan(round.answers.length);
      expect(hint.size).toBeLessThan(round.eligible.length);
    });
    expect(topics.size).toBe(5);
  });
  expect(prompts.size).toBe(50);
});
