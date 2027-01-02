// Runs the scanner's own logic headlessly on docs/index.html and writes signals_today.json
const fs=require('fs');global.fs=fs;global.self=global;
const html=fs.readFileSync('docs/index.html','utf8'),js=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const el=()=>new Proxy({style:{},value:'',set innerHTML(v){this._h=v},get innerHTML(){return this._h||''}},{get:(t,k)=>k in t?t[k]:undefined,set:(t,k,v)=>(t[k]=v,true)});
const E={so:{value:'sc'},fl:{value:'I'}};global.document={getElementById:id=>E[id]||(E[id]=el())};global.localStorage={};global.Chart=function(){};global.sh=el();global.scrollTo=()=>{};
(0,eval)(js+`;(async()=>{let w=0;while(!(self.bz===0&&R.length)){await new Promise(r=>setTimeout(r,200));if(++w>600){console.log('no data');process.exit(1)}}
fs.writeFileSync('signals_today.json',JSON.stringify(R.filter(r=>r.setup).map(r=>({t:r.t,c:r.c,n:r.n,sec:r.sec,setup:r.setup,tier:tg(r),conf:cf(r),rk:r.rk,x3:r.x3,px:r.px,stop:r.stop,tgt:r.tgt,rr:r.rr}))));console.log('signals written:',R.filter(r=>r.setup).length);process.exit(0)})()`);
