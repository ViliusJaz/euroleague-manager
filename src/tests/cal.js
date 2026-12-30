load('tw.js');W.newWorld(DATA,'E-RED');const lg=arguments[0],rows=[];const T_=Object.values(W.S.t).filter(t=>t.lg===lg);const opp=T_[3];
for(const t of T_)for(const p of W.roster(t.id)){W.knowOf(p,t);p.sk=82}
for(let i=0;i<130;i++){const t=T_[(i*7)%T_.length];if(t===opp)continue;const r=W.roster(t.id).filter(p=>!p.inj).sort((a,b)=>b.ov-a.ov).slice(0,11);let f,k=0;do{f=r.slice().sort(()=>Math.random()-.5).slice(0,5)}while(k++<60&&(f.filter(p=>W.PI[p.pos]>=3).length<1||f.filter(p=>W.PI[p.pos]>=3).length>3));
 const mins={};f.forEach(p=>mins[p.id]=40);let d=0;const N=110;for(let g=0;g<N;g++){const H=W.side(t,null),A=W.side(opp,null);H.chem=A.chem;H.rot={start:f.map(p=>p.id),mins:{...mins}};H.ps=H.ps.filter(p=>f.includes(p));H.fam=A.fam;H.tac=t.tac;const G=new W.Game(H,A,{neutral:1,noinj:1,nba:lg==='N'});G.run();d+=G.s[0].score-G.s[1].score}
 const G=W.gel(f,t.tac);let fit=0;f.slice().sort((a,b)=>W.PI[a.pos]-W.PI[b.pos]||a.ht-b.ht).forEach((p,i)=>fit+=[0,-3,-9,-20,-35][Math.abs(W.PI[p.pos]-i)]);rows.push([d/N,G.L,G.o+G.d,fit])}
print(JSON.stringify(rows))
