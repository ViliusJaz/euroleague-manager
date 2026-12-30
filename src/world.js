/* ===== World: state, calendar, competitions ===== */
let S=null,BY=new Map(),RO={};
const LG={E:{n:'EuroLeague',s:'EL',c:'#e8590c'},U:{n:'EuroCup',s:'EC',c:'#1971c2'},B:{n:'Champions League',s:'BCL',c:'#7048e8'},N:{n:'NBA',s:'NBA',c:'#c2255c',nba:true},G:{n:'G League',s:'GL',c:'#868e96',nba:true},
 ABA:{n:'Adriatic League',s:'ABA',dom:1,ct:'SRB'},LKL:{n:'Lithuanian LKL',s:'LKL',dom:1,ct:'LTU'},ACB:{n:'Spanish Liga ACB',s:'ACB',dom:1,ct:'ESP'},BBL:{n:'German BBL',s:'BBL',dom:1,ct:'GER'},LNB:{n:'French LNB',s:'LNB',dom:1,ct:'FRA'},LBA:{n:'Italian Lega Basket',s:'LBA',dom:1,ct:'ITA'},BSL:{n:'Turkish Super League',s:'BSL',dom:1,ct:'TUR'},ISR:{n:'Israeli Premier League',s:'ISR',dom:1,ct:'ISR'},GBL:{n:'Greek Basket League',s:'GBL',dom:1,ct:'GRE'},NBL:{n:'Australian NBL',s:'NBL',dom:1,ct:'AUS',imp:4,loc:['AUS','NZL']},BLG:{n:'Japanese B.League',s:'B.LGE',dom:1,ct:'JPN',imp:5,loc:['JPN']},F:{n:'Friendly',s:'FR',c:'#adb5bd'}};
const OLDL=['ABA','LKL','ACB','BBL','LNB','LBA','BSL','ISR','GBL','NBL','BLG'],DOM=[...OLDL,...Object.keys(NEWL)];
for(const k in NEWL)LG[k]={...NEWL[k],dom:1,...(NEWL[k].imp?{loc:NEWL[k].loc||[NEWL[k].ct]}:{})};LG.NBL.rg='AUS';LG.BLG.rg='JPN';LG.ABA.fl=['SRB','CRO','SLO','MNE','BIH'];
for(const k of DOM)LG[k].c=LG[k].rg&&LG[k].rg!=='RUS'?'#0c8599':LG[k].low?'#66a80f':'#2f9e44';
/* every name carries its flag; n0 is the plain name */
for(const k in LG)if(k!=='F'){const l=LG[k],f=l.fl?l.fl.map(flagOf):[flagOf(l.dom?l.ct:l.nba?'USA':'EU')];l.n0=l.n;l.s0=l.s;l.flag=f.join('');l.n=l.flag+' '+l.n;l.s=(l.fl&&l.fl.length<3?l.flag:f[0])+' '+l.s}
/* day 0 is always 28 September */
const dateOf=(d,y=S.season)=>new Date(Date.UTC(y,8,28)+d*864e5);
const nmFix=s=>s.replace(/ (Iii|Ii|Iv)\b/g,z=>z.toUpperCase()).replace(/\bMc([a-z])/g,(z,c)=>'Mc'+c.toUpperCase());
const lc=s=>s.charAt(0).toLowerCase()+s.slice(1);
const fmtD=(d,o={weekday:'short',day:'numeric',month:'short'})=>dateOf(d).toLocaleDateString('en-GB',{...o,timeZone:'UTC'});
const wd=d=>dateOf(d).getUTCDay();
const seasonN=y=>`${y}-${String(y+1).slice(2)}`;
const K={CAMP:-44,NCAMP:1,NROST:21,ELDL:92,EUDL:157,NTD:136,NBUY:154,NGUAR:104,N10:99,EXPFA:120,LOTT:224,DRAFT:269,END:276,START:-89,MORA:-84,D15:78};
const ageAt=(p,t)=>(t-Date.parse(p.b))/31557600000,age=p=>Math.floor(ageAt(p,dateOf(S.day).getTime()));
const T=id=>S.t[id],P=id=>S.p[id],me=()=>S.t[S.my];
const roster=id=>(RO[id]||[]).map(P);
const region=t=>isEU(t)?LG[t.d]?.rg||'EU':'US';
/* import places in Australia and Japan */
const impFull=(t,p)=>{const l=LG[t.d];return!!(l&&l.imp&&!isLoc(p,t.d,t)&&p.tm!==t.id&&roster(t.id).filter(q=>!isLoc(q,t.d,t)).length>=Math.max(l.imp,t.imp0||0))};
const isN=t=>t.lg==='N',isG=t=>t.lg==='G',isEU=t=>t.lg!=='N'&&t.lg!=='G';
const h01=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}h^=h>>>16;h=Math.imul(h,0x85ebca6b);h^=h>>>13;h=Math.imul(h,0xc2b2ae35);h^=h>>>16;return(h>>>0)/4294967296};
const coachOf=t=>S.c.find(c=>c.tm===t.id);
const pn=p=>`${p.f} ${p.l}`.trim();
const topOv=(t,n=9)=>{const a=(RO[t.id]||[]).map(id=>S.p[id].ov).sort((x,y)=>y-x).slice(0,n);return a.reduce((x,y)=>x+y,0)/Math.max(1,a.length)};
const news=(txt,k='',tm)=>{S.news.unshift({d:S.day,y:S.season,txt,k,tm});if(S.news.length>260)S.news.pop()};
const inbox=(ti,txt,act,from)=>{const m={id:++S.uid,d:S.day,y:S.season,ti,txt,act:act||null,from:from||'',read:false};S.inb.unshift(m);if(S.inb.length>90)S.inb.pop();if(act)S.stop=ti;return m};
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const move=(p,to)=>{const a=RO[p.tm];if(a){const i=a.indexOf(p.id);if(i>=0)a.splice(i,1)}p.tm=to||'';if(to)(RO[to]=RO[to]||[]).push(p.id)};
function index(){BY=new Map();for(const g of S.sched){if(!BY.has(g.d))BY.set(g.d,[]);BY.get(g.d).push(g)}RO={};for(const id in S.t)RO[id]=[];for(const id in S.p){const p=S.p[id];if(p.tm&&RO[p.tm])RO[p.tm].push(id)}}
function addGame(g){g.id=++S.uid;S.sched.push(g);if(!BY.has(g.d))BY.set(g.d,[]);BY.get(g.d).push(g);return g}
const gamesOn=(id,d)=>(BY.get(d)||[]).filter(g=>g.h===id||g.a===id);
const busy=(id,d)=>gamesOn(id,d).length>0;
/* personality numbers from the published archetype; everyone without one is ordinary */
const ARCH={neutral:{n:'No public profile',ego:50,tmp:45,pro:60,loy:50,amb:50},strongwilled:{n:'Strong-willed',ego:80,tmp:72,pro:50,loy:40,amb:65},star:{n:'Star mentality',ego:82,tmp:52,pro:62,loy:42,amb:80},fiery:{n:'Fiery competitor',ego:62,tmp:84,pro:52,loy:55,amb:62},leader:{n:'Leader',ego:50,tmp:35,pro:90,loy:68,amb:55},pro:{n:'Model professional',ego:38,tmp:25,pro:92,loy:62,amb:52},glue:{n:'Team-first',ego:25,tmp:35,pro:84,loy:72,amb:42},quiet:{n:'Quiet and reserved',ego:36,tmp:20,pro:78,loy:60,amb:48}};
const EURO=new Set('LTU LAT EST SRB SLO CRO BIH MNE MKD GRE TUR ITA ESP FRA GER BEL NED POL CZE SVK HUN ROU BUL UKR RUS BLR GEO ISR FIN SWE DEN NOR ISL GBR IRL POR SUI AUT ALB KOS CYP ARM AZE LUX'.split(' '));
function newWorld(D,my){
  S={v:2,season:2026,day:-58,uid:0,my,t:{},p:{},c:[],sched:[],tb:{},po:{},news:[],inb:[],hist:[],board:62,cr:62,tac:null,plan:{},autoPrac:true,fin:{},led:[],cash:0,talk:{},speech:[],pledge:[],rots:[],rsel:'auto',v3:1,spo:[],merch:[],ann:[],scout:{},mv:[],ret:[],v5:1,v6:1,v7:1,v8:1,fired:false,stop:null,prom:{},ask:null,picks:{},nba:capRules(2026),wv:[],offers:[],lastRep:null,cals:{},rat:{}};
  addWorld(D);
  S.tac=JSON.parse(JSON.stringify(me().tac));S.cash=me().cash;me().tac=S.tac;
  initCollege();initPeople();for(const y of[2027,2028,2029,2030,2031,2032,2033])mkPicks(y);
  schedule(D);finReset();S.obj=objective(me());if(isN(me()))hardRosterNote();
  for(const p of Object.values(S.p)){const j=p.x.ij;if(j&&j[3])p.preInj=j[3]}
  initKnow();
  welcome();return S}
