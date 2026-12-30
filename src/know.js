/* ===== Learning the system: what a player understands, believes in and is able to do =====
   p.sk = how well he knows this club's way of playing (0-100), p.skt = the club he learned it at, p.sks = the system, p.kn = systems he knows from before */
const JOB={ // [guards and wings, big men]: the skills each part of the system asks for
 pnr:[{hnd:.35,pas:.35,iq:.3},{scr:.4,fin:.35,iq:.25}],stag:[{thr:.6,sta:.15,iq:.25},{scr:.6,iq:.4}],post:[{pas:.55,iq:.45},{pst:.6,str:.25,pas:.15}],iso:[{hnd:.4,mid:.3,spd:.3},{mid:.35,fin:.35,pst:.3}],cut:[{pas:.35,iq:.4,fin:.25},{pas:.35,iq:.4,fin:.25}],drv:[{hnd:.35,fin:.3,pas:.35},{thr:.35,fin:.4,pas:.25}],
 ...Object.fromEntries(CK.map(c=>[c,[COVG[c],COVB[c]]])),
 zone:[{iq:.5,per:.25,spd:.25},{iq:.5,int:.3,blk:.2}],press:[{spd:.5,sta:.3,stl:.2},{spd:.6,sta:.4}],stgd:[{per:.4,sta:.3,iq:.3},{spd:.4,iq:.6}],postd:[{iq:.5,str:.5},{int:.55,str:.45}],help:[{iq:.5,per:.25,spd:.25},{iq:.45,int:.35,spd:.2}],trans:[{spd:.5,sta:.2,iq:.3},{spd:.5,sta:.2,iq:.3}],reb:[{drb:.6,str:.4},{drb:.6,str:.4}],tag:[{str:.45,iq:.35,orb:.2},{str:.45,iq:.35,orb:.2}],spec:[{iq:.6,pas:.4},{iq:.6,scr:.4}]};
const JK=Object.keys(JOB),JI=JK.map(k=>JOB[k].map(w=>Object.keys(w).map(a=>[AI[a],w[a]])));
/* what an ordinary player of each position has for that job, relative to his overall (PG, SG, SF, PF, C), measured over all 7,400 players */
const JM=[[8.5,4.7,-.8,7.5,12.7],[2.5,4.1,2,8.5,12.5],[4.2,3.1,-1.4,3.1,8.8],[14.8,7.3,.2,1.1,3.3],[0,.4,-.4,1.2,-.1],[7.9,3,-1.1,-.1,-3.1],[9.1,6.3,2.9,8.8,13.8],[9.1,6.5,3,-2,-9.2],[7,5.7,2.9,-2.6,-9.7],[-4,1.2,3.8,-2.9,-11.6],[3.7,4.4,2.9,2.1,-.4],[10.9,6.5,1.3,-2.2,-8.8],[6.2,5.5,3,3.7,2.2],[3.3,3.8,2.3,7.4,9.4],[12.5,6.4,1.1,-5.3,-12.5],[1.8,3,2.9,-.7,-6.7],[-11.3,-2.3,3.7,10.7,19.1],[3.3,3.8,2.3,3.9,2.9],[9,5.4,1.7,-3,-9.6],[-13.5,-6.6,4.2,9.2,17.3],[-11.8,-3.3,4.3,9,14.4],[1.4,2.2,-.5,7.5,9.1]];
/* coverages are hard or easy in themselves: most centers cannot switch, and that is part of the point */
JK.forEach((k,j)=>{if(CK.includes(k))JM[j]=JM[j].map((v,i)=>v*.5+(i<3?2.3:-.2))});
/* raw skill for every job, kept until his attributes change */
const JW=new WeakMap();function jobSk(p){const g=traits(p),c=JW.get(p);if(c&&c.g===g)return c.v;const b=PI[p.pos]>=3?1:0,i=PI[p.pos],v=new Float32Array(JK.length);for(let j=0;j<v.length;j++){let s=0;for(const[a,w]of JI[j][b])s+=w*p.a[a];v[j]=s-JM[j][i]}JW.set(p,{g,v});return v}
/* how well his body and skills allow him to do it at the level of these team-mates, 0-99. No amount of teaching goes past this */
const canDo=(p,k,L)=>clamp(83+(jobSk(p)[JK.indexOf(k)]-L)*2.4,8,99);
/* asked for something his body cannot do: he is late every time, however well he knows it */
const tooHard=(p,c,L)=>clamp((66-canDo(p,c,L))*.0011,0,.045);
const lvlOf=t=>teamFeat(t).ov;
/* a new face starts with what he brings: his head for the game and the systems he has played before */
const newKn=(p,s)=>clamp(27+(p.a[18]-68)*.45+(p.kn&&p.kn[s]||0)*.4,10,74);
function knowOf(p,t){const s=t.tac?t.tac.sys:'pnr';if(p.skt===t.id&&p.sks===s)return p.sk;
  if(p.skt){p.kn=p.kn||{};p.kn[p.sks]=Math.round(Math.max((p.kn[p.sks]||0)*.8,p.sk));const same=p.skt===t.id;p.sk=same?Math.max(newKn(p,s),18+p.sk*.52):newKn(p,s)}else p.sk=newKn(p,s);p.skt=t.id;p.sks=s;return p.sk}
