/* ===== Gel: how play styles fit together. Points per 100 possessions, relative to the level of the lineup ===== */
const traits=p=>{if(p.gt)return p.gt;const a=p.a,big=PI[p.pos]>=3,A=k=>a[AI[k]];return p.gt={b:clamp((p.u-11.5)/8,0,1.3),pl:A('pas')*.5+A('iq')*.25+A('hnd')*.25,sh:A('thr'),t3:p.t3,ro:big&&p.t3<.45?A('fin')*.3+A('vrt')*.35+A('scr')*.2+A('spd')*.15:0,po:big?A('pst'):0,rp:A('int')*.45+A('blk')*.3+A('vrt')*.25,pd:A('per')*.75+A('spd')*.25,mo:A('spd')*.5+A('per')*.35+A('iq')*.15,at:(A('spd')+A('vrt'))/2,sc:A('fin')*.35+A('mid')*.2+A('thr')*.3+A('hnd')*.15,i:PI[p.pos],big}};
const swShare=t=>{let n=0;for(const k in t.pr)if(t.pr[k]==='switch')n++;return n};
/* the level of a group. One superstar does not make his four team-mates worse, so he only counts a little above the middle man */
const lvl5=f=>{const v=f.map(p=>p.ov).sort((a,b)=>a-b),m=v[v.length>>1];let s=0;for(const x of v)s+=x>m+3?m+3:x;return s/v.length};
function gel(f,tac,why){ // f = players
  const n=f.length,t=[],L=lvl5(f);let AV=0;for(const p of f){t.push(traits(p));AV+=p.ov/n}const N=why?[]:null;
  let D=0,P=-99,pi=0,sp=0,R=-99,ri_=0,Sh=-99,si=0,nb=0,s1=-99,s2=-99,rp=-99,rk=0,pd=-99,pk=0,at=0,mm=99,mk=0,cl=0,wk=[],ci=0;
  for(let j=0;j<n;j++){const x=t[j],pl=tac&&tac.plans[f[j].id];let b=x.b;if(pl){if(pl.vol==='green')b+=.25;if(pl.vol==='low')b-=.3;if(['glue','spot','roll','td','lob','mgr','cutr','enf'].includes(pl.role))b-=.2;if(pl.role==='spark')b+=.2}
    x.d=Math.max(0,b);D+=x.d;if(x.pl>P){P=x.pl;pi=j}sp+=clamp((x.sh-(L-9))/17,0,1)*(x.t3>.15?1:.35);if(x.ro>R){R=x.ro;ri_=j}if(x.t3>.38&&x.sh>Sh){Sh=x.sh;si=j}if(x.big&&x.t3<.16)nb++;
    if(x.sc>s1){s2=s1;s1=x.sc}else if(x.sc>s2)s2=x.sc;if(x.rp>rp){rp=x.rp;rk=j}if(!x.big&&x.pd>pd){pd=x.pd;pk=j}at+=x.at;if(x.mo<mm){mm=x.mo;mk=j}if(x.i>t[ci].i||(x.i===t[ci].i&&f[j].ht>f[ci].ht))ci=j;
    const w=(L-9)-(x.big?x.rp*.5+x.mo*.5:x.pd);if(w>0)wk.push([w,j])}
  P-=L;R=R>0?R-L:-9;Sh=Sh>0?Sh-L:-9;at=at/n-L;const pass=clamp((P-3)/10,0,1.25);let o=0,d=0;const add=(v,off,g,b)=>{if(off)o+=v;else d+=v;if(N&&(v>.55||v<-.55))N.push([v,off,v>0?g:b])};const nm=j=>f[j].l;
  // too many mouths, or nobody to feed
  const ex=D-2.35;if(ex>0)add(-ex*(5-clamp(P-4,0,14)*.13),1,'',`Too many players who need the ball (${f.map((p,j)=>[t[j].d,p.l]).sort((a,b)=>b[0]-a[0]).slice(0,3).map(z=>z[1]).join(', ')})`);
  if(D<1.35)add(-(1.35-D)*5,1,'','Nobody here can carry an offense');
  add(clamp((P-7)*.24,-3.8,2.6),1,`${nm(pi)} organises everyone else`,'No real playmaker on the floor');
  add(clamp((sp-2.7)*1.9,-4.5,3),1,'Shooting everywhere, the paint is open','Not enough shooting, the paint is crowded');
  if(R>-9)add(clamp(R*.14,-.6,2.6)*pass,1,`${nm(pi)} and ${nm(ri_)} is a natural pick and roll pair`,'');
  if(Sh>4)add(clamp((Sh-5)*.13,0,2)*pass,1,`${nm(pi)} finds ${nm(si)} coming off screens`,'');
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const a=t[i],b=t[j];if(a.i<3&&b.i<3&&a.d>.62&&b.d>.62){const q=Math.max(a.pl,b.pl)-L;if(q<8)add(-(8-q)*.16-.5,1,'',`${nm(i)} and ${nm(j)} both want to score and neither creates for the other`)}}
  if(nb>=2)add(-2.4,1,'','Two big men who cannot space the floor');
  add(clamp(((s1+s2)/2-L-7)*.2,-3.6,2),1,'Proven scoring','Good defenders, but nobody who can score');
  add(clamp((rp-L-6)*.17,-3.2,2.6),0,`${nm(rk)} protects the rim`,'No rim protection');
  add(clamp((pd-L-6)*.15,-2.2,2),0,`${nm(pk)} can take the best guard`,'Nobody to put on the best guard');
  wk.sort((a,b)=>b[0]-a[0]);let w=0;wk.forEach((x,i)=>w+=x[0]*(i?.11:.05));if(w)add(-Math.min(5,w),0,'',`Opponents will hunt ${wk.slice(0,2).map(x=>nm(x[1])).join(' and ')} on defense`);
  add(clamp((at+2)*.17,-3,3),0,'Athletic at every spot','Slow and earthbound as a group');
  add(clamp((t[ci].at-L+4)*.12,-3,3.2),0,`${nm(ci)} runs, jumps and covers ground at center`,`${nm(ci)} is slow for a modern center`);
  if(tac){const s=swShare(tac);if(s>=3)add(clamp((mm-(L-9))*.16,-5,3),0,'Everyone can switch',`${nm(mk)} cannot survive in a switching defense`)}
  return{o,d,L:AV,N:N&&N.sort((a,b)=>Math.abs(b[0])-Math.abs(a[0]))}}
