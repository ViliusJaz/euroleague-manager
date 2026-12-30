load('tw.js');const id=arguments[0];W.newWorld(DATA,id);const S=W.S,err={},seen=new Set();let n=0,talk=0,ans=0;const how=['go','talk','sale','no'],res=[];
for(let i=0;i<420;i++){if(S.stop==='draft')W.draftAuto(false);S.stop=null;S.ask=null;S.fired=false;S.board=60;try{
 for(const m of S.inb){if(seen.has(m.id))continue;seen.add(m.id);if(/asks to see/.test(m.ti))talk++;if(m.act&&m.act.k==='rel'){const k=how[n++%4];const r0=W.euRoom(W.me());const r=W.DEC.rel.f(m,W.DEC.rel.o(m).some(o=>o[0]===k)?k:'go');m.act=null;res.push(S.season+' '+S.day+' '+m.txt+' => '+k+': '+r+' room '+r0+'->'+W.euRoom(W.me()))}}
 W.agmFix(1);W.playDay()}catch(e){const k=e+' '+(e.stack||'').split('\n').slice(0,3).join('<');err[k]=(err[k]||0)+1}
 if(S.day===120)print(id,'moods',W.roster(id).map(p=>Math.round(p.mo)).sort((a,b)=>a-b).join(','))}
print(id,'demands',n,'talks',talk,'own wish others',S.mv.filter(m=>m[11]==='Own wish').length,JSON.stringify(err));print(res.join('\n'));
