/* ===== Preparation: every club studies the next opponent, practices for it, rests legs and bends its rotation =====
   The numbers in PM come from 36,000 simulated games between clubs of similar strength (points per possession by action and coverage),
   so a coach who reads the opponent well picks what really works in this match engine. */
const PM={
 stag:{b:.849,o:.0143,d:-.0042,sw:-.045,dp:.014,hb:-.012},post:{b:.905,o:0,d:-.0015,sw:.04,dp:-.005,hb:0},iso:{b:.787,o:.0098,d:-.0081,sw:.038,dp:-.017,hb:.003},cut:{b:.808,o:.0295,d:.002,sw:-.012,dp:-.014,hb:.018},drv:{b:.874,o:.0238,d:-.0048,sw:-.01,dp:-.01,hb:.015},
 cov:{drop:[.91,-.02,.015,.0024],step:[.757,-.015,.0133,.0027],hedge:[.71,-.013,.0162,.0034],switch:[.645,-.0131,.0175,.0022],ice:[.785,-.024,.015,.0023],blitz:[.745,-.0143,.015,.0039],under:[.825,-.022,.018,.0024]}};
const topN=(ps,f,n)=>{const z=ps.map(f).sort((a,b)=>b-a).slice(0,n);return z.length?z.reduce((x,y)=>x+y,0)/z.length:55};
let FT={},PLC={},AVF=null;const prepReset=()=>{FT={};PLC={};AVF=null};
/* the ordinary opponent, so that a plan reacts to what is special about this one */
function avgOpp(){if(AVF)return AVF;const L=Object.values(S.t).filter(t=>!isG(t)&&(RO[t.id]||[]).length>8&&h01(t.id)<.09).map(t=>[t,teamFeat(t)]),n=Math.max(1,L.length),d={};for(const k of['stag','post','iso','cut','drv'])d[k]=L.reduce((s,[,f])=>s+f.d[k]-f.ov,0)/n;const cf={};for(const c of CK)cf[c]=L.reduce((s,[,f])=>s+covAb(f,c),0)/n;const u={};for(const c of CK)u[c]=0;let sw=0,dp=0,hb=0;for(const[t]of L){for(const k in CSW)u[t.tac.pr[k]]+=CSW[k]/n;const s=covShare(t.tac);sw+=s.sw/n;dp+=s.dp/n;hb+=s.hb/n}return AVF={d,cf,u,sw,dp,hb,mp:L.reduce((s,[,f])=>s+f.gs-f.ov,0)/n,mi:L.reduce((s,[,f])=>s+f.bm-f.ov,0)/n}}
/* what a squad can do, measured once a day */
function teamFeat(t){if(FT[t.id])return FT[t.id];const ps=roster(t.id).filter(p=>!p.inj&&!p.away&&!p.sus).sort((a,b)=>b.ov-a.ov).slice(0,9),g=(p,k)=>p.a[AI[k]],bg=ps.filter(p=>PI[p.pos]>=3),gd=ps.filter(p=>PI[p.pos]<3),B_=bg.length?bg:ps,G_=gd.length?gd:ps,ov=ps.reduce((s,p)=>s+p.ov,0)/Math.max(1,ps.length);
  return FT[t.id]={ov,ps,B:B_,G:G_,o:{pnr:topN(G_,p=>g(p,'mid')*.25+g(p,'thr')*.25+g(p,'pas')*.25+g(p,'iq')*.25,2)*.6+topN(B_,p=>g(p,'fin')*.5+g(p,'scr')*.5,2)*.4,stag:topN(ps,p=>g(p,'thr')*.8+g(p,'sta')*.2,3),post:topN(ps,p=>g(p,'pst')*.75+g(p,'str')*.25,2),iso:topN(ps,p=>g(p,'hnd')*.45+g(p,'spd')*.25+g(p,'mid')*.3,2),cut:topN(ps,p=>g(p,'pas')*.4+g(p,'iq')*.3+g(p,'fin')*.3,4),drv:topN(ps,p=>g(p,'fin')*.4+g(p,'hnd')*.35+g(p,'pas')*.25,3)},
   d:{stag:topN(G_,p=>g(p,'per'),4),post:topN(B_,p=>g(p,'int')*.6+g(p,'str')*.4,3),iso:topN(G_,p=>g(p,'per')*.6+g(p,'spd')*.2+g(p,'str')*.2,4),cut:topN(ps,p=>g(p,'iq'),7),drv:topN(G_,p=>g(p,'per')*.6+g(p,'spd')*.4,4)*.6+topN(B_,p=>g(p,'int'),2)*.4},
   pull:topN(G_,p=>g(p,'mid')*.5+g(p,'thr')*.5,2),sr:topN(B_,p=>shortRoll(p),2),bp:topN(B_,p=>g(p,'pst')*.6+g(p,'str')*.4,2),gs:topN(G_,p=>g(p,'str'),4),bm:topN(B_,p=>g(p,'spd'),2),qk:topN(G_,p=>g(p,'spd'),2),cf:{}}}
