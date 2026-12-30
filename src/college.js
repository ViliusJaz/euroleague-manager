/* ===== College basketball: four years, uneven growth, then the draft or the open market ===== */
const isCol=p=>!!(p.x.sc&&p.x.cy),CY=['','Freshman','Sophomore','Junior','Senior'];
const COLEND=193,WITHD=240; // season over and declarations; withdrawal deadline
const prosScore=p=>p.pot*.62+p.ov*.3+(p.x.bb||0)-(p.x.cy===4?.9:0);
const draftable=()=>Object.values(S.p).filter(p=>!p.dr&&!p.und&&(isCol(p)||(!(p.x.xp>0)&&!p.rs.concat(p.hs||[]).some(r=>r[1]==='N'||r[1]==='G')&&p.tm&&isEU(T(p.tm))&&(p.x.bd||p.pot>=78)&&age(p)>=18&&ageAt(p,Date.UTC(S.season+1,11,31))<23)));
function initCollege(){for(const p of Object.values(S.p))if(p.x.sc&&p.x.cl){p.x.cy=Math.max(1,CY.indexOf(p.x.cl));delete p.x.cl}
  S.cls=Object.values(S.p).filter(p=>p.x.bd).sort((a,b)=>a.x.bd-b.x.bd).map(p=>p.id);
  // keep the real boards as the starting point, performance moves it from there
  const L=S.cls.map(P),sc=L.map(prosScore).sort((a,b)=>b-a);L.forEach((p,i)=>p.x.bb=sc[i]-prosScore(p));const lo=sc[sc.length-1]||70;for(const p of draftable())if(!p.x.bd)p.x.bb=Math.min(0,lo-.4-prosScore(p));
  for(const p of Object.values(S.p))if(age(p)<=27)rollYear(p)}