/* does he buy in: his mood, his work ethic, the room, and in your club the coach's standing */
const beliefOf=(p,t)=>clamp(60+((p.mo??60)-60)*.75+(p.ps?(p.ps.pro-60)*.22-Math.max(0,p.ps.ego-70)*.25:0)+(t.chem-60)*.25-Math.max(0,(t.tens||0)-30)*.3+(t.id===S.my?(S.cr-60)*.25:0),5,99);
/* what he puts on the floor of what he knows. A player who does not believe in it frees himself from the plan */
const execOf=(p,t)=>knowOf(p,t)*(.72+.28*Math.min(1,beliefOf(p,t)/65));
/* chemistry carries the system or tears holes in it */
const chemK=c=>clamp(1+(c-62)*.005,.78,1.12);
/* the system as this group plays it. f players, ex what each executes, fam what the team has rehearsed. Returns a value per job, like fam; lim = the ceilings */
function sysOf(f,ex,fam,chem,feud,lim){const n=f.length,o={};if(!n)return fam;let L=lvl5(f),K=0,wk=99,nb=0,ng=0,bw=0;const V=[],B_=[],W=[];for(let i=0;i<n;i++){const p=f[i],w=IQW[p.pos];K+=ex[i]*w;bw+=w;if(ex[i]<wk)wk=ex[i];V.push(jobSk(p));const b=PI[p.pos]>=3;B_.push(b);W.push(p.pos==='C'?2.2:1);if(b)nb+=W[i];else ng++}
  K=K/bw-(feud||0)*6;const q=chemK(chem);
  for(let j=0;j<JK.length;j++){const k=JK[j],c=i=>{const z=83+(V[i][j]-L)*2.4;return z<8?8:z>99?99:z};let cap=0;
    if(j<6){let m=0,s=0;for(let i=0;i<n;i++){const z=c(i);s+=z;if(z>m)m=z}cap=k==='cut'?s/n:m*.4+s/n*.6}
    else if(j<13){let a=0,b=0;for(let i=0;i<n;i++)if(B_[i])a+=c(i)*W[i];else b+=c(i);cap=nb&&ng?a/nb*.6+b/ng*.4:nb?a/nb:b/ng}
    else{let m=99,s=0;for(let i=0;i<n;i++){const z=c(i);s+=z;if(z<m)m=z}cap=s/n*.75+m*.25}
    if(lim)lim[k]=cap;
    // one lost man breaks a defense, on offense the others can cover for him
    const v=(fam[k]??50)+((j<6?K:K*.75+wk*.25)-SK0)*.5,r=40+(v-40)*q;o[k]=clamp(r>cap?cap+(r-cap)*.12:r,8,98)}
  return o}
