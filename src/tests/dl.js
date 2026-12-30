load('tw.js');W.newWorld(DATA,'E-ZAL');const S=W.S,me=W.me();const err={};
const day=()=>{S.stop=null;S.ask=null;S.fired=false;S.board=60;try{W.agmFix(1);W.playDay()}catch(e){const k=e+' '+(e.stack||'').split('\n').slice(0,3).join('<');err[k]=(err[k]||0)+1}};
const R=W.roster('E-ZAL').sort((a,b)=>b.ov-a.ov);
print('cap',W.wageCap(me),'pay',W.payNet(me),'n',R.length,'day',S.day);
for(const p of R.slice(0,14))print(W.pn(p),p.ov,p.ct,'sal',p.sal,'un',p.un,'ask',W.askEU(p,me),'part',W.partAsk(p).toFixed(2));
// 1 release, 2 free, 3 sale
const a=R[4],b=R[9],c=R[6],c2=R[7];const r0=W.euRoom(me);W.release(a,me);print('released',W.pn(a),a.sal,'room',r0,'->',W.euRoom(me));W.release(b,me,'Own wish');print('free',W.pn(b),'room',W.euRoom(me));
W.sellAt(c,1);W.sellAt(c2,0);print('sale',W.pn(c),c.ap,'val',W.value(c),'buyers',W.buyers(c).length,W.pn(c2),c2.ap);
const co=W.coachOf(me);print('coach',co.n,co.sal,co.un,'tc',W.tcOf(co),W.sackFee(me,co));co.tc=0;const seen=new Set();
for(let i=0;i<500;i++){if(i===40)print(W.sackCoach(),JSON.stringify(me.sev));if(i===45){const k=Object.values(S.c).filter(x=>!x.tm).sort((x,y)=>y.ov-x.ov)[3];W.hire(me,k,{y:2,tc:1})}
 day();for(const m of S.inb)if(!seen.has(m.id)){seen.add(m.id);if(/signs elsewhere|new club|new job|off the books|in full|want |No offers|demands|sale/.test(m.ti))print(S.season,S.day,m.ti,'|',m.txt,JSON.stringify(m.act))}}
print('fin',JSON.stringify(S.fin),'sev',JSON.stringify(me.sev));print(JSON.stringify(err));
let own=0,rel=0;for(const m of S.mv)if(m[2]==='rel'){rel++;if(m[11]==='Own wish')own++}print('rel moves',rel,'own wish',own,'of',S.mv.length,'clubs with sev',Object.values(S.t).filter(t=>t.sev).length);