/* clubs, players and coaches from the data file; older saves use it to bring in what is new */
function addWorld(D,okT=()=>true,okP=()=>true){
  const fresh=!S.c.length,NT=D.teams.filter(okT).map(t=>t.id),nt=new Set(NT),NP=[];
  for(const t of D.teams)if(nt.has(t.id))S.t[t.id]={...t,chem:58,str:0,last:[],trk:{},fam:null,tac:null,w:0,l:0};
  for(const a of D.players){if(!okP(a))continue;const x={...a[19]},p={id:a[0],f:a[1],l:nmFix(a[2]),b:a[3].length>7?a[3]:'2001-01-01',ht:a[4],wt:a[5],ct:a[6],pos:a[7],tm:a[8],num:a[9],ov:a[10],pot:a[11],a:a[12].slice(),u:a[13],t3:a[14],tf:a[15],sal:a[16],un:a[17],rs:a[18],x,en:100,mo:68,form:0,wm:0};{const f=p.tm[0]==='E'?Math.round((RF[p.tm.slice(2)]||0)*9):0;if(f){p.ov+=f;p.pot=Math.max(p.ov,p.pot);for(let i=0;i<19;i++)p.a[i]=clamp(p.a[i]+f,25,99)}}if(PI[p.pos]>=3){const z=clamp((p.a[15]-58)*.42+(p.a[14]-48)*.2-(p.u-14)*1.6,0,22);p.a[1]=Math.max(35,p.a[1]-z)} /* rim runners finish, they do not post up */initP(p);S.p[p.id]=p;NP.push(p)}
  D.coaches.forEach((c,i)=>{if(!fresh&&!nt.has(c[3]))return;const o=c[5];S.c.push({id:'c'+i,n:c[0],b:c[1],ct:c[2],tm:c[3],ov:c[4],sys:o[0],cov:o[1],tempo:o[2],dem:o[3],dev:o[4],dis:o[5],rot:o[6],nt:o[7],k:o[8],sal:c[6]||0,role:c[7],un:c[3]?2027+Math.floor(h01(c[0])*2.4):0,w:0,l:0})});
  for(const c of S.c){if(c.off)continue;c.off=clamp(c.ov+(c.sys==='rungun'||c.sys==='motion'?2:0)+(h01(c.n+'of')-.5)*6,40,99);c.def=clamp(c.ov+(c.dem-11)*.8+(h01(c.n+'df')-.5)*6,40,99);if(!c.sal)c.sal=coachWage(c)}
  RO={};index();
  for(const t of NT.map(T)){const c=coachOf(t);t.tac=newTac(c?.sys,c?.cov,{tempo:c?.tempo});t.fam=newFam(isN(t)?56:52);{const f=t.lg==='E'?RF[t.id.slice(2)]||0:0;t.chem+=f*30;for(const k in t.fam)t.fam[k]+=f*20}t.ow=t.ow||genOwner(t);t.ow={n:t.ow[0],s:t.ow[1],nt:t.ow[2]};t.spd=(t.sp||[]).map(z=>({n:z[0],slot:z[1],amt:z[2],loc:z[3],un:2027+Math.floor(h01(z[0]+t.id)*3),real:1}));if(isEU(t))fillSponsors(t);t.cash=Math.round((t.bud||0)*.07);t.need=null;const L=LG[t.d];if(NEWL[t.d]&&t.id[0]==='W')roster(t.id).filter(p=>!isLoc(p,t.d,t)).sort((a,b)=>b.ov-a.ov).slice(RULE[t.d].f+(L.imp?0:1)).forEach(p=>{p.x.hg=L.loc?L.loc[0]:L.ct;p.x.hge=1});if(L&&L.imp)t.imp0=roster(t.id).filter(p=>!isLoc(p,t.d,t)).length}
  /* no public salary and end of the bench: at most three two-way deals (four seasons or fewer of experience); the rest are on minimum deals */
  for(const t of NT.map(T))if(isN(t)){let n=0;for(const p of nbaTW(t).sort((a,b)=>(a.x.xp||0)-(b.x.xp||0)||a.ov-b.ov))if((p.x.xp||0)>3||p.ov>=74||++n>3){delete p.x.tw;delete p.x.ss;p.sal=minSal(p)}}
  for(const p of NP)initContract(p);
}
function initP(p){setPers(p);
  const nb=p.tm&&p.tm[0]==='N',hadEu=p.rs.some(r=>r[1]!=='N'&&r[1]!=='G'&&r[1]!=='C');p.ad=nb||(p.tm&&p.tm[0]==='G')||p.x.sc?(EURO.has(p.ct)?.88:hadEu?.85:.6):1;if(p.tm&&p.tm[0]!=='N'&&p.tm[0]!=='G'){const l=p.rs.filter(r=>r[0]===25);if(l.length&&l.every(r=>'NG'.includes(r[1])))p.ad=EURO.has(p.ct)?.92:.72}}