const covAb=(f,c)=>f.cf[c]??(f.cf[c]=topN(f.B,p=>covFit(p,c),3)*.6+topN(f.G,p=>covFit(p,c),4)*.4-f.ov);
/* expected points per possession of a pick and roll by team a against coverage c played by team b */
const pnrVs=(a,b,tb,c)=>{const m=PM.cov[c];return m[0]+m[1]*covAb(b,c)+m[2]*(a.pull-a.ov)+m[3]*(a.sr-a.ov)-(famT(tb)[c]-55)*.0013};
function actVals(t,o,tac){const a=teamFeat(t),b=teamFeat(o),s=covShare(tac),V={},F_=famT(t);let pn_=0;for(const k in CSW)pn_+=CSW[k]*pnrVs(a,b,o,tac.pr[k]);V.pnr=pn_+(a.o.pnr-a.ov)*.004+(F_.pnr-55)*.0009;
  for(const k of AKS){if(k==='pnr')continue;const m=PM[k];if(!m){V[k]=.9;continue}V[k]=m.b+m.o*(a.o[k]-a.ov)+m.d*(b.d[k]-b.ov)+(F_[k]-55)*.0013+s.sw*(m.sw+(k==='post'?clamp((a.bp-b.gs-14)*.0029,-.03,.05):k==='iso'?clamp((a.qk-b.bm-32)*.0015,-.03,.04):0))+s.dp*m.dp+s.hb*m.hb}return V}