function mockDraft(first){const L=draftable().sort((a,b)=>prosScore(b)-prosScore(a));if(!first)for(const p of L)if(p.x.bb)p.x.bb*=.72;L.sort((a,b)=>prosScore(b)-prosScore(a));L.forEach((p,i)=>{p.x.bp=p.x.bd||0;if(i<100)p.x.bd=i+1;else delete p.x.bd});S.cls=L.slice(0,100).map(p=>p.id);
  if(!first&&S.day>20){const up=L.slice(0,45).filter(p=>!p.x.bp||p.x.bp-p.x.bd>=14).sort((a,b)=>(b.x.bp||110)-b.x.bd-(a.x.bp||110)+a.x.bd)[0];if(up)news(`Draft boards: ${pn(up)} (${up.x.sc||T(up.tm).sh}) climbs to #${up.x.bd}${up.x.bp?` from #${up.x.bp}`:', he was not on any board before'}.`,'tr')}}
/* a college line that follows how good he has become */
function colLine(p){const y=S.season-2000,r=p.rs[0],g=S.day<36?0:Math.min(34,Math.round((S.day-36)/4.6));if(g<3)return;if(r&&r[0]===y&&r[1]==='C'){if(S.season===2026&&!r.sim&&g<=r[2]){return}}
  const old=r&&r[1]==='C'?r:null,k=old?1+clamp((p.ov-(p.x.lo??p.ov))*.045,-.35,.8):1,mn=old?clamp(old[3]*(1+(k-1)*.35),8,36):clamp(10+(p.ov-56)*1.6,6,33),q=mn/40,A=p.a,v=old?[old[4]*k,old[5]*(1+(k-1)*.6),old[6]*(1+(k-1)*.7),old[7],old[8],old[9],old[10]+(k-1)*8,old[11]+(k-1)*6,old[12]+(k-1)*4,old[13]*(1+(k-1)*.4)]:[q*(4+p.u*.85+(p.ov-60)*.45),q*(1+(A[8]+A[9]-90)*.13),q*Math.max(.6,(A[6]-45)*.16),q*A[10]*.021,q*Math.max(.1,(A[11]-48)*.05),q*(1.2+p.u*.1),44+(A[0]-60)*.5,p.t3>.05?25+(A[3]-55)*.45:0,A[4]*.92,q*p.u*p.t3];
  const f=x=>Math.round(Math.max(0,x)*10)/10,n=[y,'C',g,f(mn),f(v[0]),f(v[1]),f(v[2]),f(v[3]),f(v[4]),f(v[5]),f(clamp(v[6],0,76)),f(clamp(v[7],0,50)),f(clamp(v[8],0,95)),f(v[9])];if(r&&r[0]===y&&r[1]==='C'){p.rs[0]=n}else p.rs.unshift(n);p.x.lo=p.ov}
function leaveCollege(p){p.x.last=p.x.sc;delete p.x.sc;delete p.x.cy;delete p.x.bd;delete p.x.bb;p.x.xp=0;p.und=S.season;p.rt='';p.sal=0;p.un=0;p.ad=EURO.has(p.ct)?.9:.66}
function collegeDay(){const D=S.day;if(D>=40&&D<=190&&(D-40)%30===0){for(const p of Object.values(S.p))if(isCol(p))colLine(p);mockDraft()}
  if(D===COLEND){for(const p of Object.values(S.p))if(isCol(p))colLine(p);mockDraft();const back=[],free=[];
    for(const p of Object.values(S.p).filter(isCol)){const k=p.x.bd||999;if(p.x.cy>=4){if(k>100){leaveCollege(p);free.push(p)}continue}const q=k<=14?.97:k<=30?.88:k<=45?.62:k<=60?.42:k<=80?.2:.04;p.x.dc=rnd()<q?1:0;if(!p.x.dc){if(k<=40)back.push(p);delete p.x.bd}}
    for(const p of draftable())if(!isCol(p)&&p.x.bd&&age(p)<21&&p.x.bd>45&&rnd()<.7)delete p.x.bd;rankBoard();
    if(back.length)news(`${back.sort((a,b)=>b.pot-a.pot).slice(0,3).map(p=>`${pn(p)} (${p.x.sc})`).join(', ')} will stay in college another year.`,'big');
    free.sort((a,b)=>b.ov-a.ov);inbox('College season is over',`${free.length} seniors have used their four years and are not on the draft boards. They are free agents. The best of them: ${free.slice(0,5).map(p=>`${pn(p)} (${p.pos}, ${p.ov}, ${p.x.last})`).join(', ')}. ${S.cls.length} players are in the draft.`,{t:'market',s:'college',x:D+25},'Scouting')}
  if([5,10,16,24].includes(D-K.DRAFT))abroad();
  if(D===WITHD){let n=0;for(const p of S.cls.map(P).reverse())if(S.cls.length-n>68&&p&&isCol(p)&&p.x.cy<4&&p.x.bd>55&&rnd()<.62){delete p.x.bd;p.x.dc=0;n++}rankBoard();if(n)news(`${n} underclassmen withdraw from the draft and go back to school.`,'tr')}}
function rankBoard(){const L=Object.values(S.p).filter(p=>p.x.bd&&!p.dr&&(!isCol(p)||p.x.cy>=4||p.x.dc)).sort((a,b)=>a.x.bd-b.x.bd);L.forEach((p,i)=>p.x.bd=i+1);S.cls=L.map(p=>p.id)}
/* the night after the draft: NBA teams, then the G League. Everybody else is on the open market */
function udfa(){const L=Object.values(S.p).filter(p=>p.und===S.season&&!p.tm).sort((a,b)=>b.ov*.45+b.pot*.55-a.ov*.45-a.pot*.55),T1=shuffle(Object.values(S.t).filter(t=>isN(t)&&(t.id!==S.my||S.autoGM))),got=[];
  for(const t of T1){if(!L.length||rnd()<.22)continue;if(nbaTW(t).filter(p=>p.un>S.season+1).length>=2)continue;const c=L.slice(0,9).sort((a,b)=>squadNeed(t,b)-squadNeed(t,a)+(b.pot-a.pot)*.05)[0];L.splice(L.indexOf(c),1);signNBA(c,t,EURK(680*C_().g),1,'tw');got.push(c)}
  for(const t of shuffle(Object.values(S.t).filter(isG)).slice(0,16)){const c=L.splice(Math.floor(rnd()*Math.min(12,L.length)),1)[0];if(!c)break;move(c,t.id);c.sal=38;c.un=S.season+2}
  if(got.length)news(`${got.length} undrafted players sign two-way deals, among them ${got.slice(0,3).map(p=>`${pn(p)} (${T(p.tm).sh})`).join(', ')}.`,'big')}
/* then Europe, Australia and Japan call the rest */
function abroad(){const L=Object.values(S.p).filter(p=>p.und===S.season&&!p.tm&&!p.x.sc).sort((a,b)=>b.ov-a.ov).slice(0,45),C=shuffle(Object.values(S.t).filter(t=>isEU(t)&&t.lg!=='E'&&t.id!==S.my)),got=[];for(const t of C){if(got.length>=15)break;const q=roster(t.id).filter(p=>p.un>S.season+1);if(q.length>=11)continue;const top=topOv(t),c=L.find(p=>!p.tm&&p.ov>=top-9&&p.ov<=top+3&&!impFull(t,p)&&localNeed(t,p)>-9&&fitPct(p,t.tac)>=45&&askEU(p,t)<Math.max(25,t.pay*.14)&&q.filter(z=>z.pos===p.pos).length<3);if(!c)continue;joinEU(c,t,askEU(c,t),rnd()<.5?1:2,{});got.push(c)}
  if(got.length)news(`From college to a first job abroad: ${got.slice(0,4).map(p=>`${pn(p)} (${T(p.tm).sh})`).join(', ')}${got.length>4?` and ${got.length-4} more`:''}.`,'tr')}
const SCHOOLS=()=>{if(SCHOOLS.c)return SCHOOLS.c;const m={};for(const a of DATA.players){const s=a[19].sc;if(s&&a[19].cl)m[s]=(m[s]||0)+1}return SCHOOLS.c=Object.entries(m).flatMap(([s,n])=>Array(Math.min(6,n)).fill(s))};
function collegeYear(){let tr=[];for(const p of Object.values(S.p)){if(isCol(p)){if(++p.x.cy>4){leaveCollege(p);p.und=S.season;continue}delete p.x.dc;if(rnd()<.24){const o=p.x.sc,n=pick(SCHOOLS());if(n!==o){p.x.sc=n;if(p.ov>=68)tr.push(`${pn(p)} (${o} to ${n})`)}}}if(age(p)<=27)rollYear(p);else{delete p.gr;delete p.lp;p.o0=p.ov}}
  if(tr.length)news(`Transfer portal: ${tr.slice(0,4).join(', ')}.`,'tr');
  const n=clamp((S.season>=2027?320:430)-Object.values(S.p).filter(isCol).length,45,190);for(let i=1;i<=n;i++){const intl=rnd()<.15,ov_=Math.round(clamp(76-3.9*Math.log(i)+gauss()*1.7,50,80)),p=mkFic(intl?pick(['FRA','SRB','ESP','LTU','GER','SLO','GRE','AUS','CAN','LAT']):'USA',pick(POS),ov_,0,ri(18,19));p.pot=clamp(Math.round(ov_+3+Math.pow(rnd(),1.7)*17+(i<16?4:0)),ov_+1,97);p.x.sc=pick(SCHOOLS());p.x.cy=1;p.ad=.66;rollYear(p)}
  mockDraft(1)}
/* older saves: bring in the new clubs, college players and settings without touching the career */
function migrate(){if(S.v3)return false;const mv=new Set(Object.keys(S.t));S.rots=[];S.rsel='auto';if(!S.autoRot&&S.rot){S.rots=[{id:'r1',n:'My rotation',start:S.rot.start,mins:S.rot.mins,bk:{},cl:'best',use:''}];S.rsel='r1'}delete S.rot;delete S.autoRot;
  for(const t of Object.values(S.t)){t.tac.lm=t.id===S.my?'pos':'play';t.tac.lp={};t.tac.ftr='';const d=DATA.teams.find(x=>x.id===t.id);if(d&&t.id!==S.my&&d.msrc!==t.msrc){const k=d.pay/(t.pay||d.pay);t.bud=d.bud;t.pay=d.pay;t.msrc=d.msrc;for(const p of roster(t.id))p.sal=Math.max(8,Math.round(p.sal*k))}}
  if(S.season===2026)for(const d of DATA.players){const p=S.p[d[0]];if(p&&p.tm&&p.tm!==S.my&&p.tm!=='E-ZAL'&&T(p.tm).d==='LKL'&&p.tm===d[8]&&p.ov!==d[10]){p.ov=d[10];delete p.of;p.pot=Math.max(p.ov,d[11]);p.a=d[12].slice();p.gt=p.nr=null}}
  const names=new Set(Object.values(S.p).map(p=>pn(p)+p.b.slice(0,4)));addWorld(DATA,t=>!mv.has(t.id),a=>!S.p[a[0]]&&!names.has((a[1]+' '+a[2]).trim()+a[3].slice(0,4))&&(mv.has(a[8])?false:a[8]?true:S.season===2026&&S.day<K.DRAFT&&!!a[19].cl));
  for(const p of Object.values(S.p))if(p.x.sc&&!p.x.cy)p.x.cy=p.x.cl?Math.max(1,CY.indexOf(p.x.cl)):1;for(const p of Object.values(S.p)){delete p.x.cl;if(age(p)<=27&&p.gr===undefined)rollYear(p)}
  if(S.season>2026||S.day>=K.DRAFT){const k=S.day;if(!Object.values(S.p).some(isCol)||S.season>2026)collegeFill()}else mockDraft(1);
  for(const l of['NBL','BLG'])domSched(l,S.day);for(const g of S.sched)if(g.lg==='NBL'||g.lg==='BLG')for(const x of[g.h,g.a])tbl(g.lg,x);
  S.v3=1;inbox('What is new',`Australia and Japan have joined the world, college players now develop on their own, and you can plan for single opponents, save rotations and give every player his own instructions. Your career continues where it was.${S.rsel==='r1'?' Your old rotation is saved as “My rotation”.':''}`);return true}
function collegeFill(){for(let i=1;i<=360;i++){const cy=1+i%4,ov_=Math.round(clamp(75-3.1*Math.log(i)+gauss()*2,52,79)),p=mkFic('USA',pick(POS),ov_,0,18+cy);p.pot=clamp(ov_+2+Math.round(Math.pow(rnd(),1.7)*(16-cy*2)),ov_,96);p.x.sc=pick(SCHOOLS());p.x.cy=cy;p.ad=.66;rollYear(p)}mockDraft(1)}