const domOf=t=>t.d,compsOf=t=>[t.lg!=='D'?t.lg:'',t.d].filter(Boolean);
const genOwner=t=>{const h=h01(t.id+'ow'),ct=t.city;return isG(t)?['Parent NBA club','corporate','']:h<.3?[`${ct} investors’ group`,'corporate','Ownership data not collected for this club.']:h<.55?[`${ct} municipality and partners`,'reserved','Ownership data not collected for this club.']:h<.8?[`${ct} supporters’ association`,'members','Ownership data not collected for this club.']:[`${ct} business family`,'family','Ownership data not collected for this club.']};
const OST={volcanic:{n:'Volcanic',d:'Reacts in public, swings hard after every result, spends when excited.',sw:1.6,pat:.7,sp:1.25},ambitious:{n:'Ambitious',d:'Will spend to win and wants progress every year.',sw:1.15,pat:.95,sp:1.15},reserved:{n:'Reserved',d:'Calm, deals with problems in private, dislikes overspending.',sw:.65,pat:1.3,sp:.95},corporate:{n:'Corporate',d:'Budget first. Judges the season as a whole.',sw:.8,pat:1.15,sp:.95},members:{n:'Members’ club',d:'The president feels every whistle from the stands.',sw:1.25,pat:.85,sp:1.05},family:{n:'Family',d:'Long memories and personal loyalty.',sw:.9,pat:1.15,sp:1},patron:{n:'Patron',d:'One person pays the bills and can change their mind.',sw:1.05,pat:1,sp:1.05},'hands-on':{n:'Hands-on',d:'Has opinions on players and shares them with you.',sw:1.2,pat:.9,sp:1.05}};
const rival=(a,b)=>DATA.riv.find(r=>(r[0]===a&&r[1]===b)||(r[0]===b&&r[1]===a));
const heat=(a,b)=>{const r=rival(a,b);if(r)return r[2];const x=T(a),y=T(b);return x&&y&&x.city===y.city?45:0};
/* starting cohesion of EuroLeague clubs, from the gap between their real first 19 rounds of 2026-27 and what the ratings alone predict */
const RF={OLY:.08,ULK:.09,PAN:.15,PAM:.12,DUB:.12,RED:.2,ZAL:.18,VIR:.02,PRS:.17,PAR:.02,MAD:-.14,MIL:.03,HTA:-.27,BAR:.02,IST:-.22,BES:-.04,BAS:-.04,TEL:-.27,MUN:-.17,ASV:-.01};
/* ---------- schedule ---------- */
function rrobin(ids){const a=ids.slice();if(a.length%2)a.push(null);const n=a.length,R=[];for(let r=0;r<n-1;r++){const m=[];for(let i=0;i<n/2;i++){let h=a[i],w=a[n-1-i];if((i?i:r)%2)[h,w]=[w,h];if(h&&w)m.push([h,w])}R.push(m);a.splice(1,0,a.pop())}return R}
function schedule(D,again){
  S.sched=[];S.po={};S.tb={};BY=new Map();
  const map={};for(const l of['E','U','B','N']){const tpl=[...new Set(D.sched.filter(g=>g[0]===l).flatMap(g=>[g[3],g[4]]))],now=Object.values(S.t).filter(t=>t.lg===l).map(t=>t.id);
    if(!again){tpl.forEach(i=>map[l+i]=i)}else if(l==='N'){tpl.forEach(i=>map[l+i]=i)}else{const z=shuffle(now.slice());tpl.forEach((i,k)=>{map[l+i]=z[k];const c=D.teams.find(t=>t.id===i).conf;if(l!=='E')T(z[k]).conf=c})}}
  const fl=again&&S.season%2;for(const g of D.sched){let h=map[g[0]+g[3]],a=map[g[0]+g[4]];if(fl&&g[0]==='N')[h,a]=[a,h];addGame({lg:g[0],d:g[1],r:g[2],h,a,k:'RS'})}
  // G League: from mid November to late March
  {const R=[];const ids=Object.values(S.t).filter(t=>t.lg==='G').map(t=>t.id);shuffle(ids);R.push(...rrobin(ids),...rrobin(ids).map(m=>m.map(([a,b])=>[b,a])));R.slice(0,37).forEach((m,r)=>{const d=45+Math.round(r*138/36);m.forEach(([h,a])=>addGame({lg:'G',d,r:r+1,h,a,k:'RS'}))})}
  // domestic leagues: weekends, away from European games of the same clubs
  for(const l of DOM)domSched(l);
  for(const g of S.sched)for(const x of[g.h,g.a])tbl(g.lg,x)}
