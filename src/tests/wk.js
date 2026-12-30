load('tw.js');W.newWorld(DATA,arguments[0]);const my=arguments[0],tr=[];const err={};let k=0;
for(let i=0;i<250;i++){const S=W.S;S.stop=null;S.ask=null;S.fired=false;
 if([-40,5,60].includes(S.day)){const c=Object.values(S.p).filter(p=>p.tm&&W.T(p.tm).lg==='U'&&p.ov>65).sort((a,b)=>a.id<b.id?-1:1);for(const t of[my,'E-PAN','E-RED','E-MAD'])for(let z=0;z<2;z++){const p=c[(k++*7)%c.length];if(p.tm===t)continue;W.joinEU(p,W.T(t),400,2);tr.push({p,t,d:S.day,v:W.knowOf(p,W.T(t)),w:W.weeksTo(p,W.T(t)),iq:p.a[18]})}}
 try{W.agmFix(1);W.playDay()}catch(e){err[e]=(err[e]||0)+1}for(const x of tr)if(!x.e&&x.p.tm===x.t&&!W.weeksTo(x.p,W.T(x.t)))x.e=W.S.day}
for(const x of tr)print(x.t,x.p.l,'iq',x.iq.toFixed(0),'day',x.d,'start',x.v.toFixed(0),'told',x.w,'real',x.e?((x.e-x.d)/7).toFixed(1):(x.p.tm===x.t?'not yet '+x.p.sk.toFixed(0):'left'));print(JSON.stringify(err))