/* the same table against the ordinary opponent */
function baseVals(t){const a=teamFeat(t);if(a.v0)return a.v0;const m0=avgOpp(),V={};let pn_=0;for(const c of CK){const m=PM.cov[c];pn_+=m0.u[c]*(m[0]+m[1]*m0.cf[c]+m[2]*(a.pull-a.ov)+m[3]*(a.sr-a.ov))}V.pnr=pn_+(a.o.pnr-a.ov)*.004+(famT(t).pnr-55)*.0009;for(const k in PM){if(k==='cov')continue;const m=PM[k];V[k]=m.b+m.o*(a.o[k]-a.ov)+m.d*m0.d[k]+(famT(t)[k]-55)*.0013+m0.sw*(m.sw+(k==='post'?clamp((a.bp-a.ov-m0.mp-14)*.0029,-.03,.05):k==='iso'?clamp((a.qk-a.ov-m0.mi-32)*.0015,-.03,.04):0))+m0.dp*m.dp+m0.hb*m.hb}return a.v0=V}
const planQ=t=>clamp(((coachOf(t)?.ov||60)-46)/40,.12,.98);
const COVW={switch:'switching everything',drop:'the big sitting back',hedge:'the hedge',blitz:'two on the ball',step:'the big stepping up',ice:'forcing the side',under:'going under screens'};
const ACW={pnr:'the pick and roll',stag:'staggers for the shooters',post:'post-ups',iso:'one-on-one play',cut:'cuts and handoffs',drv:'drive and kick'};
/* the plan itself. force: {cov, act, tempo} lets the test bench try variations */
function mkPlan(t,o,g,force){let ni=0;
  const x=t.tac,y=o.tac,q=planQ(t),a=teamFeat(t),b=teamFeat(o),z={...x,pr:{...x.pr},mix:{...x.mix}},say_=[],sd=(g?g.id:0)+t.id+S.season,nz=()=>(h01(sd+(++ni))+h01(sd+'x'+ni)-1)*(1-q)*.12,sh=covShare(y),mine=t.id===S.my,k0=z.mix;
  // offense: more of what this opponent gives up
  const V=actVals(t,o,y),V0=baseVals(t),X={};let W_=0,m=0,m1=0;for(const k of AKS){X[k]=V[k]-(V0[k]??V[k])+nz();W_+=k0[k];m+=k0[k]*V[k];m1+=k0[k]*X[k]}m/=Math.max(1,W_);m1/=Math.max(1,W_);let up=null,ub=0;for(const k of AKS){const d=(V[k]-m)*.45+(X[k]-m1)*1.5,f=clamp(Math.exp(d*7*(.45+q*.75)),.4,2.1);let n=(k0[k]+(f>1.1?3:0))*f;if(force&&force.act===k)n=n*1.5+8;if(n-k0[k]>ub){ub=n-k0[k];up=k}z.mix[k]=Math.round(n*10)/10}
  const main=mainCov(y);if(up&&ub>2.5)say_.push(sh.sw>.45?`Against ${COVW.switch}: go to ${ACW[up]} more often.${up==='post'||up==='iso'?' Find the mismatch after the switch.':''}`:`They play ${COVW[main]||'their coverage'}: go to ${ACW[up]} more often.`);
  if(sh.sw>.45&&(z.mix.post<x.mix.post||z.mix.stag<x.mix.stag)&&z.mix.stag<x.mix.stag*.9)say_.push('Fewer staggers, a switch kills them.');
  // defense: change a coverage only when it is clearly better and trained
  if(force&&force.cov){for(const k of['sh','dr','ro'])z.pr[k]=force.cov;say_.push(`${COV[force.cov].n} on the pick and roll.`)}
  else{const e={};let ym=0;for(const k of AKS)ym+=y.mix[k];for(const c of CK){const w=actVals(o,t,{pr:{sh:c,dr:c,pop:c,ro:c}});let v=nz()*.35;for(const k of AKS)v+=w[k]*y.mix[k]/Math.max(1,ym);e[c]=v}let ch='';const c0=mainCov(x);let c=c0,bv=e[c0];for(const c1 of CK)if(e[c1]<bv&&famT(t)[c1]>46){bv=e[c1];c=c1}const gain=e[c0]-bv,n=gain>.032?3:gain>.022?2:gain>.013?1:0;['dr','sh','ro'].slice(0,n).forEach(k=>{z.pr[k]=c;ch=c});if(ch)say_.push(`Pick and roll defense: ${n===1?'some ':''}${COV[ch].n.toLowerCase()}${n===1?' mixed in':` instead of ${COV[c0].n.toLowerCase()}`}.`)}
  // glass, pace, help
  if(y.tempo>64){z.oreb=t.fam.tag>58?'tag':x.oreb==='two'||x.oreb==='corner'?'big':'back';z.trd=y.three>60?'match':'paint';say_.push('They run: get back first, fewer men on the glass.')}
  if(y.oreb==='two'||y.oreb==='corner'){z.tempo=clamp(z.tempo+6,20,92);say_.push('They send bodies to the glass: run on every rebound.')}const gap=b.ov-a.ov;if(gap>5&&!mine){z.tempo=clamp(z.tempo-7,20,90)}else if(gap<-5&&!mine)z.tempo=clamp(z.tempo+4,20,90);if(force&&force.tempo)z.tempo=clamp(z.tempo+force.tempo,15,95);
  const five=roster(o.id).filter(p=>!p.inj).sort((p,r)=>r.ov*r.u-p.ov*p.u),st=five[0],ob=b.B.find(p=>p.pos==='C')||b.B[0],bg=a.B[0],sh8=five.slice(0,8).reduce((s,p)=>s+(p.t3>.3?p.a[3]:55),0)/8;
  if(ob&&y.mix.post>22&&ob.a[6]<62){z.psd='dbl';say_.push(`Double ${ob.l} in the post, he does not pass out of it.`)}z.help=clamp(x.help+(68-sh8)*1.1,25,75);if(sh8>76)z.clo='hard';
  // single opponents
  const vs=z.vs={...(mine&&x.vs||{})},top=five.slice(0,9),put=(p,k,v)=>{(vs[p.id]=vs[p.id]||{})[k]=v};
  if(st&&st.u>15){if(PI[st.pos]>=3){if(st.a[1]>=st.ov+4)put(st,'post',st.a[6]<66?'dbl':'front')}else if(st.t3>.42&&st.a[3]>=st.ov+4)put(st,'clo','hard');else if(st.a[3]<st.ov-5)put(st,'clo','leave');else put(st,'drv',st.a[6]>=st.ov+4?'weak':'wall');const stop=roster(t.id).filter(p=>!p.inj&&PI[p.pos]<3&&Math.abs(PI[p.pos]-PI[st.pos])<2&&p.ov>=a.ov-5).sort((p,r)=>r.a[12]-p.a[12])[0];if(stop&&PI[st.pos]<3){put(st,'g',stop.id);say_.push(`${stop.l} takes ${st.l}.`)}}
  if(h01(sd+'wk')<.3+q*.7){const wk=defOrder(top,y)[0];if(wk&&wk[1]<b.ov-3){const h=howAttack(wk[0],y);put(wk[0],'atk',h[0]);say_.push(`Attack ${wk[0].l}, who ${h[1].split(':')[0]}.`)}const rim=top.filter(p=>PI[p.pos]>=3).sort((p,r)=>traits(r).rp-traits(p).rp)[0],sb=bg&&bg.t3>.25&&bg.a[3]>=68;if(rim&&(!wk||rim!==wk[0])&&traits(rim).rp>=b.ov+9&&sb){put(rim,'atk','space');say_.push(`Pull ${rim.l} away from the rim.`)}}
  z.say=say_;z.up=up;z.dc=mainCov(z);return z}
