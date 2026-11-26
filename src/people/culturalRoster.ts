import snapshot from '../../data/people/pantheon.json' with {type:'json'};
import type {Person} from './people';

export const culturalRoster:Person[]=snapshot.map(row=>{
  const [name,category,occupation,year,city,country,region,tags,slug]=row as [string,string,string,number,string,string,string,string[],string];
  const born=Math.abs(year);
  const era=year<0?' BCE':'';
  const century=Math.ceil(born/100);
  const period=(century-1)*100+1+'–'+century*100+era;
  const clues=[occupation,tags[0]??period,'Roots in '+region,tags[1]??'Born in the '+Math.floor(born/10)*10+'s'+era,
    'Birth country · '+country,tags[2]??(tags[0]?period:'Name starts with '+name[0]),'Birthplace · '+city,'Birth year · '+born+era];
  return {name,category,born:year,region,birthplace:city+', '+country,clues,
    source:'https://en.wikipedia.org/wiki/'+encodeURIComponent(slug)};
});