function domSched(l,from=-99){
  const sats=[];for(let d=-60;d<244;d++)if(wd(d)===6)sats.push(d);
  {const ts=Object.values(S.t).filter(t=>t.d===l).map(t=>t.id);let R=[];
    if(l==='ABA'){for(const gr of['A','B']){const z=shuffle(ts.filter(i=>T(i).dg===gr)),q=rrobin(z);[...q,...q.map(m=>m.map(([a,b])=>[b,a]))].forEach((m,i)=>{(R[i]=R[i]||[]).push(...m)})}
      const A=ts.filter(i=>T(i).dg==='A'),B2=ts.filter(i=>T(i).dg==='B');for(let r=0;r<Math.min(10,A.length);r++){const m=A.map((a,i)=>{const b=B2[(i+r)%B2.length];return r%2?[b,a]:[a,b]});R.push(m)}}
    else{const z=shuffle(ts),q=rrobin(z),rv=q.map(m=>m.map(([a,b])=>[b,a]));R=[...q,...rv];if(l==='LKL')R=[...R,...rrobin(shuffle(z.slice())),...q.map(m=>m.map(([a,b])=>[b,a]))];if(l==='NBL')R=[...R,...rrobin(shuffle(z.slice())),...rv].slice(0,33);if(l==='BLG')R=[...R,...rrobin(shuffle(z.slice())).slice(0,10)];const lg=LG[l].leg;if(lg===1)R=q;if(lg>2)R=[...R,...rrobin(shuffle(z.slice()))];if(lg>3)R=[...R,...q.map(m=>m.map(([a,b])=>[b,a]))]}
    const w=LG[l].win,rg=LG[l].rg,n=R.length,last=w?w[1]:l==='NBL'?143:l==='BLG'?214:l==='LKL'?224:l==='ACB'||l==='BBL'?228:218,first=w?w[0]:l==='NBL'?-10:l==='BLG'?-6:l==='ISR'?12:l==='GBL'?5:-2,av=sats.filter(d=>d>=first&&d<=last&&!(!rg&&(d>=142&&d<=148||d>=56&&d<=62)));
    R.forEach((m,r)=>{const base=n<=av.length?av[Math.floor(r*av.length/n)]:Math.round(first+3+r*(last-first-4)/(n-1));for(const[h,a]of m){let best=base,bs=99;for(const o of[0,1,-1,2,-2,3,-3,4,-4]){const d=base+o;let s=Math.abs(o)*.4+(wd(d)===0||wd(d)===6?0:1.1);for(const t of[h,a]){if(busy(t,d))s+=50;if(busy(t,d-1))s+=1.6;if(busy(t,d+1))s+=1.6}if(s<bs){bs=s;best=d}}if(best>from)addGame({lg:l,d:best,r:r+1,h,a,k:'RS'})}})}}
const tbl=(l,id)=>{const a=S.tb[l]=S.tb[l]||{};return a[id]=a[id]||{w:0,l:0,pf:0,pa:0}};
const pct=r=>r&&r.w+r.l?r.w/(r.w+r.l):0;
const grpOf=(l,t)=>l==='ABA'?t.dg:l==='BLG'?t.conf:l==='E'||LG[l].dom?'':t.conf;
const table=(l,g)=>Object.keys(S.tb[l]||{}).map(T).filter(t=>!g||grpOf(l,t)===g).sort((a,b)=>{const x=S.tb[l][a.id],y=S.tb[l][b.id];return pct(y)-pct(x)||(y.pf-y.pa)-(x.pf-x.pa)||b.pr-a.pr});
const groups=l=>l==='N'||l==='G'||l==='BLG'?['East','West']:l==='ABA'?['A','B']:l==='U'?['A','B','C','D']:l==='B'?['A','B','C','D','E','F','G','H']:[''];
/* ---------- playoffs: [name, wins needed, earliest day, pattern] ---------- */
const DP=[['Quarterfinals',2,222,'HAH'],['Semifinals',3,234,'HHAAH'],['Final',3,248,'HHAAH']];
const POST={E:[['Play-In',1,203],['Play-In decider',1,206],['Playoffs',3,210,'HHAAH'],['Semifinal',1,236,'N'],['Final',1,238,'N']],U:[['Eighthfinals',2,121,'HAH'],['Quarterfinals',2,149,'HAH'],['Semifinals',2,177,'HAH'],['Final',2,205,'HAH']],B:[['Round of 16',2,113,'HAH'],['Quarterfinals',2,169,'HAH'],['Semifinal',1,226,'N'],['Final',1,228,'N']],G:[['First round',1,186],['Conference semifinals',1,188],['Conference finals',1,191],['Finals',2,194,'HAH']],
 N:[['Play-In',1,198],['Play-In decider',1,200],['First round',4,202,'HHAAHAH'],['Conference semifinals',4,217,'HHAAHAH'],['Conference finals',4,232,'HHAAHAH'],['NBA Finals',4,248,'HHAAHAH']]};
