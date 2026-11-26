import {culturalRoster} from './culturalRoster';
import laureates from '../../data/people/laureates.json' with {type:'json'};
import figures from '../../data/people/figures.json' with {type:'json'};
import {rulers} from './rulers';
export type Person = {
  name: string; category: string; region: string; birthplace: string; born: number;
  clues: string[]; source: string; aliases?: string[];
};

// Regions follow continents of birth. Clues progress from broad associations to signature works.
const original: Person[] = [
  ...figures,
  ...rulers,
  ...laureates,
  {name:'Frida Kahlo', category:'Visual arts', region:'North America', birthplace:'Coyoacán, Mexico', born:1907,
    clues:['Oil paint','Self-portraits','A house turned museum','A childhood spent in Mexico','Monkeys in the frame','Married a muralist','The Blue House','Painted while recovering from injuries'],source:'Frida-Kahlo'},
  {name:'Katsushika Hokusai', aliases:['Hokusai'],category:'Visual arts',region:'Asia',birthplace:'Edo, Japan',born:1760,
    clues:['Ink drawings','Printed landscapes','An artist with many names','Woodblock prints','Edo street life','Thirty-six mountain views','Mount Fuji','Sketched everyday trades'],source:'Hokusai'},
  {name:"Georgia O’Keeffe",category:'Visual arts',region:'North America',birthplace:'Wisconsin, United States',born:1887,
    clues:['Oil paint','Close-up views','Wide open spaces','New York skyscrapers','Desert bones','A home in New Mexico','Oversized flowers','Worked in charcoal'],source:'Georgia-OKeeffe'},
  {name:'Vincent van Gogh',aliases:['Van Gogh'],category:'Visual arts',region:'Europe',birthplace:'Zundert, Netherlands',born:1853,
    clues:['Oil paint','Self-portraits','Letters to a brother','A yellow house','Paintings made in Arles','A bedroom painted in blue','Trained in the Netherlands','Used thick ridges of paint'],source:'Vincent-van-Gogh'},
  {name:'Marie Curie',aliases:['Maria Skłodowska-Curie','Marie Skłodowska Curie'],category:'Science',region:'Europe',birthplace:'Warsaw, present-day Poland',born:1867,
    clues:['Laboratory notebooks','A family of scientists','Work in Paris','Pitchblende','Mobile X-ray units','Two Nobel disciplines','Polonium and radium','Research on radioactivity'],source:'Marie-Curie'},
  {name:'Galileo Galilei',aliases:['Galileo'],category:'Science',region:'Europe',birthplace:'Pisa, present-day Italy',born:1564,
    clues:['Mathematics','Moving bodies','Inclined planes','A telescope turned skyward','Mountains on the Moon','Phases of Venus','Four moons of Jupiter','Built instruments in Padua'],source:'Galileo-Galilei'},
  {name:'C. V. Raman',aliases:['Chandrasekhara Venkata Raman','Raman'],category:'Science',region:'Asia',birthplace:'Tiruchirappalli, India',born:1888,
    clues:['Physics','Musical instruments','Experiments with light','Research in Calcutta','Light passing through liquids','A shift in wavelength','Nobel Prize in Physics, 1930','Founded a research institute'],source:'Chandrasekhara-Venkata-Raman'},
  {name:'Wangari Maathai',category:'Science',region:'Africa',birthplace:'Nyeri, Kenya',born:1940,
    clues:['Biology','University teaching','Community organizing','Tree nurseries','Women planting trees','Forest conservation in Kenya','Nobel Peace Prize, 2004','The Green Belt Movement'],source:'Wangari-Maathai'},
  {name:'Jane Austen',category:'Literature',region:'Europe',birthplace:'Steventon, England',born:1775,
    clues:['Novels','Social observation','Marriage proposals','English country houses','Published anonymously','A clergyman’s daughter','Worked on small sheets of paper','Revised manuscripts in Hampshire'],source:'Jane-Austen'},
  {name:'Chinua Achebe',category:'Literature',region:'Africa',birthplace:'Ogidi, Nigeria',born:1930,
    clues:['Novels','Village life','Oral tradition','Stories written in English','Igbo proverbs','Worked in broadcasting','Edited a series of African writers','Taught at American universities'],source:'Chinua-Achebe'},
  {name:'Rabindranath Tagore',aliases:['Tagore'],category:'Literature',region:'Asia',birthplace:'Calcutta, India',born:1861,
    clues:['Poetry','Songs','Painting late in life','Writing in Bengali','A school at Santiniketan','Songs that became national anthems','Nobel Prize in Literature, 1913','Founded an experimental school'],source:'Rabindranath-Tagore'},
  {name:'Maya Angelou',category:'Literature',region:'North America',birthplace:'St. Louis, United States',born:1928,
    clues:['Poetry','Stage performance','Autobiography','Childhood years in Arkansas','Civil rights activism','A presidential inauguration poem','Worked abroad as a journalist','Directed a feature film'],source:'Maya-Angelou'},
  {name:'Wolfgang Amadeus Mozart',aliases:['Mozart'],category:'Music',region:'Europe',birthplace:'Salzburg, present-day Austria',born:1756,
    clues:['Keyboards','Concert tours','Opera','A performing sister','A childhood in Salzburg','Played the violin','Worked for an archbishop','Settled in Vienna'],source:'Wolfgang-Amadeus-Mozart'},
  {name:'Ludwig van Beethoven',aliases:['Beethoven'],category:'Music',region:'Europe',birthplace:'Bonn, present-day Germany',born:1770,
    clues:['Piano','String quartets','Symphonies','A move to Vienna','Progressive hearing loss','Used conversation books','Studied with Haydn','Added voices to a symphony'],source:'Ludwig-van-Beethoven'},
  {name:'Duke Ellington',aliases:['Edward Kennedy Ellington'],category:'Music',region:'North America',birthplace:'Washington, D.C., United States',born:1899,
    clues:['Piano','Dance bands','Orchestral suites','Jazz in Harlem','The Cotton Club','A partnership with Billy Strayhorn','Toured with his own orchestra','Wrote for individual soloists'],source:'Duke-Ellington'},
  {name:'Ravi Shankar',category:'Music',region:'Asia',birthplace:'Varanasi, India',born:1920,
    clues:['Strings','International tours','A childhood on stage','Hindustani classical music','Music for Satyajit Ray','A teacher to George Harrison','The Concert for Bangladesh','The sitar'],source:'Ravi-Shankar'},
];

const normalize=(s:string)=>s.normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]/gu,'');
const knownNames=new Set(original.flatMap(p=>[p.name,...(p.aliases??[])]).map(normalize));
export const people:Person[]=[...original,...culturalRoster.filter(p=>!knownNames.has(normalize(p.name)) &&
  !original.some(o=>o.born===p.born && (normalize(p.name).startsWith(normalize(o.name)) || normalize(o.name).startsWith(normalize(p.name)))))];
export function suggestPeople(query:string) {
  const term=normalize(query);
  if(!term)return [];
  return people.filter(p=>[p.name,...(p.aliases??[])].some(n=>normalize(n).includes(term)))
    .sort((a,b)=>a.name.localeCompare(b.name)).slice(0,8);
}
export function findPerson(name:string) {
  return people.find(person=>[person.name,...(person.aliases??[])].some(alias=>normalize(alias)===normalize(name)));
}
export function comparePeople(answer:Pick<Person,'region'|'born'>,guess:Pick<Person,'region'|'born'>) {
  const difference=answer.born-guess.born;
  return {
    region: answer.region===guess.region?'Same region':'Different region',
    time: Math.abs(difference)<=100?'Same era (within 100 years)':difference<0?'Answer born earlier':'Answer born later',
  };
}
