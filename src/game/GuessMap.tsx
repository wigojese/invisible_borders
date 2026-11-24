import {memo,useEffect,useRef,useState,type PointerEvent} from 'react';
import {countries} from './naming';

type Feature={id:string;path:string;point:[number,number];name:string};
type Geometry={features:Feature[];disputedLines:{id:number;path:string}[];roster:Record<string,{markerOffset?:[number,number]}>};
const byId=new Map(Object.entries(countries).map(([code,c])=>[c.feature,code]));
const initial={x:0,y:0,w:900,h:452};
const clamp=(n:number,limit:number)=>Math.max(0,Math.min(limit,n));

export const GuessMap=memo(function GuessMap({enabled,found,onGuess}:{enabled:boolean;found:string[];onGuess:(code:string)=>void}){
  const [data,setData]=useState<Geometry|null>(null);
  const [error,setError]=useState(false);
  const [view,setView]=useState(initial);
  const gesture=useRef<{id:number;x:number;y:number;origin:typeof initial;code?:string;moved:boolean}|null>(null);
  useEffect(()=>{
    const abort=new AbortController();
    fetch('/data/geo/natural_earth_50m_pilot.json',{signal:abort.signal}).then(r=>{
      if(!r.ok)throw Error();return r.json();
    }).then(setData).catch(()=>{if(!abort.signal.aborted)setError(true);});
    return ()=>abort.abort();
  },[]);
  function down(e:PointerEvent<SVGSVGElement>){
    if(!e.isPrimary||e.button!==0)return;
    const target=e.target as Element;
    gesture.current={id:e.pointerId,x:e.clientX,y:e.clientY,origin:view,moved:false,code:target.closest('[data-code]')?.getAttribute('data-code')??undefined};
    target.setPointerCapture(e.pointerId);
  }
  function move(e:PointerEvent<SVGSVGElement>){
    const g=gesture.current;
    if(!g||g.id!==e.pointerId)return;
    const dx=e.clientX-g.x,dy=e.clientY-g.y;
    if(!g.moved && Math.hypot(dx,dy)<6)return;
    g.moved=true;
    const box=e.currentTarget.getBoundingClientRect();
    setView({...g.origin,x:clamp(g.origin.x-dx*g.origin.w/box.width,900-g.origin.w),y:clamp(g.origin.y-dy*g.origin.h/box.height,452-g.origin.h)});
  }
  function up(e:PointerEvent<SVGSVGElement>){
    const g=gesture.current;
    if(!g||g.id!==e.pointerId)return;
    gesture.current=null;
    if(enabled && g.code && !g.moved && Math.hypot(e.clientX-g.x,e.clientY-g.y)<6)onGuess(g.code);
  }
  function zoom(factor:number){setView(v=>{
    const w=Math.max(900/16,Math.min(900,v.w/factor)),h=w*452/900;
    return {w,h,x:clamp(v.x+(v.w-w)/2,900-w),y:clamp(v.y+(v.h-h)/2,452-h)};
  });}
  if(!data)return <p>{error?'Map unavailable. Type a country name to play.':'Loading world map…'}</p>;
  return <div className="guess-map">
    <svg className="geo-canvas" aria-label="World guessing map" viewBox={`${view.x} ${view.y} ${view.w} ${view.h}`} onPointerDown={down} onPointerMove={move} onPointerUp={up} onPointerCancel={()=>gesture.current=null}>
      {data.features.map(f=>{
        const code=byId.get(f.id);
        return <path key={f.id} d={f.path} fillRule="evenodd" data-code={code} role={code?'button':undefined}
          tabIndex={enabled&&code?0:undefined} aria-disabled={code?!enabled:undefined} aria-label={code?countries[code].name:undefined}
          onKeyDown={e=>{if(enabled&&code&&(e.key==='Enter'||e.key===' ')){e.preventDefault();onGuess(code);}}}
          onClick={e=>{if(!e.detail&&enabled&&code)onGuess(code);}}><title>{code?countries[code].name:f.name}</title></path>;
      })}
      <g className="world-disputes">{data.disputedLines.map(l=><path key={l.id} d={l.path}/>)}</g>
      {data.features.map(f=>{
        const code=byId.get(f.id);
        if(!code)return null;
        const small=countries[code].small,done=found.includes(code);
        if(!small&&!done)return null;
        const [dx,dy]=data.roster[code]?.markerOffset??[0,0];
        return <g key={code} data-code={code} transform={`translate(${f.point[0]} ${f.point[1]})`}>
          {small&&<><line x2={dx} y2={dy}/><circle cx={dx} cy={dy} r={Math.max(1.5,4*view.w/900)}/><title>{countries[code].name}</title></>}
          {done&&<text x={dx} y={dy}>✓</text>}</g>;
      })}
    </svg>
    <div className="map-tools"><span>Tap to guess · drag to pan</span><button aria-label="Zoom in" onClick={()=>zoom(1.8)}>+</button><button aria-label="Zoom out" onClick={()=>zoom(1/1.8)}>−</button><button aria-label="Reset map" onClick={()=>setView(initial)}>⟲</button></div>
  </div>;
});