/* one plan per club and game; the days of practice before it make it sit */
function gamePlan(t,o,g){if(!o)return t.tac;if(t.id===S.my){delete FT[t.id];return mkPlan(t,o,g)}const k=(g?g.id:0)+t.id;if(PLC[k])return PLC[k];return PLC[k]=mkPlan(t,o,g)}
/* the team practiced for exactly this: better execution of the new wrinkles */
function planFam(t,g,z){const pl=t.pl;if(!g||!pl||pl.g!==g.id||!pl.n)return t.fam;const u=Math.min(7,pl.n*2.2*(.5+planQ(t)*.6)),f={...t.fam};if(z.up)f[z.up]=Math.min(97,f[z.up]+u);if(f[z.dc]!==undefined)f[z.dc]=Math.min(97,f[z.dc]+u);return f}
const planFilm=(t,g)=>t.pl&&g&&t.pl.g===g.id?Math.min(1.2,t.pl.n*.35):0;
/* who plays: tired stars rest when the evening allows it, matchups move minutes */
function planRot(t,o,g,ps,tac){const av=ps.filter(p=>!p.inj&&!p.sus);if(av.length<9)return null;const rot=autoRotation(ps,tac),b=teamFeat(o),a=teamFeat(t),gap=a.ov-b.ov,q=planQ(t),big=g.k==='PO'||g.lg==='E'&&t.lg==='E',nx=BY.get(g.d+1),two=(BY.get(g.d+2)||[]).some(z=>z.h===t.id||z.a===t.id)||(nx||[]).some(z=>z.h===t.id||z.a===t.id),s=covShare(o.tac);const eu=isEU(t)&&t.lg!=='D'&&g.lg===t.d;let ch=0,rs=[];
  const L=av.slice().sort((x,y)=>(rot.mins[y.id]||0)-(rot.mins[x.id]||0));
  L.slice(0,10).forEach((p,i)=>{let k=1;const en=p.en??100;if(i<6){if(en<58)k*=big?.86:.62;else if(en<70)k*=big?.95:gap>3?.72:.85;if(!big&&gap>9)k*=two?.72:.84;else if(!big&&eu&&gap>5)k*=.88;if(!big&&i<5&&rs.sat===undefined&&av.length>10&&(eu&&g.k!=='PO'&&gap>5&&en<92||two&&isN(t)&&en<60&&g.k!=='PO')&&(p.ov>=a.ov||i<2)&&h01(p.id+g.id+'dnp')<(eu?.05+q*.09:.3+q*.35)){k=0;rs.sat=p.id}if(k<.8&&p.ov>=a.ov||!k)rs.push(p)}else if(!big&&gap>9)k*=1.25;
    if(s.sw>.45){if(PI[p.pos]>=3&&p.a[1]>=p.ov+3)k*=1+.12*q;if(PI[p.pos]<3&&p.a[5]>=p.ov+4)k*=1+.08*q}if(b.bp>b.ov+3&&PI[p.pos]>=3)k*=p.a[16]>=p.ov+4?1+.1*q:1-.06*q;if(b.pull>b.ov+3&&PI[p.pos]<3)k*=p.a[12]>=p.ov+3?1+.1*q:1-.05*q;
    if(k!==1){rot.mins[p.id]=Math.round((rot.mins[p.id]||0)*k*10)/10;ch=1}});
  if(rs.length)L.slice(6,13).forEach((p,i)=>{if((rot.mins[p.id]||0)<12)rot.mins[p.id]=(rot.mins[p.id]||0)+[5,5,4,4,3,2,2][i]});
  if(rs.length&&!big){for(const p of rs.slice(0,2))if((p.id===rs.sat||(p.en??100)<56)&&rot.start.includes(p.id)){const n=L.find(x=>!rot.start.includes(x.id)&&Math.abs(PI[x.pos]-PI[p.pos])<2&&x.ov>p.ov-9);if(n)rot.start[rot.start.indexOf(p.id)]=n.id}}
  rot.rest=rs.map(p=>p.id);return ch||rs.length?rot:null}
