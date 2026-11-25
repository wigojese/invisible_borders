import {useEffect,useState} from 'react';
import {editions,type NamingRun} from './naming';

function playerId() {
  const key='invisibleBorders.player.v1';
  const existing=localStorage.getItem(key);
  if(existing)return existing;
  const id=crypto.randomUUID();
  localStorage.setItem(key,id);
  return id;
}
export function DailyBar({day,run,practice}:{day:string;run:NamingRun;practice:boolean}){
  const [stats,setStats]=useState<{average:number|null;players:number}|null>(null);
  const [offline,setOffline]=useState(false);
  const score=run.rounds.reduce((sum,r)=>sum+r.found.length,0);
  useEffect(()=>{
    const controller=new AbortController();
    let timeout=0;
    let submitted=false;
    async function sync(){
      try{
        const started=!practice && run.rounds.some(r=>r.start>0);
        const options=started&&!submitted?{method:'POST',headers:{'Content-Type':'application/json'},
          body:JSON.stringify({player:playerId(),rounds:run.rounds.map(r=>r.found)})}:{};
        const response=await fetch('/api/statistics-average/'+day,{...options,signal:controller.signal});
        if(!response.ok)throw Error();
        const data=await response.json();
        if(!controller.signal.aborted){submitted=true;setStats(data);setOffline(false);}
      }catch{if(!controller.signal.aborted)setOffline(true);}
      if(!controller.signal.aborted)timeout=window.setTimeout(sync,4000);
    }
    void sync();
    return ()=>{controller.abort();clearTimeout(timeout);};
  },[day,run,practice]);
  const avg=stats?.average;
  const max=editions.find(edition=>edition.day===day)!.rounds.reduce((n,r)=>n+r.answers.length,0);
  return <section className="score-strip" aria-label="Score comparison">
    <div><strong>{practice?'Practice score':'Your daily score'} <b>{score}</b></strong>
      <span className="average-label">Daily average <b>{offline?'Unavailable':avg==null?'—':Number(avg.toFixed(2))}</b></span></div>
    <div className="score-track" aria-hidden="true"><i style={{width:`${score/max*100}%`}}/>{!offline&&avg!=null&&<em style={{left:`${avg/max*100}%`}}/>}</div>
    <small>{offline?'Average connection unavailable':stats?`${stats.players} daily player${stats.players===1?'':'s'} on this server`:'Loading daily average'}</small>
  </section>;
}