const SK0=77;
/* the first eight, for planning */
function famT(t){const a=teamFeat(t);return a.fm||(a.fm=sysOf(a.ps.slice(0,8),a.ps.slice(0,8).map(p=>execOf(p,t)),t.fam,t.chem,0))}
/* learning. u = one normal practice; a game of 30 minutes is worth almost as much */
const learnK=(p,t)=>{const c=coachOf(t);return clamp(.55+(p.a[18]-55)*.02,.45,1.4)*(p.ps?.75+p.ps.pro/240:1)*(.55+beliefOf(p,t)*.007)*clamp(.8+((c?.ov||60)-60)*.012,.7,1.2)*(p.inj?.3:1)};
/* how far he can get: a sharp mind ends up seeing everything, others always need a reminder */
const knowMax=p=>clamp(86+(p.a[18]-68)*.55,68,98);
const learn=(p,t,u)=>{knowOf(p,t);p.sk=Math.round((p.sk+Math.max(0,knowMax(p)-p.sk)*.04*u*learnK(p,t))*100)/100};
const campEnd=t=>isN(t)?22:0;
/* other clubs, once a week. Yours learns in your own practices */
function knowWeek(){for(const t of Object.values(S.t)){if(t.id===S.my||!t.tac)continue;const D=S.day,c=campDay(t);if(D<c||D>K.DRAFT-6)continue;const u=D<campEnd(t)?5:3.2;for(const p of roster(t.id))learn(p,t,u)}}
/* the summer washes some of it away */
const knowSummer=()=>{for(const p of Object.values(S.p))if(p.skt&&p.sk>30)p.sk=30+(p.sk-30)*.84};
/* weeks until he plays without thinking about it */
const COMF=72;const weeksTo=(p,t)=>{const mine=p.tm===t.id,v=mine?knowOf(p,t):newKn(mine?p:{...p,kn:p.skt&&p.sks?{...p.kn,[p.sks]:Math.max(p.kn&&p.kn[p.sks]||0,p.sk)}:p.kn},t.tac.sys);const x=knowMax(p),c=Math.min(COMF,x-6);if(v>=c)return 0;const q=.04*learnK(p,t);let y=v,n=0;for(let d=Math.max(S.day,campDay(t));y<c&&n<40;d+=7,n++)y+=(x-y)*(1-Math.exp(-q*(d<campEnd(t)?5:3.5)));return n};
/* a career begins: nobody has published who knows which playbook, so tenure is estimated from last season */
function initKnow(P_){for(const p of P_||Object.values(S.p)){if(!p.tm||p.skt||p.x.sc)continue;const t=T(p.tm);if(!t||!t.tac)continue;if(t.id===S.my)p.kj=t.id;const l=(p.rs||[]).filter(r=>r[0]<=25).map(r=>r[1]),L=compsOf(t),nw=l.length?!l.some(k=>L.includes(k)):0;p.skt=t.id;p.sks=t.tac.sys;p.sk=clamp(68+(p.a[18]-68)*.4+(h01(p.id+'kn')-.5)*14-(nw?20:0),25,88)}}