/* every day, every club: rest, a light day or a real practice for the next opponent */
function prepDay(){prepReset();const D=S.day,nx=new Map();for(let d=D;d<=D+6;d++)for(const g of BY.get(d)||[]){if(g.s)continue;if(!nx.has(g.h))nx.set(g.h,g);if(!nx.has(g.a))nx.set(g.a,g)}const y=new Set();for(const g of BY.get(D-1)||[]){y.add(g.h);y.add(g.a)}
  for(const id in S.t){const t=S.t[id],g=nx.get(id);if(id===S.my)continue;if(!g){t.dl=1.3;t.pl=null;continue}if(!t.pl||t.pl.g!==g.id)t.pl={g:g.id,n:0};const gap=g.d-D,r=RO[id]||[];let e=0,n=0;for(const i of r){const p=S.p[i];if(!p.inj&&n<9){e+=p.en;n++}}e/=Math.max(1,n);
    if(!gap){t.dl=1.3;continue}if(y.has(id)||e<70){t.dl=-.5;t.pl.n+=.15;t.pl.r=(t.pl.r||0)+1}else if(gap===1){t.dl=.9;t.pl.n+=.6}else{t.dl=2;t.pl.n+=1}}}
/* the test bench: play the next game many times on paper, keep what wins. Used by your next opponent and, if you ask, by your own staff */
function testPlans(t,o,g,n=120){const home=g.h===t.id,mk=(tm,tac,rot)=>{const s=side(tm,null);s.tac=tac;if(rot)s.rot=rot;return s},opp=mk(o,o.id===S.my?o.tac:gamePlan(o,t,g)),C=[['base',{...t.tac,say:['Our own game, nothing special.'],dc:mainCov(t.tac)}],['read',mkPlan(t,o,g)],...['switch','drop','hedge'].filter(c=>t.fam[c]>46&&mainCov(t.tac)!==c).map(c=>[c,mkPlan(t,o,g,{cov:c})]),...AKS.slice().sort((a,b)=>t.fam[b]-t.fam[a]).slice(0,3).map(k=>['more '+k,mkPlan(t,o,g,{act:k})]),['fast',mkPlan(t,o,g,{tempo:14})],['slow',mkPlan(t,o,g,{tempo:-14})]].map(([k,z])=>({k,z,s:0,n:0,p:k==='base'?-.8:k==='read'?.8:0}));
  const run=(c,m)=>{for(let i=0;i<m;i++){const A=mk(t,c.z),G=new Game(home?A:opp,home?opp:A,{nba:LG[g.lg].nba,neutral:g.neu,hca:homeEdge(T(g.h),T(g.a)),riv:0});G.run();c.s+=(G.s[0].score-G.s[1].score)*(home?1:-1);c.n++}},est=c=>{const w=4/(4+170/Math.max(1,c.n));return c.n?c.p*(1-w)+w*c.s/c.n+(1-w)*mean:c.p};let mean=0,L=C;const upd=()=>{mean=C.reduce((s,c)=>s+c.s,0)/Math.max(1,C.reduce((s,c)=>s+c.n,0))};
  for(const f of[.45,.3,.25]){const m=Math.max(4,Math.round(n*f/L.length));for(const c of L)run(c,m);upd();L=L.slice().sort((a,b)=>est(b)-est(a)).slice(0,Math.max(2,Math.ceil(L.length*.4)))}
  C.sort((a,b)=>(b.n>=L[0].n?est(b):-99)-(a.n>=L[0].n?est(a):-99));return C.map(c=>({k:c.k,z:c.z,m:c.n?c.s/c.n:0,e:est(c),n:c.n}))}
/* your next opponent does it before the game. A weaker coach does not always believe the numbers */
function oppPlan(t,g){const k=g.id+t.id;if(PLC[k]&&PLC[k].tst)return PLC[k];const L=testPlans(t,me(),g),q=planQ(t),z=(rnd()<.35+q*.65?L[0]:L[Math.min(L.length-1,1+Math.floor(rnd()*3))]).z;z.tst=1;return PLC[k]=z}