for(const l of DOM){const w=LG[l].win;POST[l]=w?[['Quarterfinals',2,w[1]+3,'HAH'],['Semifinals',2,w[1]+10,'HAH'],['Final',3,w[1]+17,'HHAAH']]:DP}
POST.NBL=[['Play-In',1,149],['Play-In decider',1,152],['Semifinals',2,157,'HAH'],['Championship Series',3,167,'HAHAH']];
function freeDay(d,a,b){let k=0;while((busy(a,d)||busy(b,d)||(k<4&&(busy(a,d-1)||busy(b,d-1)||(BY.get(d-1)||[]).length<0)))&&k++<14)d++;return d}
function mkStage(l,i,pairs){const[n,need]=POST[l][i],R={n,i,series:pairs.map(([a,b])=>({a,b,w:[0,0],need,win:null}))};S.po[l].rounds.push(R);R.series.forEach(s=>schedSeries(l,R,s))}
function schedSeries(l,R,s){const[n,need,day,pat='H']=POST[l][R.i],k=s.w[0]+s.w[1],home=pat[k]!=='A';const d=freeDay(Math.max(day,S.day+(k?2:1)),s.a,s.b);addGame({lg:l,d,r:0,k:'PO',po:n+(need>1?`, game ${k+1}`:''),h:home?s.a:s.b,a:home?s.b:s.a,neu:pat==='N',ser:[R.i,R.series.indexOf(s)]})}
function checkPO(l){
  let po=S.po[l];
  if(!po){if(!S.tb[l]||S.sched.some(g=>g.lg===l&&g.k==='RS'&&!g.s))return;po=S.po[l]={rounds:[],champ:null};const s=c=>table(l,c).map(t=>t.id);let pr;
    if(l==='E'){const e=po.seed=s('');pr=[[e[6],e[7]],[e[8],e[9]]]}
    else if(l==='NBL'){const e=po.seed=s('');pr=[[e[2],e[3]],[e[4],e[5]]]}
    else if(l==='N'){pr=[];po.sd={};for(const c of['East','West']){const e=po.sd[c]=s(c);pr.push([e[6],e[7]],[e[8],e[9]])}}
    else if(l==='U'){const[A,B2,C,D]=['A','B','C','D'].map(s);pr=[[A[0],B2[3]],[C[1],D[2]],[B2[0],A[3]],[D[1],C[2]],[C[0],D[3]],[A[1],B2[2]],[D[0],C[3]],[B2[1],A[2]]]}
    else if(l==='B'){const x={},k=groups('B');for(const c of k)x[c]=s(c);pr=[];for(let i=0;i<8;i+=2)pr.push([x[k[i]][0],x[k[i+1]][1]]);for(let i=0;i<8;i+=2)pr.push([x[k[i+1]][0],x[k[i]][1]])}
    else if(l==='G'){pr=[];for(const c of['East','West']){const e=s(c);pr.push([e[0],e[7]],[e[3],e[4]],[e[1],e[6]],[e[2],e[5]])}}
    else{const e=s('');pr=[[e[0],e[7]],[e[3],e[4]],[e[1],e[6]],[e[2],e[5]]]}
    mkStage(l,0,pr);if(S.tb[l][S.my]){const inn=(l==='E'?po.seed.slice(0,10):l==='NBL'?po.seed.slice(0,6):l==='N'?[...po.sd.East.slice(0,10),...po.sd.West.slice(0,10)]:pr.flat()).includes(S.my);inbox(inn?`${LG[l].n}: you are in the postseason`:`${LG[l].n}: regular season over`,inn?`${me().sh} qualified. The bracket is in Leagues.`:`${me().sh} did not qualify.`)}return}
  if(po.champ)return;const R=po.rounds[po.rounds.length-1];if(R.series.some(s=>!s.win))return;
  const W=R.series.map(s=>s.win),Ls=R.series.map(s=>s.win===s.a?s.b:s.a),i=R.i;
  if(i===POST[l].length-1){po.champ=W[0];const t=T(W[0]);news(`${t.name} are ${LG[l].n} champions.`,'big',t.id);t.ti=(t.ti||0)+1;t.pr=Math.min(99,t.pr+(l==='E'||l==='N'?2:1));for(const p of roster(t.id)){p.mo=clamp(p.mo+12,0,100);(p.ho=p.ho||[]).push(`${LG[l].s} champion ${seasonN(S.season)}`)}
    if(W[0]===S.my){income('Prizes',l==='E'?1500:l==='N'?9000:LG[l].dom?250:700);S.board=clamp(S.board+28,0,100);inbox('Champions!',`${t.name} have won the ${LG[l].n}. ${ownerLine('title')}`,null,t.ow.n)}return}
  let pr;
  if((l==='E'||l==='NBL')&&i===0)pr=[[Ls[0],W[1]]];
  else if(l==='NBL'&&i===1){const e=po.seed;pr=[[e[0],W[0]],[e[1],po.rounds[0].series[0].win]]}
  else if(l==='E'&&i===1){const e=po.seed;pr=[[e[0],W[0]],[e[3],e[4]],[e[1],po.rounds[0].series[0].win],[e[2],e[5]]]}
  else if(l==='N'&&i===0)pr=[[Ls[0],W[1]],[Ls[2],W[3]]];
  else if(l==='N'&&i===1){pr=[];['East','West'].forEach((c,k)=>{const e=po.sd[c],s7=po.rounds[0].series[k*2].win,s8=W[k];pr.push([e[0],s8],[e[3],e[4]],[e[1],s7],[e[2],e[5]])})}
  else{pr=[];for(let k=0;k<W.length;k+=2){let[a,b]=[W[k],W[k+1]];if(pct(S.tb[l][b])>pct(S.tb[l][a]))[a,b]=[b,a];pr.push([a,b])}}
  mkStage(l,i+1,pr)}
/* ---------- match day ---------- */
const avgMo=t=>{const r=roster(t.id);return r.reduce((s,p)=>s+p.mo,0)/Math.max(1,r.length)};
function side(t,g){const mine=t.id===S.my,c=coachOf(t),dr=dress(t,g),ps=dr.ps,real=g&&g.lg!=='F',opp=real&&T(g.h===t.id?g.a:g.h);let rot=null;if(mine){const z=rotFor(g);if(z)rot={...z,start:z.start.filter(i=>P(i)?.tm===t.id)}}
  const tac=mine?userTac(g):real?opp.id===S.my?oppPlan(t,g):gamePlan(t,opp,g):t.tac,own=!mine||real&&tac.say;if(!mine&&real)rot=planRot(t,opp,g,ps,tac);
  const fc=mine?coachFit(c,t.tac)*.05-2.5:0;return{id:t.id,name:t.sh,ps,rot,sat:dr.sat.map(p=>p.id),cf:dr.cf,frn:dr.frn,fd:mine&&S.fe&&S.fe.length?S.fe:null,film:mine?g&&S.scout[g.id]||0:clamp(((c?.ov||62)-58)*.09+planFilm(t,g),0,3),tac,fam:own&&!mine?planFam(t,g,tac):t.fam,coach:c&&{off:c.off+fc,def:c.def+fc,ovr:c.ov},chem:t.chem+(avgMo(t)-66)*.45+(mine?(S.cr-60)*.12:0)}}
