load('tw.js');const me_=arguments[0],mode=arguments[1]||'bal',N=+(arguments[2]||400);W.newWorld(DATA,me_);W.S.wl=mode;let errs={},ne=0;const fires={},fpA={},en=[],enl=[],inj=[];let games={},dec={},cl=0,viol=0,nc={},prevC={},stay=0;const fired=[];
const R=a=>a[Math.floor(Math.random()*a.length)];let injd=0,last=-1;
for(let i=0;i<N;i++){const S=W.S;S.stop=null;S.ask=null;S.fired=false;
 for(const m of S.inb)if(m.act&&m.act.t==='dec'){dec[m.act.k]=(dec[m.act.k]||0)+1;const o=W.DEC[m.act.k].o(m);const a=m.act;if(Math.random()<.8){const r=W.DEC[a.k].f(m,R(o)[0]);if(typeof r!=='string')throw 'nores '+a.k;if(m.act===a)m.act=null}else m.act=null}
 if(S.day>0&&S.day<200){const L=W.roster(S.my).filter(p=>!p.inj).sort((a,b)=>b.ov-a.ov).slice(0,9);en.push(L.reduce((s,p)=>s+p.en,0)/9);enl.push(Math.min(...L.map(p=>p.en)));injd+=W.roster(S.my).filter(p=>p.inj).length}
 if(S.day===-83&&S.season>2026){nc.pool=Object.values(S.p).filter(p=>p.tm&&W.isEU(S.t[p.tm])&&!p.dr&&W.age(p)>=17&&(Date.UTC(S.season,8,28)-Date.parse(p.b))/31557600000>=17.9&&(Date.UTC(S.season,8,28)-Date.parse(p.b))/31557600000<22).map(p=>p.id)}
 if(S.day===-40&&nc.pool){const g=nc.pool.filter(i=>S.p[i]&&S.p[i].x.sc).length,by=[0,0];const a19=nc.pool.filter(i=>S.p[i]&&(Date.UTC(S.season,8,28)-Date.parse(S.p[i].b))/31557600000<20);print('summer',S.season,'NCAA pull',g,'of',nc.pool.length,'aged under 20:',a19.filter(i=>S.p[i].x.sc).length,'of',a19.length,'college total',Object.values(S.p).filter(W.isCol).length);nc.pool=null}
 try{W.playDay()}catch(e){ne++;const k=String(e)+(e.stack||'').split('\n').slice(0,3).join('<');errs[k]=(errs[k]||0)+1;if(ne>6)break}
 const D=S.day;for(const t of Object.values(S.t)){const c=W.coachOf(t);if(c&&prevC[t.id]&&prevC[t.id]!==c.id&&D>5&&D<210){const l=t.lg==='N'?'N':t.lg==='E'?'E':t.d||t.lg;fires[S.season+l]=(fires[S.season+l]||0)+1;fired.push({t:t.id,d:D,y:S.season,fp:t.fp})}if(c)prevC[t.id]=c.id}
 if(D>30&&D<200&&D%7===3)for(const t of Object.values(S.t)){const k=['LTU','GRE','SRB'].includes(t.ctry)&&t.pr>60?'hotbed':t.lg==='N'?'NBA':['JPN','AUS'].includes(t.ctry)?'JPN/AUS':t.lg==='G'?null:'other';if(k)(fpA[k]=fpA[k]||[]).push(t.fp||0)}
}
const q=(a,z)=>{a=a.slice().sort((x,y)=>x-y);return a.length?+a[Math.floor(z*(a.length-1))].toFixed(0):null};
print(me_,mode,'errors',JSON.stringify(errs).slice(0,700));
print('freshness avg',q(en,.5),'10th',q(en,.1),'worst',q(en,0),'lowest man median',q(enl,.5),'injured per day',(injd/en.length).toFixed(2));
const fam=W.me().fam;print('fam mean top',Object.values(fam).sort((a,b)=>b-a).slice(0,12).reduce((a,b)=>a+b,0)/12|0);
for(const k in fpA)print('fan pressure',k,'median',q(fpA[k],.5),'90th',q(fpA[k],.9),'share>60',(fpA[k].filter(x=>x>60).length/fpA[k].length).toFixed(3));
print('firings',JSON.stringify(fires),'total',fired.length);print('decisions',JSON.stringify(dec),'record',W.me().w,W.me().l,'board',W.S.board|0,'fp',W.me().fp|0,'tens',W.me().tens|0);
const T9=Object.values(W.S.t).filter(t=>t.lg!=='G');print('egos per team',[0,1,2,3,4].map(n=>T9.filter(t=>{const e=W.locker(t).egos.length;return n===4?e>=4:e===n}).length).join('/'),'tens 50/90',q(T9.map(t=>t.tens),.5),q(T9.map(t=>t.tens),.9));
// bounce: margin vs own season average in the first 5 games after, and games 12-20 after
const mg=(t,g)=>g.h===t?g.s[0]-g.s[1]:g.s[1]-g.s[0];let A=[],B=[],C=[];for(const f of fired){if(f.y!==W.S.season&&N<300)continue;const G=W.S.sched.filter(g=>g.s&&g.lg!=='F'&&(g.h===f.t||g.a===f.t));if(f.y!==W.S.season)continue;const be=G.filter(g=>g.d<f.d&&g.d>=f.d-40),af=G.filter(g=>g.d>=f.d&&g.d<f.d+21),la=G.filter(g=>g.d>=f.d+45);const av=L=>L.reduce((s,g)=>s+mg(f.t,g),0)/L.length;if(be.length>3&&af.length>2)A.push(av(be)),B.push(av(af));if(la.length>4)C.push(av(la))}
const m=a=>(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1);print('margin before',m(A),'first 3 weeks after',m(B),'later',m(C),'n',A.length);
