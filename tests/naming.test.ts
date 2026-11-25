import {expect,it} from 'vitest';
import {countries,editions,matchCountry} from '../src/game/naming';

it('recognizes every country by its display name and common alternate spellings',()=>{
  expect(Object.keys(countries)).toHaveLength(197);
  for(const [code,country] of Object.entries(countries)) expect(matchCountry(country.name)).toEqual([code]);
  expect(matchCountry('  sao tome and principe ')).toEqual(['ST']);
  expect(matchCountry('U.K.')).toEqual(['GB']);
});
it('evaluates all 50 levels worldwide, using reported statistical observations',()=>{
  expect(editions).toHaveLength(10);
  for(const edition of editions){
    expect(edition.rounds).toHaveLength(5);
    for(const {answers} of edition.rounds){
      expect(answers.length).toBeGreaterThan(0);
      expect(answers.every(code=>countries[code])).toBe(true);
      expect(new Set(answers).size).toBe(answers.length);
    }
  }
  const first=editions[0].rounds[0];
  expect(first.field).toBe('EG.ELC.RNEW.ZS');
  expect(first.answers.sort()).toEqual(Object.keys(first.values).filter(c=>first.values[c]!>50).sort());
  expect(first.answers).toContain('NO');
  expect(first.answers).not.toContain('JP');
});