/* saved rotations: one is the everyday choice, others can be tied to a kind of game */
const RUSE={'':'Only when I choose it',dom:'Domestic league games',eur:'European games',big:'Strong opponents',small:'Weak opponents',b2b:'Second game in three days',po:'Playoffs'};
const curRot=()=>(S.rots||[]).find(r=>r.id===S.rsel)||null;
function rotFits(r,g){if(!g||!r.use)return false;const o=T(g.h===S.my?g.a:g.h),d=topOv(o,8)-topOv(me(),8);return r.use==='dom'?!!LG[g.lg].dom:r.use==='eur'?['E','U','B'].includes(g.lg):r.use==='big'?d>-1.5:r.use==='small'?d<-5:r.use==='b2b'?busy(S.my,g.d-1)||busy(S.my,g.d-2):r.use==='po'?g.k==='PO':false}
function rotFor(g){if(g&&S.gp&&S.gp.g===g.id&&S.gp.rot)return S.gp.rot==='auto'?null:S.rots.find(r=>r.id===S.gp.rot)||null;if(g){const ord=['po','b2b','big','small','eur','dom'],z=(S.rots||[]).filter(r=>rotFits(r,g)).sort((a,b)=>ord.indexOf(a.use)-ord.indexOf(b.use))[0];if(z)return z}return curRot()}
/* tonight: the everyday tactics, then the coach’s plan for this opponent (can be switched off), then whatever you changed yourself */
const coachPlan=g=>g&&g.lg!=='F'&&S.apl!==0?gamePlan(me(),T(g.h===S.my?g.a:g.h),g):me().tac;
const userTac=g=>{const b=coachPlan(g);if(!(g&&S.gp&&S.gp.g===g.id))return b;const o=S.gp.o;return{...b,...o,pr:{...b.pr,...o.pr},...(o.mix?{mix:{...b.mix,...o.mix}}:{}),vs:o.vs||b.vs}};
const homeEdge=(h,a)=>{const gap=topOv(a)-topOv(h);return(h.hca||3)*(1-clamp(gap/14,0,.55))}; // very strong visitors care less about the noise
function makeGame(g,live){const h=T(g.h),a=T(g.a);cover(h,g);cover(a,g);const G=new Game(side(h,g),side(a,g),{nba:LG[g.lg].nba||(g.lg==='F'&&isN(h)),neutral:g.neu,live,hca:homeEdge(h,a)*crowd(h),riv:g.lg==='F'?0:heat(g.h,g.a)});G.s.forEach((s,i)=>{const t=i?a:h;s.mot=(s.mot||0)+voiceOf(t)+roomOf(t);if(t.id===S.my&&S.mot&&S.mot.g===g.id)s.mot+=S.mot.v;if(t.id===S.my&&S.scout[g.id])s.mot=(s.mot||0)+S.scout[g.id]*.004});return G}
const winProb=(h,a,neu)=>1/(1+Math.exp(-((topOv(h,8)-topOv(a,8))*.21+(neu?0:.42*(h.hca||3)/3.4)+(((h.gs||60)-(a.gs||60))*.012))));
function record(g,G){
  const h=T(g.h),a=T(g.a),s=[G.s[0].score,G.s[1].score],fr=g.lg==='F';g.s=s;if(G.q>4)g.ot=G.q-4;const bx=G.box(),mineG=g.h===S.my||g.a===S.my,ht=fr?0:heat(g.h,g.a);
  for(const z of G.hurt||[]){const p=P(z.id);if(p&&!p.inj)injure(p,null,z.i?a:h,0,'in the game')}
  if(mineG){const mi=g.h===S.my?0:1,oz=G.s[1-mi].tac;if(oz.say&&oz.say.length)g.opl=oz.say.slice(0,5);const rs=G.s[1-mi].S.rot&&G.s[1-mi].S.rot.rest;if(rs&&rs.length)(g.opl=g.opl||[]).push(`Fewer minutes for ${rs.slice(0,3).map(i=>P(i)?.l).filter(Boolean).join(', ')}, who ${rs.length>1?'were':'was'} tired.`);const mz=G.s[mi].tac;if(mz.say&&mz.say.length)g.mpl=mz.say.slice(0,5);const z=G.s[mi].tac.vs;if(z&&Object.keys(z).length)g.vs=JSON.parse(JSON.stringify(z));g.nt=(G.nt||[]).filter(n=>n.i===mi).slice(0,8);for(const id in me().tac.plans){const q=me().tac.plans[id];if((q.lr??1)<1&&bx[mi].some(b=>b.id===id&&b.b[0]>5))q.lr=Math.min(1,q.lr+.07)}
    g.box=bx;g.qs=G.qs.map(q=>q.slice());const i=g.h===S.my?0:1;g.rep={o:G.s[i].ro,d:G.s[i].rd}}
  [h,a].forEach((t,i)=>{const won=s[i]>s[1-i],c=coachOf(t);
    if(!fr){if(g.k==='RS'){const r=tbl(g.lg,t.id);won?r.w++:r.l++;r.pf+=s[i];r.pa+=s[1-i]}won?t.w++:t.l++;t.str=won?Math.max(1,t.str+1):Math.min(-1,t.str-1);t.last.push(won?'W':'L');if(t.last.length>6)t.last.shift();if(c)won?c.w++:c.l++}
    t.chem=clamp(t.chem+(won?.35:.1),20,95);t.gs=gelScore(G.s[i].g||gel(G.s[i].five.map(x=>x.p),t.tac));
    for(const k in G.s[i].ro)if(t.fam[k]!==undefined)t.fam[k]=Math.min(97,t.fam[k]+(100-t.fam[k])*.0022);for(const k in G.s[i].rd)if(t.fam[k]!==undefined)t.fam[k]=Math.min(97,t.fam[k]+(100-t.fam[k])*.0022);
    const pl={};for(const r of bx[i]){const p=P(r.id);pl[r.id]=r.b[0];const key=g.lg,st=(p.st=p.st||{})[key]=p.st[key]||{g:0,gs:0,hi:0,b:new Array(BN).fill(0)};st.g++;if(r.gs)st.gs++;for(let k=0;k<BN;k++)st.b[k]+=r.b[k];st.hi=Math.max(st.hi,r.b[1]);
      const m=r.b[0]/(G.fiba?1:1.2),pi=pir(r.b)/Math.max(9,m)*30,ex=(p.ov-topOv(h)*.5-topOv(a)*.5)*.75+15;p.form=clamp(p.form*.8+clamp((pi-ex)*.07,-1.5,1.5),-6,6);p.lg=(p.lg||[]);p.lg.push(Math.round(pir(r.b)));if(p.lg.length>6)p.lg.shift();
      p.en=clamp(p.en-m*(1.02-p.a[17]*.0045)*(1+ht*.002),25,100);p.wm+=m;learn(p,t,m/30*.85);p.ad=Math.min(1,p.ad+m*.00016*(EURO.has(p.ct)?1.5:1)*(.6+p.a[18]/140));injGame(p,m,t)}
    if(!fr){const sat=G.s[i].S.sat||[];for(const p of roster(t.id))if(sat.includes(p.id)){if(p.ps.ego>72)p.mo=clamp(p.mo-.35,2,100)}else moodGame(p,t,pl[p.id]||0,won,ht);const wp=winProb(h,a,g.neu);fanGame(t,g,won,i?1-wp:wp,s[i]-s[1-i],ht)}
  });
  if(g.ser){const R=S.po[g.lg].rounds[g.ser[0]],se=R.series[g.ser[1]],w=s[0]>s[1]?g.h:g.a;se.w[w===se.a?0:1]++;if(Math.max(...se.w)>=se.need)se.win=w;else schedSeries(g.lg,R,se)}
  if(mineG){const i=g.h===S.my?0:1,won=s[i]>s[1-i],t=me(),ex=fr?.5:(i?1-winProb(h,a,g.neu):winProb(h,a,g.neu)),o=OST[t.ow.s];
    if(!fr){const wt=(g.k==='PO'?2:1)*(isN(t)?.42:LG[g.lg].dom?.6:1)*(1+ht*.012)*o.sw;S.board=clamp(S.board+(won?3.1*(1-ex):-3.3*ex/o.pat)*wt,0,100);if(ht>=60)rivalAfter(g,won,ht)}
    S.cr=clamp(S.cr+(won?.4:-.3),0,100);if(i===0&&!g.neu)gate(g,ht);S.lastG=g.id;
    if(!fr)for(const pr of S.obj.kpi||[]);}
  if(S.mot&&S.mot.g===g.id)S.mot=null}