/* ---------- your club: messages and the System page ---------- */
const knWord=v=>v>=84?'by heart':v>=COMF?'comfortable':v>=58?'getting there':v>=42?'still thinking':'lost';
const canWord=v=>v>=80?'very well':v>=64?'well enough':v>=50?'not at a high level':v>=34?'badly':'cannot do it';
const covUse=x=>[...new Set(['sh','dr','pop','ro'].map(k=>x.pr[k]))];
const topActs=x=>AKS.slice().sort((a,b)=>x.mix[b]-x.mix[a]).slice(0,3);
/* his part of the offense: the best thing he can offer among what you run */
const offCan=(p,t,L)=>{const a=topActs(t.tac);return Math.max(...a.map(k=>canDo(p,k,L)))*.5+a.reduce((s,k)=>s+canDo(p,k,L),0)/a.length*.5};
const defCan=(p,t,L)=>{let s=0,w=0;for(const k in CSW){s+=canDo(p,t.tac.pr[k],L)*CSW[k];w+=CSW[k]}return s/w};
/* the one thing that holds him back most */
function holdBack(p,t,L){const v=knowOf(p,t),b=beliefOf(p,t),o=offCan(p,t,L),d=defCan(p,t,L),c=covUse(t.tac).map(k=>[canDo(p,k,L),k]).sort((x,y)=>x[0]-y[0])[0],z=[];
  if(v<58)z.push([70-v,`New to this system. About ${weeksTo(p,t)} more weeks.`]);else if(v<COMF&&weeksTo(p,t))z.push([COMF-v,`Knows most of it. About ${weeksTo(p,t)} more week${weeksTo(p,t)>1?'s':''}.`]);
  if(b<52)z.push([(62-b)*1.1,p.mo<40?'Unhappy, so he plays his own game.':t.tens>45?'The mood in the room pulls him away from the plan.':t.id===S.my&&S.cr<45?'He does not trust the coach’s plan.':'Not convinced by the plan.']);
  if(c[0]<50)z.push([(66-c[0]),`${COV[c[1]].n}: he ${c[0]<34?'cannot do it':'can only do it badly'}. Practice will not change that.`]);
  if(o<56)z.push([62-o,`Little to offer in ${topActs(t.tac).slice(0,2).map(k=>ACT[k].toLowerCase()).join(' and ')}.`]);
  return z.sort((x,y)=>y[0]-x[0]).slice(0,2).map(x=>x[1])}
/* the five on the floor: what is rehearsed, what these players allow, what you get */
function sysRows(f,t){const L={},ex=f.map(p=>execOf(p,t)),fd=(S.fe||[]).reduce((s,z)=>s+(f.some(p=>p.id===z.a)&&f.some(p=>p.id===z.b)?z.l:0),0),e=sysOf(f,ex,t.fam,t.chem+(avgMo(t)-66)*.45+(S.cr-60)*.12,fd,L),lv=lvl5(f),keys=[...topActs(t.tac),...covUse(t.tac),'help','trans'];
  return keys.map(k=>{const w=f.map(p=>[canDo(p,k,lv),p]).filter(z=>!CK.includes(k)||PI[z[1].pos]>=3||!f.some(p=>PI[p.pos]>=3)).sort((a,b)=>a[0]-b[0])[0];return{k,n:FAMN[k],fam:t.fam[k],lim:L[k],v:e[k],w:L[k]<t.fam[k]+4&&w[0]<60?w[1]:null}})}