/* what an ordinary starting five has, at European and at NBA level */
const gmean=L=>{const k=clamp((L-72)/8,0,1);return[5.6-3.6*k,2.8-2.1*k]};
/* fit against that. It levels off: a bad fit costs a lot, but it never cancels out a superstar */
function fitPt(g){const[mo,md]=gmean(g.L),o=g.o-mo,d=g.d-md,T=o+d,k=Math.abs(T)<.01?1:5*Math.tanh(T/5)/T;return[o*k,d*k]}
const gelScore=g=>{const[mo,md]=gmean(g.L);return Math.round(clamp(60+(g.o-mo+g.d-md)*4,3,99))};
const lineVal=(f,tac,k=1.6)=>{const g=gel(f,tac);const z=fitPt(g);return g.L*k+(z[0]+z[1])*.75};
/* chemistry of two players, -3..3, with the reason */
function pair(a,b){const x=traits(a),y=traits(b),L=(a.ov+b.ov)/2;let v=0,why='No strong effect on each other';
  const g=x.pl>=y.pl?[a,x,b,y]:[b,y,a,x],[pa,pt,oa,ot]=g,ps=pt.pl-L;
  if(ps>4&&ot.ro>L+1){v+=clamp((ps-3)*.12+(ot.ro-L)*.08,0,2.6);why=`${pa.l} feeds the rolls of ${oa.l}`}
  else if(ps>4&&ot.t3>.38&&ot.sh>L+3){v+=clamp((ps-3)*.12+(ot.sh-L)*.05,0,2.4);why=`${pa.l} sets up the shooting of ${oa.l}`}
  if(x.b>.62&&y.b>.62&&!x.big&&!y.big&&ps<8){v-=.8+(8-ps)*.14;why='Two scorers who want the same ball'}
  else if(x.b>.7&&y.b>.7&&ps<8){v-=.7;why='Both need touches'}
  if(x.big&&y.big&&x.t3<.16&&y.t3<.16){v-=1.8;why='Two bigs in the same space'}
  if(x.i!==y.i&&x.pd+y.pd>2*L+14&&v<.8){v+=.8;why='A strong defensive pairing'}
  return[clamp(v,-3,3),why]}
/* 130 random lineups, 110 games each: one point of average overall is worth 3 to 3.7 points a game, one point of fit 0.75 to 1.4.
   So talent counts almost three times as much as fit, and no coach sits his best player for a small gain in fit */
const FIVE_K=2.1;
function smartFive(ps,tac,val){ // start from talent, then swap until the pieces fit
  let five=bestFive(ps,val);if(five.length<5)return five;const v=val||(p=>p.ov),pool=[...ps].sort((a,b)=>v(b)-v(a)).slice(0,11),ref=pool.slice(0,8).reduce((x,p)=>x+v(p),0)/Math.min(8,pool.length);
  const sc=f=>{const o=[...f].sort((a,b)=>PI[a.pos]-PI[b.pos]||a.ht-b.ht);let q=lineVal(f,tac,FIVE_K);for(let i=0;i<5;i++)q+=(v(f[i])-f[i].ov)*FIVE_K/5+slotFit(o[i],i)*.45+Math.max(0,v(f[i])-ref)*.2;return q};
  let b=sc(five);for(let r=0;r<2;r++){let ch=false;for(let i=0;i<5;i++)for(const p of pool){if(five.includes(p))continue;const f=five.slice();f[i]=p;const s=sc(f);if(s>b+.15){b=s;five=f;ch=true}}if(!ch)break}
  return five}
/* what a player would do for a squad: best five and bench with and without him */
function squadVal(ps,tac){const av=ps.filter(p=>!(p.inj>60));if(av.length<5)return 40;const f=smartFive(av,tac),r=av.filter(p=>!f.includes(p)).sort((a,b)=>b.ov-a.ov);let v=lineVal(f,tac,1);const b=r.length>=5?smartFive(r,tac):[];if(b.length===5){v+=lineVal(b,tac,1)*.32;const m=[f[0],f[1],f[2],b[3],b[4]].filter(Boolean);if(m.length===5)v+=lineVal(m,tac,1)*.2}else v+=r.reduce((s,p)=>s+p.ov,0)/Math.max(1,r.length)*.4;return v}
const impact=(ps,p,tac)=>{const w=ps.filter(x=>x!==p);return squadVal([...w,p],tac)-squadVal(w,tac)};