const userGame=()=>gamesOn(S.my,S.day).find(g=>!g.s);
const nextGame=()=>{let b=null;for(const g of S.sched)if(!g.s&&g.d>=S.day&&(g.h===S.my||g.a===S.my)&&(!b||g.d<b.d))b=g;return b};
function playDay(done){
  S.stop=null;if(done)record(done.g,done.G);prepDay();practiceDay();
  for(const g of(BY.get(S.day)||[]).slice())if(!g.s)record(g,makeGame(g).run());
  for(const l in POST)checkPO(l);
  bodies();lifeDay();retDay();marketDay();collegeDay();collegePull();ultDay();if(wd(S.day)===1)weekly();
  S.day++;if(S.day>=K.END)rollover();prepReset();dayEvents()}
function dayEvents(){
  const n=isN(me()),D=S.day,m=[];
  if(D===K.CAMP&&!n)inbox('Training camp opens',`The squad is back. Install your system now: practice points teach plays and coverages a little at a time, and friendlies test them.`,null,coachOf(me())?.n);
  if(D===K.NCAMP&&n)inbox('Training camp opens',`Camp runs until opening night. The roster must be down to 15 standard and 3 two-way contracts by ${fmtD(K.NROST)}.`,null,'League office');
  if(D===K.NROST-3&&n&&nbaStd(me()).length>15)inbox('Cut-down day is close',`You have ${nbaStd(me()).length} standard contracts. The limit is 15 on ${fmtD(K.NROST)}.`,{t:'squad'},'League office');
  if(D===K.ELDL-6&&me().lg==='E')inbox('EuroLeague transfer deadline',`Players who have played in the EuroLeague this season can move between EuroLeague clubs until ${fmtD(K.ELDL)}. Final registration is ${fmtD(K.EUDL)}.`,null,'EuroLeague');
  if(D===K.EUDL-6&&!n)inbox('Final registration deadline',`No signing after ${fmtD(K.EUDL)} can play this season.`,null,'League office');
  if(D===K.NTD-10&&n)inbox('Trade deadline in ten days',`Trades close on ${fmtD(K.NTD)}.`,{t:'market'},'League office');
  if(D===0)for(const p of Object.values(S.p))if(p.preInj&&p.tm){if(!p.inj)injure(p,p.preInj,T(p.tm),1);delete p.preInj}
  if(D===-20&&S.season>2026){const o=S.obj.txt;S.obj=objective(me());if(S.obj.txt!==o)inbox('Season target confirmed',`Now that the squads are clear, ${me().ow.n} expects this: ${lc(S.obj.txt)}.`,null,me().ow.n)}
  if(D===200&&n){const x=taxBill(me());if(x){fin('Luxury tax',-x);S.board=clamp(S.board-Math.min(14,x/EURK(9000)),0,100);inbox('Luxury tax bill',`The payroll was over the tax line. The bill is ${usd(x)}.`,null,'League office')}}
  if(D===K.LOTT)lottery();if(D===K.DRAFT)draftDay()}
function weekly(){
  aiWeek();pressWeek();sevWeek();weekFinance();const t=me(),o=OST[t.ow.s];
  if(!isN(t)&&S.day>20&&S.day<200||isN(t)&&S.day>45&&S.day<195){const l=t.lg!=='D'?t.lg:t.d,r=S.tb[l]?.[t.id];if(r&&r.w+r.l>6){if(S.board<=4){S.fired=true;S.stop='fired';inbox('You have been dismissed',ownerLine('fired'),null,t.ow.n)}else if(S.board<22&&!S.warn){S.warn=S.day;inbox('The owner wants answers',ownerLine('warn'),null,t.ow.n)}else if(S.board>40)S.warn=0}}
  coachWeek();playerWeek();sponsorWeek();ownerWeek();
  for(const m of S.inb)if(m.act&&m.act.x&&S.day>m.act.x){if(['dec','bid','trade','coach','owner','talk'].includes(m.act.t))m.txt+=' (No longer open.)';m.act=null}}
/* expectations */
function objective(t){const l=t.lg!=='D'?t.lg:t.d,grp=grpOf(l,t),z=Object.values(S.t).filter(x=>(x.lg===l||x.d===l)&&(!grp||grpOf(l,x)===grp)).map(x=>({x,v:isN(x)?(S.season>2026&&S.day<-30?x.pr:topOv(x)):x.pr*.6+topOv(x)*.6})).sort((a,b)=>b.v-a.v),rk=z.findIndex(y=>y.x===t)+1,n=z.length;
  const tg=clamp(Math.round(rk+(t.ow.s==='ambitious'||t.ow.s==='volcanic'?-1:t.ow.s==='reserved'?1:0)+(rk>4?1:0)),1,n-2);return{l,rank:tg,txt:tg<=2&&l==='E'?'Reach the Final Four':`Finish in the top ${tg} of the ${LG[l].n}${grp?' '+(isN(t)||l==='G'?grp+'ern Conference':l==='BLG'?grp+' district':'group '+grp):''}`}}
function welcome(){const t=me(),c=coachOf(t);inbox('Welcome to '+t.name,isN(t)?`It is early August. Free agency is still open, camp starts on ${fmtD(K.NCAMP)}. The other teams make no moves before ${fmtD(K.NROST)}. You work under the league’s collective bargaining agreement: salary cap, tax, aprons, exceptions, matching trades. ${t.ow.n} expects this: ${lc(S.obj.txt)}.`:`It is early August. Camp opens on ${fmtD(K.CAMP)}: arrange friendlies, build the practice schedule and finish the squad. Other clubs keep their squads as they are until ${fmtD(0)}, then the market opens. Your wage limit is ${eur(wageCap(t))} net a year. ${t.ow.n} expects this: ${lc(S.obj.txt)}.`,null,t.ow.n);
  if(c)inbox(`${c.n} on the squad`,`${coachStyleTxt(c)} ${coachView(t,c)}`,null,c.n)}