function systemView(ps,t){const L=lvlOf(t),f=curStart().f,mine=ps.filter(p=>p.tm===t.id).sort((a,b)=>b.ov-a.ov),R=f.length===5?sysRows(f,t):[],cell=(v,w)=>`<td data-v="${R0(v)}">${bar(v,cond(v+12))}<small class="mut">${w}</small></td>`,ch=t.chem;
  return`<section class="pn"><h2>What your starting five gets out of the system</h2><p class="mut">A team plays only as well as its players understand it, believe in it and are able to do it. The limit comes from their bodies and skills, so more practice does not move it.</p><div class="tw"><table><thead><tr><th></th><th>Rehearsed</th><th>Limit of these five</th><th>In the game</th><th></th></tr></thead><tbody>${R.map(r=>`<tr><td><b>${r.n}</b></td>${cell(r.fam,famW(r.fam))}${cell(r.lim,R0(r.lim))}${cell(r.v,famW(r.v))}<td class="wrap">${r.w?`<span class="warn">${esc(r.w.l)} is the limit here.</span>`:r.v<r.fam-9?'<span class="mut">New or unconvinced players hold it back.</span>':''}</td></tr>`).join('')}</tbody></table></div>
  <p class="mt">Chemistry ${ch>=72?'<b class="good">helps</b>: they cover for each other and the system runs better than it was rehearsed.':ch>=54?'is normal and does not change much.':'<b class="bad">hurts</b>: players do not trust each other, so even what they know breaks down.'}${(S.fe||[]).length?' Two players who do not talk to each other make it worse when both are on the floor.':''}</p></section>
  <section class="pn mt"><h2>Player by player</h2><div class="tw"><table class="srt"><thead><tr><th data-s>Player</th><th data-s>Pos</th><th data-s title="Practice, games, IQ and a good coach">Understands</th><th data-s title="Mood, work ethic, the room and the coach’s standing">Believes</th><th data-s title="His skills for what you run most">Can do: offense</th><th data-s title="His skills for your coverages">Can do: defense</th><th>What holds him back</th></tr></thead><tbody>${mine.map(p=>{const v=knowOf(p,t),b=beliefOf(p,t),o=offCan(p,t,L),d=defCan(p,t,L);return`<tr><td>${pl(p)} <span class="mut">${p.ov}</span></td><td data-v="${PI[p.pos]}">${p.pos}</td>${cell(v,knWord(v))}${cell(b,b>=66?'all in':b>=52?'goes along':'doubts')}${cell(o,canWord(o))}${cell(d,canWord(d))}<td class="wrap">${holdBack(p,t,L).join(' ')||'<span class="mut">Nothing.</span>'}</td></tr>`}).join('')}</tbody></table></div><p class="mut">A new player learns fastest with minutes, team practice and “Learning the system” under Individual work. Changing your system sends everyone back.</p></section>`}
/* on another club's player: how long he would need, and what he could never do for you */
function learnTxt(p){const t=me();if(p.x.sc)return'';const L=lvlOf(t),w=weeksTo(p,t),mine=p.tm===t.id,bad=covUse(t.tac).filter(k=>canDo(p,k,L)<50),kn=!mine&&p.sks===t.tac.sys&&p.skt;return`<h3 class="mt">In your team</h3><p>${mine?w?`Still learning the system. About <b>${w} more week${w>1?'s':''}</b> until he is comfortable.`:'Comfortable in your system.':`${kn?`He plays ${SYS[t.tac.sys].n.toLowerCase()} already, which helps. `:''}He would need about <b>${w} week${w===1?'':'s'}</b> to feel comfortable in your system.`}</p>${bad.length?`<p class="bad">${bad.map(k=>COV[k].n).join(', ')}: he does not have the skills for it, however well he learns it.</p>`:''}`}
function knowDay(){const t=me();for(const p of roster(t.id)){if(p.lo&&p.tm!==t.id)continue;const v=knowOf(p,t);
  if(p.kf===undefined)p.kf=v>=60?0:1;
  if(p.kj!==t.id){p.kj=t.id;if(v<60&&S.day>=campDay(t)-1&&S.day<K.DRAFT-20){p.kf=1;const w=weeksTo(p,t),h=holdBack(p,t,lvlOf(t)).find(x=>x.includes('Practice will not'));inbox(`${p.l} has to learn your system`,`Expect about ${w} week${w>1?'s':''} before ${pn(p)} is comfortable. Until then he will miss reads and rotations. ${h||''}`,{t:'player',id:p.id},coachOf(t)?.n)}}
  if(p.kf===1&&!weeksTo(p,t)){p.kf=0;if(S.day>=campDay(t))inbox(`${p.l} is comfortable in the system`,`${pn(p)} no longer has to think about where to be.`,{t:'player',id:p.id},coachOf(t)?.n)}}}
