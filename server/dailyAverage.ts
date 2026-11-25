import { DatabaseSync } from 'node:sqlite';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import type { Plugin, Connect } from 'vite';
import bank from '../src/game/worldNaming.json' with {type:'json'};

export function dailyAverage(): Plugin {
  let database:DatabaseSync | undefined;
  function db() {
    if (!database) {
      const path=process.env.IB_AVERAGE_DB || resolve('.local/daily-average.sqlite');
      if (path!==':memory:') mkdirSync(dirname(path),{recursive:true});
      database=new DatabaseSync(path);
      database.exec('CREATE TABLE IF NOT EXISTS stats_players(day TEXT, player TEXT, score INTEGER NOT NULL, PRIMARY KEY(day,player))');
    }
    return database;
  }
  const handle:Connect.NextHandleFunction=async(req,res,next)=>{
    const path=req.url?.split('?')[0];
    if (!path?.startsWith('/api/statistics-average/')) return next();
    const day=path.slice('/api/statistics-average/'.length);
    const edition=bank.editions.find(e=>e.day===day);
    res.setHeader('Cache-Control','no-store');
    res.setHeader('Content-Type','application/json');
    const fail=(status:number)=>{res.statusCode=status;res.end('{}');};
    if(!edition)return fail(404);
    try {
      if(req.method==='POST'){
        if(req.headers['content-type']!=='application/json')return fail(415);
        let body='';
        for await(const chunk of req){body+=chunk;if(body.length>8192)return fail(413);}
        let payload;
        try {payload=JSON.parse(body);} catch {return fail(400);}
        if(!payload || typeof payload.player!=='string' || !/^[0-9a-f-]{36}$/i.test(payload.player) ||
          !Array.isArray(payload.rounds) || payload.rounds.length!==5)return fail(400);
        let score=0;
        for(const [i,answers] of payload.rounds.entries()){
          if(!Array.isArray(answers) || new Set(answers).size!==answers.length ||
             !answers.every(code=>edition.rounds[i].answers.includes(code)))return fail(400);
          score+=answers.length;
        }
        db().prepare('INSERT INTO stats_players VALUES(?,?,?) ON CONFLICT(day,player) DO UPDATE SET score=excluded.score WHERE excluded.score > score').run(day,payload.player,score);
      } else if(req.method!=='GET')return fail(405);
      const aggregate=db().prepare('SELECT count(*) AS players, avg(score) AS average FROM stats_players WHERE day=?').get(day);
      res.end(JSON.stringify(aggregate));
    } catch {fail(503);}
  };
  return {name:'daily-average',configureServer(server){server.middlewares.use(handle);},configurePreviewServer(server){server.middlewares.use(handle);}};
}