/* ---------- promotion and relegation where the second division is in the game ---------- */
const reserve=t=>/-2$/.test(t.sh);
function ladder(){for(const[a,b,n]of LADDER){if(!S.tb[a]||!S.tb[b])continue;const dn=table(a).filter(t=>t.lg!=='E'&&t.lg!=='U').slice(-n),Z=table(b).filter(t=>!reserve(t)),ch=S.po[b]?.champ&&T(S.po[b].champ),up=[...(ch&&!reserve(ch)?[ch]:[]),...Z.filter(t=>t!==ch)].slice(0,dn.length);if(up.length<dn.length||!dn.length)continue;
  const mean=l=>{const z=table(l);return[z.reduce((s,t)=>s+(t.bud||0),0)/z.length,z.reduce((s,t)=>s+t.pr,0)/z.length]},A=mean(a),B=mean(b);
  for(const t of up){t.d=a;const k=clamp(Math.pow(A[0]/Math.max(1,B[0]),.33),1.1,1.7);t.bud=Math.round(t.bud*k);t.pay=Math.round(t.pay*k);t.pr=clamp(t.pr+4,20,99)}for(const t of dn){t.d=b;t.bud=Math.round(t.bud*.72);t.pay=Math.round(t.pay*.72);t.pr=clamp(t.pr-4,20,99)}
  news(`${LG[a].n}: ${up.map(t=>t.sh).join(' and ')} come up from the ${LG[b].n}. ${dn.map(t=>t.sh).join(' and ')} go down.`,'big',up[0].id);for(const t of up)mv('up',{n:t.name},'',t.id,0,0,`Up to the ${LG[a].n}`);for(const t of dn)mv('up',{n:t.name},'',t.id,0,0,`Down to the ${LG[b].n}`);
  const my=me();if(up.includes(my))inbox('Promotion!',`${my.name} will play in the ${LG[a].n} next season. The budget grows with it.`,null,my.ow.n);if(dn.includes(my)){S.board=clamp(S.board-18,0,100);inbox('Relegation',`${my.name} will play in the ${LG[b].n} next season. Sponsors and the budget follow the club down.`,null,my.ow.n)}}}
/* ---------- new season ---------- */
function rollover(){
  knowSummer();
  const t=me(),l=S.obj.l,rk=table(l,grpOf(l,t)).findIndex(x=>x.id===t.id)+1,won=Object.keys(S.po).filter(k=>S.po[k].champ===t.id).map(k=>LG[k].n),ok=rk<=S.obj.rank||won.length;
  if(!S.fired){S.board=clamp(S.board+(ok?14:-16/OST[t.ow.s].pat),0,100)}
  const champs={};for(const k in S.po)if(S.po[k].champ)champs[k]=S.po[k].champ;
  S.hist.unshift({y:S.season,my:S.my,w:t.w,l:t.l,rk,lg:l,won,champs,obj:S.obj.txt,ok});
  expireAll();retireAndGrow();
  // the EuroCup winner takes the place of the weakest club without a long-term licence
  const ec=S.po.U?.champ,wild=['E-PRS','E-DUB','E-BES','E-HTA','E-RED','E-PAR','E-VIR'];if(ec&&T(ec).lg==='U'&&S.tb.E){const o=table('E').filter(x=>wild.includes(x.id)||x.id[0]!=='E').pop();if(o){const c=T(ec);c.lg='E';c.e='E';o.lg='U';o.e='U';o.conf=c.conf;c.conf='';news(`${c.name} are promoted to the EuroLeague and replace ${o.name}.`,'big')}}
  ladder();
  S.season++;S.day=K.START;for(const k in DAVG)delete DAVG[k];for(const p of Object.values(S.p)){if(p.st){p.hs=p.hs||[];for(const k in p.st)if(k!=='F'){const q=p.st[k];p.hs.unshift([S.season-2001,k,q.g,...[0,1].map(i=>+(q.b[i]/q.g).toFixed(1)),+((q.b[2]+q.b[3])/q.g).toFixed(1),+(q.b[4]/q.g).toFixed(1),+(q.b[5]/q.g).toFixed(1),+(q.b[6]/q.g).toFixed(1),+(q.b[7]/q.g).toFixed(1),q.b[9]?+(q.b[8]/q.b[9]*100).toFixed(1):0,q.b[11]?+(q.b[10]/q.b[11]*100).toFixed(1):0,q.b[13]?+(q.b[12]/q.b[13]*100).toFixed(1):0,+(q.b[11]/q.g).toFixed(1)])}p.hs=p.hs.slice(0,8);p.st=null}p.en=100;p.form=0;p.wm=0;p.lg=[]}
  for(const x of Object.values(S.t)){x.w=x.l=0;x.str=0;x.last=[];x.chem=clamp(x.chem*.8+10,30,80);for(const k in x.fam)x.fam[k]=50+(x.fam[k]-50)*.62;if(x.nx)x.nx={hc:x.nx.hc2||0,bae:x.nx.baeY||0}}
  collegeYear();for(const c of S.c){c.w=c.l=0}
  t.xpay=0;{const keep=Math.round((t.bud||5000)*.08),x=t.cash-keep;if(x>0){t.cash=keep;if(!isN(t)){t.xpay=Math.round(Math.min(t.pay*.25,x*.55/t.tax)/10)*10}S.surplus=x}}
  S.nba=capRules(S.season);mkPicks(S.season+7);schedule(DATA,true);S.obj=objective(t);S.plan={};S.scout={};S.warn=0;finReset();S.news=S.news.slice(0,40);S.inb=S.inb.filter(m=>!m.act).slice(0,20);S.cals={};
  S.spo=[];newSponsorYear();
  inbox(`${seasonN(S.season)}: a new season`,`${ok?'The owner is satisfied with last season.':'Last season fell short of the target.'} This year’s target: ${lc(S.obj.txt)}. ${isN(t)?`Free agents can be negotiated with now and signed from ${fmtD(K.MORA)}.`:`The market is open. Your wage limit is ${eur(wageCap(t))} net${t.xpay?`, including ${eur(t.xpay)} from last season’s surplus`:''}.`}`,null,t.ow.n)}
