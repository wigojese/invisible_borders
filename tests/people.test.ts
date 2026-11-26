import {expect,it} from 'vitest';
import {comparePeople,findPerson,people} from '../src/people/people';

it('compares both birthplace and era, including a gap of exactly 100 years',()=>{
  const answer={region:'Asia',born:1800};
  expect(comparePeople(answer,{region:'Asia',born:1700})).toEqual({region:'Same region',time:'Same era (within 100 years)'});
  expect(comparePeople(answer,{region:'Africa',born:1900})).toEqual({region:'Different region',time:'Same era (within 100 years)'});
  expect(comparePeople(answer,{region:'Asia',born:1901}).time).toBe('Answer born earlier');
  expect(comparePeople(answer,{region:'Africa',born:1699}).time).toBe('Answer born later');
});
it('has eight distinct clues for each person and recognizes alternative spellings',()=>{
  for(const p of people){
    expect(new Set(p.clues).size).toBe(8);
    expect(findPerson(p.name)).toBe(p);
  }
  expect(findPerson('Georgia O\'Keeffe')?.born).toBe(1887);
  expect(findPerson('MOZART')?.born).toBe(1756);
});

it('has at least 1000 distinct playable people and consistent categories and comparisons',()=>{
  expect(new Set(people.map(p=>p.name)).size).toBe(people.length);
  expect(people.length).toBeGreaterThanOrEqual(1000);
  expect(people.filter(p=>p.category==='Rulers').length).toBeGreaterThanOrEqual(10);
  for(const person of people){
    expect(person.clues).toHaveLength(8);
    expect(['Europe','Asia','Africa','North America','South America','Oceania']).toContain(person.region);
    expect(person.clues.every(c=>c.trim().length>0)).toBe(true);
  }
});
