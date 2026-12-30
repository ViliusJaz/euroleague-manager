'use strict';
/* ===== Match engine: every possession is an action against a coverage ===== */
const AK=['fin','pst','mid','thr','ft','hnd','pas','scr','orb','drb','stl','blk','per','int','spd','vrt','str','sta','iq'];
const AN={fin:'Finishing',pst:'Post game',mid:'Mid-range',thr:'Three-point',ft:'Free throw',hnd:'Ball handling',pas:'Passing',scr:'Screening',orb:'Offensive rebounding',drb:'Defensive rebounding',stl:'Steals',blk:'Shot blocking',per:'Perimeter defense',int:'Interior defense',spd:'Speed and mobility',vrt:'Vertical',str:'Strength',sta:'Stamina',iq:'Basketball IQ'};
const AI={};AK.forEach((k,i)=>AI[k]=i);
const POS=['PG','SG','SF','PF','C'],PI={PG:0,SG:1,SF:2,PF:3,C:4};
/* how much a position lives off its reading of the game */
const IQW={PG:1.5,SG:.6,SF:.9,PF:1,C:1.35};
const clamp=(x,a,b)=>x<a?a:x>b?b:x;
let RNG=Math.random;const rnd=()=>RNG();const ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));const pick=a=>a[Math.floor(rnd()*a.length)];
const gauss=()=>{let s=0;for(let i=0;i<6;i++)s+=rnd();return (s-3)*1.41};
const choose=(w,sum)=>{let t=sum;if(t===undefined){t=0;for(let i=0;i<w.length;i++)t+=w[i]}let r=rnd()*t;for(let i=0;i<w.length;i++){r-=w[i];if(r<=0)return i}return w.length-1};
const B={min:0,pts:1,orb:2,drb:3,ast:4,stl:5,blk:6,tov:7,m2:8,a2:9,m3:10,a3:11,fm:12,fa:13,pf:14,pm:15},BN=16;
/* ---------- offense vocabulary ---------- */
const ACT={pnr:'Pick and roll',stag:'Staggers and pindowns',post:'Post-ups',iso:'Isolations',cut:'Cuts and handoffs',drv:'Drive and kick'};
const AKS=Object.keys(ACT);
const SYS={
 pnr:{n:'Spread pick and roll',d:'Everything starts with a high ball screen. Needs a guard who reads the game, a screener who can roll or pop, and shooters in the corners.',mix:[55,10,6,9,7,13],tempo:50,three:52},
 motion:{n:'Motion offense',d:'Constant cutting and handoffs, the ball never stops. Needs high IQ and passing at every position. Slow to learn, hard to guard.',mix:[25,18,7,4,32,14],tempo:52,three:54},
 stagger:{n:'Stagger and pindown sets',d:'Shooters run off staggered screens all game. Needs a real movement shooter and big men who screen well.',mix:[25,42,6,6,10,11],tempo:46,three:62},
 post:{n:'Inside-out post game',d:'Feed a dominant big and play off the double team. Needs a post scorer and spacing around him. Slower tempo.',mix:[25,12,37,5,9,12],tempo:38,three:40},
 rungun:{n:'Run and gun',d:'Push after every stop and shoot early. Needs legs, depth and shooters. Costs energy.',mix:[33,12,4,10,13,28],tempo:84,three:62},
 princeton:{n:'High-post offense',d:'Runs through a passing big at the elbow with backdoor cuts. Needs a big who passes and smart wings.',mix:[15,18,12,2,42,11],tempo:36,three:52},
 star:{n:'Heliocentric',d:'One star makes every decision. Works as well as that star does.',mix:[40,9,7,30,4,10],tempo:46,three:50},
 drive:{n:'Dribble drive',d:'Attack gaps, collapse the defense, kick out. Needs quick guards and shooters, no ball stoppers inside.',mix:[27,7,4,12,11,39],tempo:62,three:56}};
/* ---------- defense vocabulary ---------- */
const COV={
 drop:{n:'Drop',d:'Big stays back and protects the rim. Gives up pull-up jumpers. The right choice for slow, big centers.'},
 step:{n:'Step out',d:'Big shows flat at the level of the screen, then recovers. Balanced, needs a big who can move.'},
 hedge:{n:'Hedge and plug',d:'Big jumps out hard, a third defender plugs the roll until he is back. Needs a quick, smart big and weak-side helpers with good IQ.'},
 switch:{n:'Switch',d:'Swap assignments. Kills the advantage of the screen but creates mismatches. Every player involved must guard the perimeter.'},
 ice:{n:'Ice',d:'Force the ball to the sideline, away from the screen. Needs communication and IQ.'},
 blitz:{n:'Blitz',d:'Double the ball. Forces turnovers and gets the ball out of a star’s hands, leaves four against three behind it.'},
 under:{n:'Go under',d:'The guard ducks under the screen. Fine against non-shooters, suicidal against shooters.'}};
const CK=Object.keys(COV);
const SIT={sh:'Ball handler is a pull-up shooter',dr:'Ball handler is a driver, not a shooter',pop:'Screener can pop for three',ro:'Screener is a dominant roller',late:'Late clock'};
const STG={chase:['Chase over','Lock and trail the shooter around every screen. Needs stamina and speed.'],switch:['Switch','Trade assignments on off-ball screens. Needs versatile defenders.'],top:['Top-lock','Deny the screen completely. Takes the three away, opens the backdoor cut.'],gap:['Shoot the gap','Duck under the screens. Saves energy, gives up threes.']};
const PSD={single:['One on one','Trust the big man.'],dbl:['Double from the baseline','Forces the pass. Opens threes on the weak side.'],front:['Front the post','Deny the entry pass. Needs IQ and weak-side help.']};
const CLO={hard:['Run him off the line','Fewer open threes, more drives and fouls.'],bal:['Balanced','High hands, contain the drive.'],short:['Short closeout','Contain the drive, live with threes.']};
/* offensive glass: [name, text, o-reb after a two, after a three, extra fast breaks allowed] */
const ORB={
 tag:['Tag up','All five push their man under the rim from behind and stay attached. Long rebounds off threes come to you, and nobody is running free if you lose the ball. Has to be trained, needs strength and IQ.',.012,.052,-.012],
 big:['Center only','The five fights for it, four get back.',0,-.008,-.01],
 two:['Two bigs crash','Both big men go, three guards retreat.',.04,.026,.07],
 corner:['Corner crash','The corner players fly in from behind on every three.',.012,.05,.1],
 back:['Everybody back','No offensive rebounds, no fast breaks.',-.062,-.07,-.055]};
const TRD={stop:['Stop the ball first','The nearest man meets the ball early. Slows guards, leaves the corners.'],paint:['Load the paint','Sprint to the rim, close out later. Takes lobs and layups away, gives up trailing threes.'],match:['Match up early','Everyone finds a shooter. Takes threes away, the ball can get to the rim.'],press:['Harass the outlet','Pressure the rebounder. Great against bad ball handlers, dangerous when beaten.']};
const GRAB={guard:['Always outlet to the guard','Slower, safe.'],good:['Good handlers push it themselves','Anyone with a real handle goes, the rest outlet.'],all:['Whoever rebounds goes','Fastest, and a disaster when a center dribbles.']};
const LANE={ball:'Takes the ball',corner:'Runs to the corner',wing:'Runs the wing',rim:'Sprints to the rim for the lob',trail:'Trails for the three or the drag screen'};
/* how good a player is catching on the short roll: decide, pass, finish in traffic */
const srA=a=>a[6]*.38+a[18]*.3+a[0]*.2+a[2]*.06+a[14]*.06,shortRoll=p=>Math.round(srA(p.a));
/* ---------- roles ---------- */
const ROLE={
 prim:{n:'Primary creator',d:'Runs the pick and roll and makes the decisions.',w:{hnd:.28,pas:.26,iq:.2,fin:.1,mid:.08,thr:.08},use:1.22,m:{pnr:2.2,stag:.4,post:.4,iso:1.5,cut:.6,drv:1.6}},
 sec:{n:'Secondary creator',d:'Attacks a moved defense, second ball handler.',w:{hnd:.22,pas:.16,thr:.18,fin:.16,mid:.12,iq:.16},use:1.08,m:{pnr:1.25,stag:1,post:.6,iso:1.2,cut:.9,drv:1.5}},
 stag:{n:'Movement shooter',d:'Runs off staggers and pindowns all night.',w:{thr:.5,sta:.14,spd:.1,mid:.08,ft:.08,iq:.1},use:1.05,m:{pnr:.45,stag:2.5,post:.3,iso:.4,cut:1.3,drv:.7}},
 spot:{n:'Spot-up shooter',d:'Holds the corner, spaces the floor, shoots when open.',w:{thr:.6,iq:.18,per:.12,ft:.1},use:.84,m:{pnr:.3,stag:1.1,post:.3,iso:.25,cut:.9,drv:.6}},
 slash:{n:'Slasher',d:'Attacks closeouts and cuts to the rim.',w:{fin:.32,spd:.22,vrt:.18,hnd:.18,iq:.1},use:1,m:{pnr:.8,stag:.5,post:.7,iso:1.1,cut:1.8,drv:1.9}},
 iso:{n:'Isolation scorer',d:'Gets the ball when the play breaks down.',w:{mid:.24,fin:.22,hnd:.22,thr:.2,str:.06,iq:.06},use:1.25,m:{pnr:1.2,stag:.7,post:1,iso:3.4,cut:.5,drv:1.4}},
 roll:{n:'Screen, roll and protect the rim',d:'Sets the screen, dives hard, guards the paint.',w:{fin:.24,scr:.22,vrt:.18,int:.18,orb:.1,iq:.08},use:.98,m:{pnr:.2,stag:.1,post:.7,iso:.2,cut:1.3,drv:.2},s:2,pop:-.5},
 pop:{n:'Pick and pop big',d:'Screens and steps out to the three-point line.',w:{thr:.48,scr:.2,iq:.16,drb:.16},use:1.02,m:{pnr:.2,stag:.8,post:.7,iso:.4,cut:.8,drv:.4},s:1.6,pop:.35},
 post:{n:'Post scorer',d:'Seals deep and scores with his back to the basket.',w:{pst:.44,str:.2,fin:.16,pas:.08,orb:.12},use:1.16,m:{pnr:.2,stag:.1,post:3.6,iso:.5,cut:.6,drv:.2},s:1.1},
 hub:{n:'High-post hub',d:'Passes from the elbow and the short roll.',w:{pas:.36,iq:.26,scr:.16,mid:.12,thr:.1},use:1,m:{pnr:.4,stag:.2,post:1.3,iso:.5,cut:2.2,drv:.4},s:1.3},
 glue:{n:'Connector',d:'Defends, moves the ball, does the dirty work.',w:{iq:.28,per:.26,drb:.14,stl:.12,sta:.1,str:.1},use:.72,m:{pnr:.5,stag:.6,post:.6,iso:.3,cut:1.2,drv:.7}},
 td:{n:'Three-and-D wing',d:'Guards the best scorer and makes the open three. Never dribbles more than twice.',w:{thr:.34,per:.34,iq:.14,spd:.1,sta:.08},use:.8,m:{pnr:.25,stag:1.1,post:.3,iso:.2,cut:1.05,drv:.6}},
 pfw:{n:'Point forward',d:'Brings the ball up and starts the offense from the wing or the elbow.',w:{pas:.3,hnd:.22,iq:.2,fin:.16,thr:.12},use:1.1,m:{pnr:1.5,stag:.5,post:.9,iso:1.1,cut:1.1,drv:1.5}},
 lob:{n:'Vertical spacer',d:'Lives above the rim: dives, dunker spot, put-backs. No post touches.',w:{vrt:.34,fin:.28,spd:.14,orb:.12,scr:.12},use:.84,m:{pnr:.1,stag:.1,post:.15,iso:.1,cut:1.6,drv:.1},s:1.8,pop:-.8},
 srp:{n:'Short-roll playmaker',d:'Catches at the free-throw line and reads four against three. The answer to hedges and blitzes.',w:{pas:.3,iq:.26,fin:.2,scr:.16,mid:.08},use:.98,m:{pnr:.3,stag:.2,post:.7,iso:.3,cut:1.7,drv:.3},s:2,pop:-.2},
 mgr:{x:1,n:'Game manager',d:'Values every possession, gets the team into its sets, shoots last.',w:{iq:.34,pas:.34,hnd:.22,ft:.1},use:.76,m:{pnr:1.7,stag:.4,post:.2,iso:.4,cut:.6,drv:.9}},
 spark:{x:1,n:'Instant offense',d:'Comes in to score. The ball stops with him, for better and worse.',w:{thr:.28,mid:.22,hnd:.24,fin:.16,ft:.1},use:1.34,m:{pnr:1.6,stag:1.2,post:.5,iso:2.6,cut:.5,drv:1.6}},
 cutr:{x:1,n:'Cutter',d:'Never stands still without the ball. Lives off backdoors and handoffs.',w:{fin:.34,iq:.26,vrt:.16,spd:.14,orb:.1},use:.88,m:{pnr:.2,stag:.6,post:.4,iso:.3,cut:2.8,drv:.9}},
 enf:{x:1,n:'Enforcer',d:'Screens, bodies, rebounds, hard fouls. Not a scoring option.',w:{str:.3,int:.26,drb:.2,scr:.16,orb:.08},use:.58,m:{pnr:.1,stag:.1,post:.6,iso:.1,cut:.8,drv:.1},s:1.8,pop:-.5}};
/* the instruction sheet: [name, options {key:[label, consequence]}]. The first option is the default */
const INS={
 th:['Threes',{'':['Takes what the offense gives',''],free:['Any time, any place','More threes, including bad ones. Only for real shooters.'],open:['Only when wide open','Fewer, better threes. Defenders will help off him.']}],
 dec:['With the ball',{'':['Reads it himself',''],kick:['Look for the pass first','More kick-outs and lobs, fewer own shots.'],fin:['Go and finish','Fewer passes out of drives and pick and rolls.']}],
 sp:['Without the ball',{'':['Follows the system',''],corner:['Stay in the corner','Holds his man there. Good with a jumper, useless without one.'],dunk:['Dunker spot','Offensive boards and dump-offs, but his man stands at the rim.'],cut:['Keep cutting','More backdoors, costs energy.']}],
 rl:['After the screen',{'':['Reads it',''],roll:['Roll hard to the rim','Rim pressure, no pops.'],short:['Stop on the short roll','Catches at the line and decides. Needs passing and IQ.'],pop:['Pop to the line','Only works if they respect his three.'],slip:['Slip the screen','Beats switches, hedges and blitzes. Weak against drop.']}],
 pu:['Post-ups',{'':['Within the system',''],mis:['Only against smaller men','Ignores the post until there is a mismatch, then goes there.'],no:['Never','Keeps the paint open.']}],
 gl:['Offensive glass',{'':['Team rule',''],crash:['Always crash','More second chances, more fast breaks against you.'],back:['Always get back','The opposite.']}],
 bp:['On-ball defense',{'':['Normal pressure',''],full:['Pick up full court','Steals and slow starts, but fouls, tired legs, and good handlers go past.'],sag:['Sag off','Keeps the ball in front, gives up the jumper.']}],
 gm:['Hands and gambles',{'':['Normal',''],gam:['Hunt steals','More steals, more fouls, more open men behind him.'],safe:['Stay solid','Few fouls, few steals.']}],
 lk:['When a shot goes up',{'':['Normal',''],box:['Box out first','Fewer second chances for them, slower breaks.'],leak:['Leak out','Easy baskets if you get the rebound. You get it less often.']}]};
const INSD=new Set(['bp','gm','lk']);
/* a plan for one opponent, for one game */
const VSO={
 hc:['When he handles the pick and roll',{'':'Team rules'}],sc:['When he sets the screen',{'':'Team rules'}],
 clo:['His jump shot',{'':'Team rules',hard:'Run him off the line',short:'Short closeout',leave:'Dare him to shoot'}],
 drv:['His drives',{'':'Team rules',wall:'Show him bodies, help early',weak:'Push him to his weak hand',home:'No help, stay on the shooters'}],
 post:['His post-ups',{'':'Team rules',single:'One on one',dbl:'Double him',front:'Front him'}],
 deny:['The ball',{'':'Let him catch it',deny:'Deny him the ball',let:'Let him play, stop the others'}],
 phys:['Contact',{'':'Normal',phys:'Be physical with him'}],
 atk:['When you attack',{'':'No special plan',pnr:'Put him in every pick and roll',iso:'Go at him one on one',post:'Post him up',foul:'Drive at him, draw fouls',space:'Pull him away from the rim',avoid:'Stay away from him'}]};
const VSMAX=4;
/* does the order suit the man? -1 (plays into his hands) to 1 (takes his game away). a: attributes, p: player */
const VSK=.013,IK=q=>q>0?.0075*(1-Math.exp(-q/4)):q*.0021; // good details add up slowly, bad ones do not stop

const q1=x=>clamp(x,-1,1);
function vsFit(p,k,v,a=p.a){const big=PI[p.pos]>=3,sh=a[3],load=clamp((p.u-13)/6,-.6,1),drv=a[0]*.5+a[14]*.3+a[15]*.2;
  if(k==='clo')return v==='hard'?q1((sh-77)/9*Math.min(1,p.t3/.38)-(drv>80?.3:0)):v==='leave'?(p.t3<.06?.15:q1((71-sh)/8)):0;
  if(k==='drv')return v==='wall'?q1((drv-(big?77:73))/8-(a[6]-75)/11):v==='weak'?(big?-.2:q1((79-a[5])/9+(drv-76)/16)):v==='home'?q1((a[6]-75)/9-(drv-74)/9):0;
  if(k==='post'){const m=p.pos==='PG'?.15:PI[p.pos]<3?.35:1;return m*(v==='dbl'?q1((a[1]-76)/8-(a[6]-66)/10):v==='front'?q1((a[1]-75)/9-(a[15]-74)/14):v==='single'?q1((72-a[1])/10)*.5:0)}
  if(k==='deny')return v==='deny'?q1(load*.8+(p.ov-74)/12):v==='let'?q1((72-p.ov)/6-(a[0]*.4+sh*.3+a[6]*.3-75)/12):0;
  if(k==='phys')return v?q1((73-a[4])/10+(66-a[16])/14):0;
  if(k==='hc')return big?0:v==='under'?q1((71-(sh*.7+a[2]*.3))/7):v==='drop'?q1((73-(sh*.5+a[2]*.5))/9):v==='blitz'?q1(load*.7-(a[6]-75)/9):v==='hedge'?q1((76-a[5])/9):v==='switch'?q1((sh-80)/12-(a[14]-74)/12):v==='ice'?q1((drv-74)/12-(a[2]-74)/14):0;
  if(k==='sc')return !big?0:v==='drop'||v==='ice'?q1(((p.t3>.2?62:76)-sh)/14):v==='switch'?q1((74-(a[1]*.6+a[16]*.4))/9):v==='hedge'||v==='blitz'?q1((69-srA(a))/9):v==='under'?0:0;
  if(k==='atk'){if(v==='pnr')return big?q1((68-(a[14]*.55+a[12]*.45))/11):q1((71-(a[12]*.6+a[18]*.4))/9);if(v==='iso')return q1((69-(a[12]*.6+a[14]*.4))/9);if(v==='post')return q1((67-(a[16]*.5+a[13]*.5))/9);if(v==='foul')return q1((69-a[18])/12+(p.ov-74)/12-(big&&a[11]>82?.5:0));if(v==='space')return q1((a[13]*.5+a[11]*.5-78)/9);if(v==='avoid')return q1(((big?a[13]*.6+a[11]*.4:a[12])-79)/8)}
  return 0}
/* the same question for your own players’ instruction sheets */
function insFit(p,k,v){const a=p.a,big=PI[p.pos]>=3;if(!v)return 0;switch(k+v){
  case'thfree':return q1((a[3]-79)/8);case'thopen':return p.t3<.1?0:q1((74-a[3])/8);
  case'deckick':return q1((a[6]-75)/8);case'decfin':return q1((a[0]*.5+a[2]*.25+a[3]*.25-78)/6-(a[6]-78)/20);
  case'spcorner':return q1((a[3]-75)/8);case'spdunk':return q1((a[15]*.5+a[8]*.5-73)/9-Math.max(0,a[3]-70)/9);case'spcut':return q1((a[0]*.4+a[18]*.4+a[17]*.2-75)/7);
  case'rlroll':return !big?-.3:q1((a[0]*.5+a[15]*.5-76)/8);case'rlshort':return !big?-.3:q1((srA(a)-70)/7);case'rlpop':return q1((a[3]-71)/7);case'rlslip':return q1((a[14]*.5+a[18]*.5-67)/8);
  case'pumis':return q1((a[1]-68)/9);case'puno':return q1((66-a[1])/9);
  case'glcrash':return q1((a[8]-73)/9);case'glback':return q1((64-a[8])/9);
  case'bpfull':return q1((a[14]*.5+a[17]*.25+a[12]*.25-75)/7);case'bpsag':return q1((67-a[14])/8+(a[12]<66?.2:0));
  case'gmgam':return q1((a[10]*.6+a[18]*.4-75)/8);case'gmsafe':return q1((69-a[10])/9+(a[18]<68?.2:0));
  case'lkbox':return q1((a[16]*.5+a[9]*.5-71)/9);case'lkleak':return q1((a[14]*.6+a[0]*.4-75)/8)}return 0}
/* running lanes by a general rule */
const LGEN={play:['Playmaker brings it, shooters space out','The best handler takes the ball, the two best shooters run to the corners, the best athlete runs to the rim, the last man trails.'],three:['Everyone to the arc','One man at the rim, everybody else hunts an early three. Needs shooting.'],rim:['Attack the rim','Two run to the rim, one to the corner. Good for athletes, crowded for everyone else.'],flow:['Whoever rebounds goes','Anyone with a decent handle starts the break himself, the rest fill the lanes.'],pos:['By position','You decide what each spot on the floor does.'],each:['Player by player','You decide for every player. Anyone without an order follows the first rule.']};
const FTR={'':['Coach’s judgement','Two early fouls and he sits for a while.'],play:['Let him play','He stays on. He may foul out.'],strict:['Sit him down at once','Two in the first half and he waits for the second.']};
const DJOB={std:['Standard','Guards his own position.'],stop:['Lockdown','Takes the other team’s best perimeter scorer, wherever he plays.'],rim:['Anchor','Stays home at the rim, barely leaves the paint.'],roam:['Free safety','Helps off the weakest shooter and hunts steals.'],hide:['Hide him','Guards the least dangerous opponent.']};
const VOL={low:['Pass first',.72],norm:['Normal',1],green:['Green light',1.3]};
const roleScore=(p,r)=>{const w=ROLE[r].w;let s=0;for(const k in w)s+=w[k]*p.a[AI[k]];return s};
const ROLEP={prim:[1,.85,.5,0,0],sec:[.9,1,.95,.3,0],stag:[.5,1,.95,.5,0],spot:[.5,.95,1,.95,.2],slash:[.6,.95,1,.8,.2],iso:[.8,1,1,.8,.3],roll:[0,0,0,.8,1],pop:[0,0,.2,1,.95],post:[0,0,.3,.9,1],hub:[0,0,.3,.9,1],glue:[.6,.8,1,1,.5],td:[.5,.95,1,.7,0],pfw:[0,.2,1,.95,.3],lob:[0,0,0,.7,1],srp:[0,0,.2,.95,1],mgr:[1,.7,.4,.1,0],spark:[1,1,.8,.3,.1],cutr:[.3,.8,1,.9,.5],enf:[0,0,.3,.9,1]};
/* two roles in one player: the weights of both jobs, mixed */
const RBL={};const roleMix=(a,b,w)=>{const q=Math.round(w*20);if(!b||b===a||q<=0)return ROLE[a];const k=a+'/'+b+q;if(RBL[k])return RBL[k];w=q/20;const A=ROLE[a],C=ROLE[b],m={};for(const z in A.m)m[z]=A.m[z]*(1-w)+C.m[z]*w;return RBL[k]={n:A.n,m,use:A.use*(1-w)+C.use*w,s:(A.s||.35)*(1-w)+(C.s||.35)*w,pop:(A.pop||0)*(1-w)+(C.pop||0)*w,k:{[a]:1-w,[b]:w}}};
const rIs=(r,k)=>r.k?r.k[k]||0:r===ROLE[k]?1:0;
function natural(p,all){ // the role a player falls into without instructions
  const i=PI[p.pos];let b='glue',bs=-1;
  for(const r in ROLE){const f=ROLEP[r][i];if(f<.5||ROLE[r].x)continue;let s=roleScore(p,r)-(1-f)*30;if(r==='glue')s-=4+(p.u-11)*.9;if(r==='spot')s-=(p.u-12)*.9+(i>=3?Math.max(0,.42-p.t3)*45:0);if(r==='prim')s+=(p.u-14)*.5+(i===0?3:0);if(r==='iso')s+=(p.u-18)*1.2-3;if(r==='stag')s+=(p.t3-.6)*22;if(r==='post')s-=2+p.t3*12;if(r==='pop')s+=(p.t3-.4)*30;if(r==='roll')s+=(.2-p.t3)*14;if(r==='hub')s-=1;if(r==='td')s-=5+(p.u-12)*.9;if(r==='pfw')s-=5;if(r==='lob')s-=6+p.t3*14+Math.max(0,p.u-11)*.8;if(r==='srp')s-=4+p.t3*8;if(all)all.push([r,s]);if(s>bs){bs=s;b=r}}
  return b}
/* his second trade, and how far behind the first it is */
const NR2=new WeakMap();function nat2(p){const c=NR2.get(p);if(c&&c.ov===p.ov&&c.nr===p.nr)return c;const L=[];p.nr=p.nr||natural(p);natural(p,L);L.sort((a,b)=>b[1]-a[1]);const f=L.find(x=>x[0]===p.nr)||L[0],s=L.find(x=>x[0]!==p.nr)||f,o={ov:p.ov,nr:p.nr,r:s[0],gap:f[1]-s[1]};NR2.set(p,o);return o}
const R2W={mix:['Both at once','Mixes the two jobs all game. Harder to prepare for if he is good at both, half a job if he is not.'],star:['When our first option rests','Plays his first role next to the star and changes when the star sits.'],late:['In the last five minutes','A different job when the game is decided.'],bench:['With the second unit','Changes when three or more reserves are on the floor.']};
/* [first role, second role, share of the second right now] */
function rolesOf(p,T,G,s){const pl=T.plans&&T.plans[p.id],a=roleOf(p,T);if(pl&&pl.role2){const b=pl.role2;if(b==='none'||b===a)return[a,null,0];const w=pl.r2w||'mix';if(w==='mix'||!G)return[a,b,.42];let on=false;if(w==='late')on=G.q>=4&&G.clock<=300;else if(w==='bench')on=s.five.filter(x=>!s.start.includes(x.p.id)).length>=3;else{const L=s.e.filter(x=>x.tg>300);let st=L[0];for(const x of L)if(x.p.ov+x.p.u*.8>st.p.ov+st.p.u*.8)st=x;on=st&&(st.p===p?false:!st.on||st.out)}return[a,b,on?.9:0]}
  if(pl&&pl.role)return[a,null,0];const n=nat2(p);return n.gap<4?[a,n.r,.25]:[a,null,0]}
const roleOf=(p,tac)=>(tac&&tac.plans&&tac.plans[p.id]&&tac.plans[p.id].role)||p.nr||(p.nr=natural(p));
/* how well a player executes each coverage as big defender / on the ball */
const COVB={drop:{int:.42,blk:.22,iq:.24,str:.12},step:{spd:.34,per:.24,iq:.3,sta:.12},hedge:{spd:.4,per:.18,iq:.28,sta:.14},switch:{per:.5,spd:.3,iq:.2},ice:{iq:.42,int:.28,spd:.3},blitz:{spd:.4,stl:.22,iq:.38},under:{iq:.5,int:.3,spd:.2}};
const COVG={drop:{per:.55,sta:.2,spd:.25},step:{per:.6,spd:.25,sta:.15},hedge:{per:.55,spd:.25,iq:.2},switch:{per:.42,str:.28,iq:.3},ice:{per:.5,iq:.35,spd:.15},blitz:{stl:.35,spd:.35,per:.3},under:{per:.6,iq:.2,spd:.2}};
const wsum=(A,w)=>{let s=0;for(const k in w)s+=w[k]*A[AI[k]];return s};
const covFit=(p,c)=>PI[p.pos]>=3?wsum(p.a,COVB[c]):wsum(p.a,COVG[c]);
const SFIT={pnr:p=>PI[p.pos]>=3?Math.max(roleScore(p,'roll'),roleScore(p,'pop')):Math.max(roleScore(p,'prim'),roleScore(p,'spot')),
 motion:p=>.4*p.a[18]+.3*p.a[6]+.3*Math.max(p.a[3],p.a[0]),stagger:p=>PI[p.pos]>=3?.5*p.a[7]+.25*p.a[18]+.25*p.a[3]:.65*p.a[3]+.2*p.a[17]+.15*p.a[14],
 post:p=>PI[p.pos]>=3?.6*p.a[1]+.25*p.a[16]+.15*p.a[6]:.65*p.a[3]+.35*p.a[6],rungun:p=>.34*p.a[14]+.24*p.a[17]+.22*p.a[3]+.2*p.a[0],
 princeton:p=>.4*p.a[18]+.35*p.a[6]+.25*p.a[3],star:p=>p.u>16?.3*p.a[5]+.3*p.a[2]+.2*p.a[6]+.2*p.a[0]:.55*p.a[3]+.25*p.a[12]+.2*p.a[0],drive:p=>PI[p.pos]>=3?.4*p.a[14]+.35*p.a[3]+.25*p.a[0]:.3*p.a[5]+.3*p.a[14]+.2*p.a[0]+.2*p.a[3]};
/* 0-100: does this player suit a system and the coverages played */
const mainCov=t=>{const c={};for(const k in t.pr)c[t.pr[k]]=(c[t.pr[k]]||0)+(k==='late'?.4:1);return Object.keys(c).sort((a,b)=>c[b]-c[a])[0]};
const sysFit=(p,s)=>clamp(60+(SFIT[s](p)-p.ov)*2.6,5,99);
const defFit=(p,c)=>clamp(62+(covFit(p,c)-p.ov)*2,5,99);
const fitOf=(p,t)=>Math.round(sysFit(p,t.sys)*.55+defFit(p,mainCov(t))*.45);
function newTac(sys='pnr',cov='drop',o={}){
  const s=SYS[sys],m={};AKS.forEach((k,i)=>m[k]=s.mix[i]);
  const pr={drop:{sh:'step',dr:'drop',pop:'step',ro:'drop',late:'switch'},hedge:{sh:'hedge',dr:'hedge',pop:'step',ro:'hedge',late:'switch'},step:{sh:'step',dr:'step',pop:'step',ro:'drop',late:'switch'},switch:{sh:'switch',dr:'switch',pop:'switch',ro:'switch',late:'switch'},ice:{sh:'ice',dr:'ice',pop:'step',ro:'ice',late:'switch'},zone:{sh:'step',dr:'drop',pop:'step',ro:'drop',late:'switch'},matchup:{sh:'step',dr:'drop',pop:'switch',ro:'drop',late:'switch'},press:{sh:'hedge',dr:'hedge',pop:'switch',ro:'step',late:'switch'}}[cov];
  return{sys,mix:m,tempo:o.tempo??s.tempo,three:s.three,oreb:'big',trd:'paint',grab:'good',lm:'play',lp:{},ftr:'',lan:['ball','corner','corner','trail','rim'],help:cov==='drop'?58:50,zone:cov==='zone'?30:cov==='matchup'?22:4,press:cov==='press'?25:4,pr:{...pr},stg:cov==='switch'?'switch':'chase',psd:'single',clo:'bal',foul3:true,goto:null,plans:{}}}
const newFam=v=>{const f={};[...AKS,...CK,'zone','press','stgd','postd','help','trans','reb','tag','spec'].forEach(k=>f[k]=v+ri(-4,4));return f};
/* ---------- rotation ---------- */
const slotFit=(p,s)=>[0,-3,-9,-20,-35][Math.abs(PI[p.pos]-s)];
function bestFive(ps,val){const v=val||(p=>p.ov),used=new Set(),five=[];for(const s of [4,0,3,2,1]){let b=null,bs=-1e9;for(const p of ps){if(used.has(p))continue;const x=v(p)+slotFit(p,s);if(x>bs){bs=x;b=p}}if(b){five[s]=b;used.add(b)}}return five.filter(Boolean)}
const MINT=[31,30,29,27,26,19,16,12,7,3];
function autoRotation(ps,tac,depth=10){
  const av=ps.filter(p=>!p.inj&&!p.sus),cd=p=>p.ov+(p.form||0)*.4-(100-(p.en??100))*.09+(tac?(fitOf(p,tac)-60)*.03:0)+(p.yp||0)+(p.skt&&p.skt===p.tm?Math.min(0,p.sk-66)*.04:0);
  const five=smartFive(av,tac,cd),rest=av.filter(p=>!five.includes(p)).sort((a,b)=>cd(b)-cd(a)),m={},bench=[];
  for(const p of rest)if(bench.length<depth-5&&bench.filter(q=>q.pos===p.pos).length<2)bench.push(p);
  for(const p of rest)if(bench.length<depth-5&&!bench.includes(p))bench.push(p);
  [...five].sort((a,b)=>b.ov-a.ov).concat(bench).forEach((p,i)=>m[p.id]=MINT[i]??3);
  return{start:five.map(p=>p.id),mins:m}}
const nm=p=>p.l;
/* five bodies, five jobs on the break. f = entries with .p and .A */
function lanes(f,T){
  const n=f.length,L=new Array(n).fill(null),m=T.lm||'pos',A=(j,k)=>f[j].A[k],best=(fn,free=1)=>{let b=-1,bs=-1e9;for(let j=0;j<n;j++){if(free&&L[j])continue;const v=fn(j);if(v>bs){bs=v;b=j}}return b};
  const hd=j=>A(j,5)*.65+A(j,6)*.2+A(j,14)*.15,sh=j=>A(j,3)+(f[j].p.t3>.25?0:-14)+A(j,14)*.12,rm=j=>A(j,15)*.4+A(j,14)*.35+A(j,0)*.25-(f[j].p.t3>.4?5:0);
  const g=m==='pos'||m==='each'?'play':m;
  if(m==='pos'){for(let j=0;j<n;j++)L[j]=(T.lan||['ball','corner','corner','trail','rim'])[j]||'wing'}
  else{if(m==='each'&&T.lp)for(let j=0;j<n;j++)L[j]=T.lp[f[j].p.id]||null;
    const has=q=>L.filter(x=>x===q).length,put=(q,k,fn)=>{while(has(q)<k){const j=best(fn);if(j<0)return;L[j]=q}};
    put('ball',1,hd);if(g==='three'){put('rim',1,rm);put('corner',2,sh);put('trail',1,sh)}else if(g==='rim'){put('rim',2,rm);put('corner',1,sh);put('trail',1,sh)}else{put('rim',1,rm);put('corner',2,sh);put('trail',1,sh)}for(let j=0;j<n;j++)L[j]=L[j]||'wing'}
  // one ball: the best handler of those told to take it
  const bs=[];L.forEach((q,j)=>q==='ball'&&bs.push(j));if(!bs.length&&n)L[best(hd,0)]='ball';else if(bs.length>1){bs.sort((a,b)=>hd(b)-hd(a));bs.slice(1).forEach(j=>L[j]='wing')}
  return L}
/* pick-and-roll outcome shifts by coverage: [handler shot, roller, kick-out, pull-up %, rim %, roller %, kick %, turnover] */
const CS0={sw:0,dp:0,hb:0};
const CX={drop:[.10,-.05,-.05,.026,-.03,-.012,-.012,-.012],step:[0,0,0,-.004,0,.004,0,.003],hedge:[-.15,.06,.09,-.028,-.012,.012,.006,.016],switch:[.08,-.07,-.01,-.057,-.022,-.024,-.032,-.008],ice:[-.03,.05,-.02,-.018,-.014,.01,.004,.006],blitz:[-.26,.13,.13,-.03,0,.034,.03,.036],under:[.1,-.03,-.07,.03,-.022,-.01,-.014,-.012]};
/* what a defense shows most of the time: how much it switches, sits back or sends two to the ball */
const CSW={sh:.35,dr:.3,pop:.15,ro:.2};
const covShare=t=>{const o={sw:0,dp:0,hb:0};for(const k in CSW){const c=t.pr[k];if(c==='switch')o.sw+=CSW[k];else if(c==='drop'||c==='ice'||c==='under')o.dp+=CSW[k];else if(c==='hedge'||c==='blitz')o.hb+=CSW[k]}return o};
class Game{
  /* a switch leaves a guard on a big man or a big man on a guard: who gets the ball there */
  mis(o,k,act){const s=this.s[o],d=this.s[1-o],big=PI[s.five[k].p.pos]>=3;let j=-1,b=1e9;if(act==='post'&&!big||act==='iso'&&big)return;for(let i=0;i<s.five.length;i++){if(i===k||(PI[s.five[i].p.pos]>=3)===big)continue;const y=d.five[d.m[i]];if(!y)continue;const v=act==='post'?y.A[16]:y.A[14]*.5+y.A[12]*.5;if(v<b){b=v;j=i}}if(j<0)return;this.unsw=[d,k,j];const t=d.m[k];d.m[k]=d.m[j];d.m[j]=t}
  unmis(){const u=this.unsw;if(!u)return;this.unsw=null;const[d,k,j]=u,t=d.m[k];d.m[k]=d.m[j];d.m[j]=t}
  constructor(H,A,o){ // side: {id,name,ps,rot,tac,coach,chem,fam}
    this.o=o||{};this.fiba=!this.o.nba;this.qlen=this.fiba?600:720;this.maxf=this.fiba?5:6;this.base=this.fiba?16.5:14.4;
    this.t=0;this.q=1;this.clock=this.qlen;this.total=this.qlen*4;this.log=[];this.margin=[];this.shots=[];this.over=false;this.live=!!this.o.live;this.qs=[[0],[0]];this.hurt=[];this.riv=this.o.riv||0;this.mvp=null;
    this.s=[H,A].map((S,i)=>{
      const ps=S.ps.filter(p=>!p.inj&&!p.sus);let rot=S.rot;
      if(!(rot&&rot.start.filter(id=>ps.some(p=>p.id===id)).length===5))rot=S.rot?fixRot(S.rot,ps,S.tac):autoRotation(S.ps,S.tac);
      const L=ps.filter(p=>rot.mins[p.id]>0||rot.start.includes(p.id));
      ps.filter(p=>!L.includes(p)).sort((a,b)=>b.ov-a.ov).forEach(p=>{if(L.length<12)L.push(p)});
      let sm=0;for(const p of L)sm+=rot.mins[p.id]||0;const k=sm?200/sm:1;
      const e=L.map(p=>({p,b:new Float64Array(BN),A:new Float64Array(19),e:clamp(p.en??100,40,100),tg:(rot.mins[p.id]||0)*k*60*(this.fiba?1:1.2),on:false,hurt:false,cov:null,hot:(gauss()*3+(p.form||0)*.45+((p.mo??60)<30?-1.5:0)),out:false}));
      const five=rot.start.map(id=>e.find(x=>x.p.id===id)).filter(Boolean);for(const x of e)if(five.length<5&&!five.includes(x))five.push(x);if(S.cf)while(five.filter(x=>S.frn.has(x.p.id)).length>S.cf){const o=five.filter(x=>S.frn.has(x.p.id)).sort((a,b)=>a.p.ov-b.p.ov)[0],n=e.filter(x=>!five.includes(x)&&!S.frn.has(x.p.id)).sort((a,b)=>b.p.ov+slotFit(b.p,PI[o.p.pos])-a.p.ov-slotFit(a.p,PI[o.p.pos]))[0];if(!n)break;five[five.indexOf(o)]=n}five.forEach(x=>x.on=true);
      const sd={i,S,e,five,score:0,tac:S.tac,coach:S.coach,fam:S.fam,auto:true,to:5,run:0,tf:0,start:five.map(x=>x.p.id),adj:0,ro:{},rd:{},bk:S.rot&&S.rot.bk||{},cl:S.rot&&S.rot.cl||'best',film:S.film||0,ai:clamp(((S.coach?.ovr||62)-55)/30,0,1)*.0009};{const kt=T(S.id);const lv=e.slice(0,9).reduce((a,x)=>a+x.p.ov,0)/Math.max(1,Math.min(9,e.length));for(const x of e){x.kx=kt?execOf(x.p,kt):70;x.th={};for(const c of CK)x.th[c]=tooHard(x.p,c,lv)}}this.sortFive(sd);return sd});
    {const q=this.s.map(z=>{const t=z.e.reduce((a,x)=>a+x.tg,0)||1;return z.e.reduce((a,x)=>a+x.p.ov*x.tg,0)/t}),g=Math.abs(q[0]-q[1]);this.s.forEach((z,i)=>{const lo=Math.max(0,63-q[i])*.55,hi=Math.max(0,63-q[1-i])*.55,h=g-Math.abs(lo-hi);z.lift=lo+(q[i]<q[1-i]?Math.max(0,h-4.5)*.66:0)})}
    this.nt=[];this.home=this.o.neutral?0:clamp((this.o.hca??3)*.0075,0,.055);this.poss=rnd()<.5?0:1;this.first=this.poss;this.lastSub=0;this.prep(0);this.prep(1);this.match();
  }
  sortFive(s){s.five.sort((a,b)=>PI[a.p.pos]-PI[b.p.pos]||a.p.ht-b.p.ht)}
  prep(i){
    const s=this.s[i],f=s.five,n=f.length,T=s.tac;s.mt=null;let io=0,id=0,iw=0,ov=0,bs=0;
    for(const x of f){const p=x.p,k=1-(100-x.e)*.0022,ad=(1-(p.ad??1))*9,pl=T.plans[p.id];x.I=pl||NOI;x.vs=(this.s[1-i].tac.vs||NOI)[p.id]||null;for(let j=0;j<19;j++)x.A[j]=p.a[j]*(j===4?1:k)+s.lift;if(ad){x.A[0]-=ad*.7;x.A[3]-=ad*.6;x.A[5]-=ad*.6;x.A[6]-=ad*.8;x.A[18]-=ad;x.A[12]-=ad*.7;x.A[13]-=ad*.5}{const g=clamp((66-x.kx)/45,0,1);if(g){x.A[18]-=g*5;x.A[6]-=g*3;x.A[12]-=g*2.5;x.A[13]-=g*2.5;x.A[3]-=g*1.5;x.A[5]-=g*1.5}} /* he thinks instead of playing */
      x.rr=rolesOf(p,T,this,s);x.r=roleMix(...x.rr);x.v=pl?VOL[pl.vol||'norm'][1]:1;x.dj=pl&&pl.dj||'std';if(pl){const nw=(1-(pl.lr??1))*Math.min(4,planN(p,pl));x.A[18]-=nw*1.3;x.A[12]-=nw*.5;x.A[6]-=nw*.5}x.ow=p.ov*(1-(100-x.e)*.0016)-ad*.5;ov+=x.ow;const w=IQW[p.pos];iw+=w;io+=w*x.A[18];id+=w*x.A[18]}
    s.iq=io/iw;const A=(k)=>{let t=0;for(const x of f)t+=x.A[k];return t/n},mx=k=>{let t=0;for(const x of f)t=Math.max(t,x.A[k]);return t};
    const top=[...f].sort((a,b)=>b.p.ov-a.p.ov);
    s.uw=f.map(x=>Math.pow(x.p.u,1.12)*(1+(x.r.use-1)*.6)*x.v*(.7+.3*x.e/100)*(T.sys==='star'?(top.indexOf(x)<1?1.38:.9):T.sys==='motion'||T.sys==='princeton'?Math.pow(x.p.u/14,-.22):1)*(x.vs?x.vs.deny==='deny'?.62:x.vs.deny==='let'?1.28:1:1));
    {const vn=Object.keys(T.vs||NOI).length;s.xq=clamp(.62+s.film*.13+(s.iq-68)*.012,.5,1.12);if(vn>2)id-=(vn-2)*.7*iw}s.iq=io/iw;s.idq=id/iw;
    // who runs each action
    s.aw={};for(const k of AKS)s.aw[k]=f.map((x,j)=>{const a=x.A;let q=k==='pnr'?Math.exp((a[5]*.55+a[6]*.45-72)*.055):k==='stag'?Math.exp((a[3]*.75+a[14]*.25-72)*.05):k==='post'?Math.exp((a[1]*.8+a[16]*.2-76)*.075):k==='iso'?Math.exp((a[5]*.4+a[2]*.3+a[0]*.3-74)*.045):k==='cut'?Math.exp((a[0]*.5+a[18]*.5-72)*.03):Math.exp((a[5]*.45+a[14]*.3+a[0]*.25-72)*.045);const I=x.I;if(k==='post')q*=I.pu==='no'?.08:1;if(k==='cut'&&I.sp==='cut')q*=1.7;if(k==='stag'&&I.sp==='corner')q*=.5;if(k==='stag'&&I.th==='free')q*=1.25;if((k==='drv'||k==='iso')&&I.dec==='fin')q*=1.15;return q*x.r.m[k]*s.uw[j]});
    s.scw=f.map((x,j)=>Math.exp((x.A[7]-72)*.05)*(x.r.s||.35)*(PI[x.p.pos]>=3?1.6:.25));
    s.kw=f.map((x,j)=>Math.max(.05,x.p.t3)*Math.exp((x.A[3]-72)*.045)*Math.sqrt(s.uw[j])*(1+.35*(rIs(x.r,'spot')+rIs(x.r,'td')))*(x.I.sp==='corner'?1.3:x.I.sp==='dunk'?1.1:x.I.sp==='cut'?.85:1));
    s.pw=f.map(x=>Math.exp((x.A[6]-70)*.052));s.orw=f.map(x=>Math.exp((x.A[8]-70)*.05)*(x.I.gl==='crash'?1.8:x.I.gl==='back'?.25:1)*(x.I.sp==='dunk'?1.3:1));s.drw=f.map(x=>Math.exp((x.A[9]-70)*.042)*(x.I.lk==='leak'?.4:x.I.lk==='box'?1.12:1));s.sw=f.map(x=>Math.exp((x.A[10]-70)*.045)*(x.dj==='roam'?1.4:1)*(x.I.gm==='gam'?1.8:x.I.gm==='safe'?.5:1)*(x.I.bp==='full'?1.3:1));s.bw=f.map(x=>Math.exp((x.A[11]-70)*.065)*(x.dj==='rim'?1.25:1));s.fw=f.map(x=>(x.e<70?1.3:1)*Math.exp((72-x.A[18])*.018)*(PI[x.p.pos]>=3?1.25:.9)*(x.I.gm==='gam'?1.45:x.I.gm==='safe'?.6:1)*(x.I.bp==='full'?1.35:1));
    s.ox=s.bx=s.lx=s.bo=s.gmt=s.gme=0;for(const x of f){const I=x.I;if(I.gl==='crash'){s.ox+=.009+(x.A[8]-70)*.0005;s.bx+=.012}else if(I.gl==='back'){s.ox-=.009;s.bx-=.012}if(I.lk==='leak'){s.lx+=.016+(x.A[14]-70)*.0004;s.bo+=.013}else if(I.lk==='box'){s.bo-=.007;s.lx-=.006}if(I.gm==='gam'){s.gmt+=.006+(x.A[10]-70)*.0005;s.gme+=.006}else if(I.gm==='safe'){s.gmt-=.006;s.gme-=.004}}
    s.av={ov:ov/n,pas:A(6),hnd:A(5),stl:A(10),int:(A(13)+mx(13))/2,per:A(12),orb:A(8),drb:A(9),blk:(A(11)+mx(11))/2,thr:A(3),spd:A(14),ft:A(4)};
    if(f.some(x=>x.dj==='rim'))s.av.int+=1.5;
    const gk=f.map(x=>x.p.id).join();if(s.gk!==gk||!s.g){s.gk=gk;s.g=gel(f.map(x=>x.p),T);let fd=0;if(s.S.fd)for(const z of s.S.fd)if(f.some(x=>x.p.id===z.a)&&f.some(x=>x.p.id===z.b))fd+=z.l;s.fam=sysOf(f.map(x=>x.p),f.map(x=>x.kx),s.S.fam,s.S.chem??60,fd)}{const z=fitPt(s.g);s.go=z[0]*.0072;s.gd=z[1]*.0072}
    let sp=0;for(const x of f)sp+=clamp((x.A[3]-52)/26,0,1)*(x.p.t3>.12?1:.35)*(x.I.sp==='dunk'?.25:x.I.sp==='corner'?1.1:1)*(x.I.th==='open'?.85:1);s.sp=sp;
    const ln=lanes(f,T);s.ln=ln;{let c=0,q=0;f.forEach((x,j)=>{if(ln[j]==='corner'||ln[j]==='trail'||ln[j]==='wing')c+=x.A[3]>=71&&x.p.t3>.22?1:0;if(ln[j]==='rim')q++});let l=0;f.forEach((x,j)=>{const a=x.A,z=ln[j];l+=z==='ball'?clamp((a[5]*.5+a[6]*.25+a[14]*.25-72)/8,-1.6,1)*1.5:z==='rim'?clamp((a[15]*.4+a[14]*.35+a[0]*.25-72)/8,-1.2,1.2):clamp((a[3]-73)/8,-1.2,1)*(z==='wing'?.6:1)});s.bsp=(c-1.6)*.011-(q>1?.012*(q-1):q?0:.012)+l*.013;s.lq=l}let bi=ln.indexOf('ball');if(bi<0||bi>=n)bi=0;s.bi=bi;
    s.lw=f.map((x,j)=>{const a=x.A,q=ln[j];return q==='ball'?1.15:q==='rim'?.95*Math.exp((a[15]*.45+a[14]*.35+a[0]*.2-72)*.045):q==='corner'?.75*Math.exp((a[3]*.7+a[14]*.3-72)*.04):q==='trail'?.6*Math.exp((a[3]-70)*.035):.7*Math.exp((a[14]*.5+a[0]*.5-72)*.04)});
    s.str=(A(16)+A(18))/2;
    // mix weights: the plan, bent by who is on the floor
    s.mw=AKS.map((k,j)=>{let b=0;for(let z=0;z<n;z++)b=Math.max(b,s.aw[k][z]/s.uw[z]);return Math.max(.5,T.mix[k]??10)*(.55+.45*Math.min(1.6,b/1.6))});
  }
  match(){ // defensive assignments
    for(const i of [0,1]){const d=this.s[i],o=this.s[1-i],n=d.five.length,m=[...Array(n).keys()];o.gq=0;
      const sw=(a,b)=>{const t=m[a];m[a]=m[b];m[b]=t};
      const per=o.five.map((x,j)=>PI[x.p.pos]<3?o.uw[j]:0),bs=per.indexOf(Math.max(...per)),wk=o.uw.indexOf(Math.min(...o.uw));
      d.five.forEach((x,j)=>{if(x.dj==='stop'&&bs<n){const c=m.indexOf(j);if(c>=0)sw(c,bs)}else if(x.dj==='hide'){const c=m.indexOf(j);if(c>=0)sw(c,wk)}});d.cs=covShare(d.tac);
      const G_=d.tac.vs;if(G_)o.five.forEach((x,j)=>{const g=G_[x.p.id]&&G_[x.p.id].g;if(g){const q=d.five.findIndex(y=>y.p.id===g),c=q>=0?m.indexOf(q):-1;if(c>=0){const O=d.five[m[j]],N=d.five[q];if(O&&N&&O!==N){const w=PI[x.p.pos]>=3?p=>p.A[13]*.5+p.A[16]*.3+p.A[14]*.2:p=>p.A[12]*.65+p.A[14]*.2+p.A[18]*.15+(p.p.ht-x.p.ht>-4?0:-4);o.gq-=q1((w(N)-w(O))/11)*VSK*1.5*clamp(x.p.u/14,.6,1.4)}sw(c,j)}}});d.m=m}
    for(const i of[0,1]){const s=this.s[i],d=this.s[1-i],V=s.tac.vs;s.ah=s.aw;s.mh=s.mw;s.sh=s.scw;s.pl=0;s.lv=0;s.ds=0;s.vn=(s.gq||0)-(s.S.fd?s.S.fd.reduce((q,f)=>q+(s.five.some(x=>x.p.id===f.a)&&s.five.some(x=>x.p.id===f.b)?.0055*f.l:0),0):0);s.hb=[0,0,0,0,0];s.ht={};{const Q=d.tac.vs;if(Q)for(const x of s.five){const v=Q[x.p.id];if(!v)continue;if(v.clo==='leave')s.lv+=.006;if(v.deny==='deny')s.ds+=.006;if(v.deny==='let')s.ds-=.009;let q=0;for(const k in v)if(k!=='atk'&&k!=='g')q+=vsFit(x.p,k,v[k],x.A);s.vn-=clamp(q,-1.8,1.8)*VSK*clamp(x.p.u/15,.6,1.35)*d.xq}
      const M=s.tac.vs;if(M)for(const x of d.five){const a=M[x.p.id]&&M[x.p.id].atk;if(!a)continue;let q=vsFit(x.p,'atk',a,x.A);if(a==='space'){const b=s.five.some(y=>PI[y.p.pos]>=3&&y.p.t3>.2&&y.A[3]>=66);if(!b)q=-Math.abs(q)*.7-.2}s.vn+=q*VSK*(q>0?s.xq:1)}
      let so=0,sd_=0;for(const x of s.five){const n=x.I===NOI?1:0;if(n){s.vn+=s.ai;continue}const[ra,rb,rw]=x.rr,nq=x.p.nr||natural(x.p);let q=ra!==nq?clamp((roleScore(x.p,ra)-roleScore(x.p,nq)-1)/5,-2,.8)*(1-rw):0;if(rw&&x.I.role2){const z=(roleScore(x.p,rb)-roleScore(x.p,nq)+1.5)/5;q+=clamp(z,-2.4,.8)*rw;if(rw<.6)q+=z>-.2?.3:-.25}for(const k in INS)if(x.I[k]&&!INSD.has(k))q+=insFit(x.p,k,x.I[k]);so+=clamp(q,-2.5,2.5)*(x.I.lr??1)}for(const x of d.five){if(x.I===NOI){s.vn-=d.ai;continue}let q=0;for(const k of INSD)if(x.I[k])q+=insFit(x.p,k,x.I[k]);sd_+=clamp(q,-2,2)*(x.I.lr??1)}s.vn+=IK(so)-IK(sd_)}
      const mis=s.five.map((x,j)=>{if(x.I.pu!=='mis')return 1;const D=d.five[d.m[j]]||d.five[0];return x.A[1]*.55+x.A[16]*.45-D.A[16]*.6-D.A[13]*.4>5?2.6:.2}),any=mis.some(z=>z!==1);
      if(!V&&!any)continue;const cp={};for(const k of AKS)cp[k]=s.aw[k].slice();mis.forEach((z,j)=>cp.post[j]*=z);s.ah=cp;s.mh=s.mw.slice();s.sh=s.scw.slice();const bump=(k,z)=>s.mh[AKS.indexOf(k)]*=z;
      if(V)s.five.forEach((x,j)=>{const D=d.five[d.m[j]];if(!D)return;const a=V[D.p.id]&&V[D.p.id].atk;if(!a)return;s.ht[j]=a;
        if(a==='pnr'){s.sh[j]*=PI[x.p.pos]>=3?3.4:11;bump('pnr',1.22)}else if(a==='iso'){cp.iso[j]*=3;cp.drv[j]*=1.8;bump('iso',1.5);s.hb[j]+=clamp((x.A[5]*.35+x.A[14]*.35+x.A[0]*.3-D.A[12]*.55-D.A[14]*.45-3)*.0016,-.035,.04)}else if(a==='post'){cp.post[j]*=3.6;bump('post',1.45);s.hb[j]+=clamp((x.A[1]*.6+x.A[16]*.4-D.A[13]*.5-D.A[16]*.5-3)*.0018,-.035,.045)}else if(a==='foul'){cp.drv[j]*=2.4;cp.iso[j]*=1.6;bump('drv',1.25)}
        else if(a==='avoid'){s.sh[j]*=.35;for(const k of AKS)cp[k][j]*=.6;const z=PI[D.p.pos]>=3?D.A[13]*.6+D.A[11]*.4:D.A[12];s.pl+=clamp((z-74)*.0011,-.015,.02)}else if(a==='space'){const q=x.p.t3>.2&&x.A[3]>=66;s.pl+=q?clamp((D.A[13]*.5+D.A[11]*.5-68)*.0022,-.01,.045):-.018;s.sh[j]*=.55;cp.post[j]*=.2}})}
  }
  say(i,k,txt,x){if(this.live)this.log.push({q:this.q,c:this.clock,i,k,txt,s:[this.s[0].score,this.s[1].score],id:x?x.p.id:null})}
  pts(i,x,n){const s=this.s[i],o=this.s[1-i];s.score+=n;x.b[B.pts]+=n;this.qs[i][this.q-1]=(this.qs[i][this.q-1]||0)+n;for(const y of s.five)y.b[B.pm]+=n;for(const y of o.five)y.b[B.pm]-=n;s.run+=n;o.run=0;this.pp+=n}
  foul(d,x){x.b[B.pf]++;this.s[d].tf++;if(x.b[B.pf]<this.maxf&&!x.cov&&this.trouble(x)&&this.s[d].auto){x.ftq=this.q;this.subs(d);this.prep(d);this.match()}if(x.b[B.pf]>=this.maxf&&!x.out){x.out=true;this.say(d,'foul',`${nm(x.p)} fouls out`,x);this.subs(d);this.prep(d);this.match()}}
  fts(o,x,n){let last=false,md=0;for(let k=0;k<n;k++){x.b[B.fa]++;last=rnd()<x.p.a[4]*.0098+.005;if(last){x.b[B.fm]++;md++;this.pts(o,x,1)}}this.say(o,'ft',`${nm(x.p)} makes ${md} of ${n} free throws`,x);return last}
  reb(o,ch){const s=this.s[o],d=this.s[1-o];if(rnd()<ch){const x=s.five[choose(s.orw)];x.b[B.orb]++;this.say(o,'reb',`Offensive rebound, ${nm(x.p)}`,x);return true}const x=d.five[choose(d.drw)];x.b[B.drb]++;this.rb=x;this.gl=ORB[s.tac.oreb]||ORB.big;return false}
  /* one shot. kind: 3, rim, mid, post. ast: likely passer index or -1. Returns true if the offense keeps the ball */
  shoot(o,k,kind,adv,ast,ach,how){
    const s=this.s[o],d=this.s[1-o],x=s.five[k],A=x.A,D=d.five[d.m[k]]||d.five[0],V=x.vs,I=x.I,xq=d.xq,h=x.hot*.0021+adv+(I.dec==='kick'?.005:0)+(V?(V.deny==='let'?.012:0)-(V.phys?(.022+(D.A[16]-A[16])*.0009)*xq:0):s.ds)+s.hb[k]+s.vn,Dt=V&&V.clo?{...d.tac,clo:V.clo==='leave'?'short':V.clo}:d.tac;let pr,fl;if(V&&V.phys)x.e=Math.max(25,x.e-.6);
    if(kind===3){pr=clamp(.334+(A[3]-72)*.0027-(D.A[12]*.7+d.av.per*.3-70)*.0014+h-(s.tac.three-50)*.00035+(Dt.clo==='hard'?-.012:Dt.clo==='short'?.012:0)+(Dt.help-50)*.0003+(V?V.clo==='leave'?clamp(.05+(A[3]-70)*.0014,.03,.085):V.clo==='hard'?-.022*xq:V.drv==='weak'?.005:0:0)+(I.th==='free'?-.012+clamp((A[3]-76)*.0012,0,.01):I.th==='open'?.012:0)+(D.I.bp==='sag'?.016:D.I.bp==='full'?-.006:0),.06,.62);fl=.017+(Dt.clo==='hard'?.007:0)}
    else if(kind==='rim'){pr=clamp((this.fiba?.545:.572)+(A[0]*.72+A[15]*.28-72)*.0031-(D.A[13]*.3+d.av.int*.7-73)*.0031+(s.sp-2.7)*.013+h-(Dt.help-50)*.00055+s.pl-s.lv-(PI[x.p.pos]<3?clamp((D.A[12]*.6+D.A[14]*.4-70)*.0011,-.02,.02):0)+(V?(V.drv==='wall'?-.056*xq:V.drv==='weak'?-.03*xq:V.drv==='home'?.042:0)-(V.clo==='leave'?.04*xq:V.clo==='hard'?-.02:0):0)+(D.I.bp==='sag'?-.014:0),.2,.88);fl=clamp((.075+x.p.tf*.42)*(Dt.clo==='hard'?1.06:1),.03,.42)}
    else if(kind==='post'){pr=clamp(.468+(A[1]*.75+A[16]*.25-76)*.0033-(D.A[13]*.6+D.A[16]*.4-72)*.0034+(s.sp-2.7)*.008+h,.15,.8);fl=clamp(.06+x.p.tf*.36,.03,.36)}
    else{pr=clamp(.388+(A[2]-72)*.003-(D.A[12]*.5+d.av.per*.5-70)*.0014+h,.12,.68);fl=clamp(.02+x.p.tf*.13,.01,.16)}
    fl=clamp(fl*(V&&V.phys?1.45:1)*(s.ht[k]==='foul'?1.4+(70-D.A[18])*.012:1)*(D.I.gm==='gam'?1.2:D.I.gm==='safe'?.8:1)*(D.e<65?1.15:1)*(1+(70-D.A[18])*.006),.005,.45);const f=rnd()<fl,hit=rnd()<(f?pr*.5:pr);
    if(f&&!hit){this.foul(1-o,D);return this.fts(o,x,kind===3?3:2)?false:this.reb(o,.13)}
    const v3=kind===3;x.b[v3?B.a3:B.a2]++;
    if(!hit&&!v3&&rnd()<clamp((kind==='mid'?.045:.15)*(1+(d.av.blk-74)*.03),.01,.4)){const y=d.five[choose(d.bw)];y.b[B.blk]++;this.shot(o,x,2,false,kind);this.say(1-o,'blk',`${nm(y.p)} blocks ${nm(x.p)}`,y);return this.reb(o,.3)}
    this.shot(o,x,v3?3:2,hit,kind);
    if(hit){x.b[v3?B.m3:B.m2]++;this.pts(o,x,v3?3:2);let a=null;if(rnd()<ach+(s.av.pas-73)*.006){let j=ast;if(j<0||j===k){const w=s.pw.slice();w[k]=0;j=choose(w)}if(j!==k){a=s.five[j];a.b[B.ast]++}}
      if(this.live)this.say(o,v3?'three':'two',`${how?how+' ':''}${nm(x.p)} ${v3?pick(['hits the three','knocks down the three','from deep, good']):kind==='rim'?pick(['finishes at the rim','lays it in','scores inside']):kind==='post'?pick(['scores over his man in the post','with the hook, good','seals and scores']):pick(['hits the pull-up','makes the mid-range jumper'])}${a?`, assist ${nm(a.p)}`:''}`,x);
      if(f){this.foul(1-o,D);this.fts(o,x,1)}return false}
    if(this.live)this.say(o,'miss',`${how?how+' ':''}${nm(x.p)} misses ${v3?'from three':kind==='rim'?'at the rim':kind==='post'?'in the post':'the jumper'}`,x);
    return this.reb(o,clamp(.283+(s.av.orb-d.av.drb)*.0034+(ORB[s.tac.oreb]||ORB.big)[v3?3:2]*(s.tac.oreb==='tag'?.25+s.fam.tag*.0105+(s.str-70)*.008:1)+(this.zn?.025:0)+(this.cv==='switch'?.012:0)+s.ox+d.bo-(d.fam.reb-50)*.0004+(kind==='rim'?.03:0),.12,.46));
  }
  t3(x,add){const T=this.s[this.poss].tac,p=x.p;return p.t3<.05?p.t3*.8:clamp(p.t3*.86+add-.03+(T.three-50)*.0032+(this.zn?.07:0)+(this.s[1-this.poss].tac.help-50)*.0012-((x.vs&&x.vs.clo||this.s[1-this.poss].tac.clo)==='hard'?.05:0)+(x.vs?x.vs.clo==='leave'?.15:x.vs.clo==='hard'?-.09:0:0)+(x.I.th==='free'?.1:x.I.th==='open'?-.11:0)-(x.I.sp==='dunk'?.5:0)+(x.I.sp==='corner'&&add>.1?.06:0),.01,.95)}
  kb(x){const V=x.vs;return V?(V.drv==='wall'?clamp(.022+(x.A[6]-72)*.0014,.004,.05):V.drv==='home'?-.03:0)-(V.clo==='leave'?.01:0)-(V.deny==='let'?.022:0):0}
  tov(o,x,st=.56){x.b[B.tov]++;const d=this.s[1-o];if(rnd()<st){const y=d.five[choose(d.sw)];y.b[B.stl]++;this.say(1-o,'stl',`${nm(y.p)} steals it from ${nm(x.p)}`,y);this.brk=.34}else this.say(o,'tov',`Turnover, ${nm(x.p)}`,x);if(rnd()<.12)this.foul(o,x)}
  step(){
    if(this.over)return;const o=this.poss,s=this.s[o],d=this.s[1-o],T=s.tac,Dt=d.tac;this.pp=0;
    const left=this.q>=4?this.clock:9999,diff=s.score-d.score,late=left<150;
    let len=this.base*(1.13-.0026*T.tempo)*(1.045-.0009*Dt.tempo);
    if(late&&diff<-2)len*=.62;if(late&&diff>4)len*=1.25;
    const rb0=this.rb;let brk=rnd()<.045+T.tempo*.0011+(this.brk||0)+(this.gl?(this.gl===ORB.tag?clamp((60-d.fam.tag)*.0011,-.022,.03):this.gl[4]*(1+Math.max(0,T.tempo-50)*(this.gl[4]>0?.02:.004))):0)+(s.av.spd-d.av.spd)*.0036-(d.fam.trans-52)*.0034*(1+Math.max(0,T.tempo-50)*.02)+(Dt.trd==='press'?.01:0)+(rb0?s.lx+d.bx:0);this.brk=0;const rb=this.rb;this.rb=null;this.gl=null;
    const used=Math.min(clamp((brk?6:len)*(1+gauss()*.33),3,24),this.clock);this.tick(used);const shotclock=used>20;
    if(late&&left<28&&T.foul3&&0)return;
    // global edges: coach, home floor, chemistry, talent, IQ
    const cq=((s.coach?.off??70)-75)*.0006-((d.coach?.def??70)-75)*.0006,hm=(o===0?1:-1)*this.home*.5*(1+this.riv*.004),ch=((s.S.chem??60)-(d.S.chem??60))*.0003,tal=(s.av.ov-d.av.ov)*.0021,iqe=(s.iq-d.idq)*.0011;
    const zn=this.zn=!brk&&rnd()*100<Dt.zone,prs=!brk&&rnd()*100<Dt.press;
    const G=cq+hm+ch+tal+iqe+s.adj-d.adj+s.go-d.gd+(s.mot||0)-(d.mot||0)*.5+d.gme-(this.riv*.00012)-clamp(diff,-25,25)*.0016-(T.tempo-50)*.00012+(prs?.02-(d.fam.press-50)*.0004:0)+(zn?.008-(d.fam.zone-50)*.0007-(d.iq-70)*.0006:0);
    if(prs)for(const x of d.five)x.e=Math.max(25,x.e-.25);
    this.cv=null;let ak=brk?'brk':null,cvk=null;
    for(let tries=0;tries<4;tries++){
      let go=false;if(this.unsw)this.unmis();
      // non-shooting fouls
      if(tries===0&&rnd()<.095+this.riv*.0004)this.foul(1-o,d.five[choose(d.fw)]);
      if(rnd()<.034+(d.tf>16?.02:0)){const y=d.five[choose(d.fw)],k=choose(s.uw);this.foul(1-o,y);if(this.fts(o,s.five[k],2))break;if(!this.reb(o,.13))break;continue}
      const tb=.152-(s.iq-d.iq*.35-46)*.0017-(s.av.hnd-72)*.0009+(d.av.stl-72)*.0014+(prs?.045+(d.fam.press-50)*.0006:0)+(T.tempo-50)*.00015-tal*.4-hm*.4+d.gmt;
      if(brk&&tries===0){ // transition: who brings it, who runs where, what the defense takes away
        const ri=rb?s.five.indexOf(rb):-1,H=ri>=0?rb.A[5]:0,own=ri>=0&&(ri===s.bi||T.grab==='all'||((T.grab==='good'||T.lm==='flow')&&H>=(T.lm==='flow'?62:70))),c=own?ri:s.bi,C=s.five[c],hd=C.A[5]*.75+C.A[18]*.25;
        if(!own&&rnd()<.2+(Dt.trd==='press'?.14:0)){brk=false;continue}
        if(rnd()<clamp(tb*.6+Math.max(0,73-hd)*.0085+(Dt.trd==='press'?.05:Dt.trd==='stop'?.012:0),.03,.5)){this.tov(o,C,.68);break}
        const w=s.lw.slice();w[c]*=1.1;if(Dt.trd==='stop')w[c]*=.6;s.ln.forEach((q,j)=>{if(j<w.length&&((Dt.trd==='paint'&&q==='rim')||(Dt.trd==='match'&&(q==='corner'||q==='trail'))))w[j]*=.55});
        const k=choose(w),x=s.five[k],q=s.ln[k],e=G+(s.fam.trans-d.fam.trans)*.0022-(d.av.spd-s.av.spd)*.001+(k!==c?(C.A[6]-70)*.0009:0)+(Dt.trd==='press'?.035:0)+s.bsp;
        if(q==='corner'||q==='trail'){const th=rnd()<this.t3(x,.2);go=this.shoot(o,k,th?3:'rim',e+(th?.022+(Dt.trd==='paint'||Dt.trd==='stop'?.022:-.012):.03),c,.9,q==='corner'?'Fast break, corner:':'Trailing the break:')}
        else if(q==='rim'&&k!==c)go=this.shoot(o,k,'rim',e+.075+(x.A[15]-74)*.0018+(Dt.trd==='paint'?-.05:.01),c,.95,'Lob on the break:');
        else{const th=rnd()<this.t3(x,-.15);go=this.shoot(o,k,th?3:'rim',e+(Dt.trd==='stop'?.01:Dt.trd==='paint'?.02:.055),-1,.4,'Fast break:')}
      }else{
        const a=(late&&Math.abs(diff)<7&&T.goto&&s.five.some(x=>x.p.id===T.goto)&&rnd()<.5)?'goto':shotclock&&rnd()<.35?'iso':AKS[choose(s.mh)],act=a==='goto'?'pnr':a;if(!ak)ak=act;
        if(tries===0){ // walking it up is a skill too
          const c=rb&&T.grab==='all'&&s.five.includes(rb)&&rnd()<.5?rb:s.five[s.bi],hd=c.A[5]*.8+c.A[18]*.2;if(hd<69&&rnd()<(69-hd)*(prs?.0085:.0036)){this.tov(o,c,.6);break}}
        let k=choose(s.ah[act]);if(a==='goto')k=s.five.findIndex(x=>x.p.id===T.goto);const cs=zn?CS0:d.cs;if(cs.sw>0&&(act==='post'||act==='iso')&&rnd()<cs.sw*.8)this.mis(o,k,act);
        const x=s.five[k],D=d.five[d.m[k]]||d.five[0],fo=(s.fam[act]-55)*.0008-(s.ht[k]&&s.ht[k]!=='avoid'?.004:0),V=x.vs,dc=x.I.dec==='kick'?.13:x.I.dec==='fin'?-.13:0,fp=D.I.bp==='full'?.014+(D.A[10]-70)*.0006-Math.max(0,x.A[5]-D.A[12])*.0008:0;if(D.I.bp==='full')D.e=Math.max(25,D.e-.4);if(V){if(V.deny==='deny')D.e=Math.max(25,D.e-.25);if(V.drv==='weak'&&rnd()<(.016+Math.max(0,74-x.A[5])*.001)*d.xq){this.tov(o,x);break}}if(fp>0&&rnd()<fp){this.tov(o,x,.8);break}
        if(act==='pnr'){
          const w=s.sh.slice();w[k]=0;const sc=choose(w),y=s.five[sc],Y=d.five[d.m[sc]]||d.five[4];
          const yv=y.vs,c=zn?null:(V&&V.hc)||(yv&&yv.sc)||(shotclock?Dt.pr.late:y.A[3]>=71&&y.p.t3>.33?Dt.pr.pop:x.A[3]>=74&&x.p.t3>.3?Dt.pr.sh:y.A[0]>=84?Dt.pr.ro:Dt.pr.dr);this.cv=c;cvk=cvk||c;
          const X=c?CX[c]:[0,0,.04,0,-.01,-.01,0,0];let ex=0;
          if(c){ex=wsum(Y.A,COVB[c])*.44+wsum(D.A,COVG[c])*.28+d.iq*.28-70-(s.av.ov-70)*.55;
            if(c==='switch')ex-=clamp((y.A[1]*.6+y.A[16]*.4-D.A[16]-10)*.12,0,5)+clamp((x.A[14]-Y.A[14]-10)*.13,0,5);
            if(c==='under')ex-=clamp((x.A[3]-70)*.45,-4,9);if(c==='drop')ex-=clamp((x.A[2]*.5+x.A[3]*.5-78)*.2,0,4);if(c==='blitz')ex-=clamp((y.A[6]-66)*.18,0,4);
            if(Y.dj==='rim'&&c!=='drop')ex-=2.5;if(s.ht[sc]==='pnr')ex+=clamp((wsum(Y.A,COVB[c])-68-(s.av.ov-70)*.55)*.9,-14,12)}
          const e=G+fo-ex*.0034+(c?Y.th[c]+D.th[c]*.4:0)-(c?(d.fam[c]-55)*.0009:0)+(x.A[18]-72)*.0009+(y.A[7]-74)*.0006;
          if(rnd()<clamp(tb+X[7]-(x.A[5]*.5+x.A[18]*.5-74)*.0016+(c==='blitz'||c==='hedge'?ex*.0009:0),.04,.3)){this.tov(o,rnd()<.8?x:y);break}
          const ro=clamp(.24+X[1]+(y.A[0]-76)*.004+(x.A[6]-74)*.003+(y.r.s?.03:0)+(y.I.rl==='roll'||y.I.rl==='slip'?.04:0)+dc*.3-(V&&V.drv==='home'?.03:0),.06,.55),ki=clamp(.24+X[2]+(x.A[6]-74)*.004-(x.v-1)*.25+dc*.7+(V?V.drv==='wall'?.07:V.drv==='home'?-.08:0:0),.04,.58),r=rnd();
          const lab=this.live&&(c?`Pick and roll, ${COV[c].n.toLowerCase()}:`:'Pick and roll vs zone:');
          if(r<ro){const rl=y.I.rl,sl=rl==='slip'?(c==='switch'||c==='hedge'||c==='blitz'?.024:c==='drop'?-.016:0):0,srv=c==='hedge'||c==='blitz'?.0042:c==='step'||c==='ice'?.0028:rl==='short'?.0022:0;if(srv&&rl!=='pop'&&rnd()<(rl==='short'?.92:rl==='roll'||rl==='slip'?.25:c==='step'||c==='ice'?.5:.85)){ // the big catches at the free-throw line, four against three
              const sr=srA(y.A),ee=e+X[5]+(sr-69-(s.av.ov-70)*.6)*srv,lb=lab&&lab+' short roll,';if(rnd()<clamp((66-sr)*.006,0,.16)){this.tov(o,y);break}
              if(rnd()<clamp(.42+(y.A[6]-68)*.008,.15,.7)){const kw=s.kw.slice();kw[sc]=0;kw[k]*=.5;const j=choose(kw);go=this.shoot(o,j,rnd()<this.t3(s.five[j],.25)?3:'rim',ee+.014,sc,.92,lb&&lb+' kick-out,')}
              else go=this.shoot(o,sc,rnd()<.7?'rim':'mid',ee,k,.9,lb)}
            else{const pop=y.p.t3>.05&&rnd()<clamp(y.p.t3+(y.r.pop||0)*.6+(c==='drop'?.05:0)+(rl==='pop'?.55:rl==='roll'||rl==='slip'?-.8:0),0,.95);go=this.shoot(o,sc,pop?3:rnd()<(rl==='roll'?.93:.84)?'rim':'mid',e+X[5]+(pop?.01:.012)+(pop?0:sl),k,.93,lab)}}
          else if(r<ro+ki){const kw=s.kw.slice();kw[k]=0;kw[sc]*=.4;const j=choose(kw),z=s.five[j];go=this.shoot(o,j,rnd()<this.t3(z,.24)?3:rnd()<.6?'rim':'mid',e+X[6]+.012+this.kb(x)+(j!==k?(x.A[6]-74)*.0006:0),k,.86,lab)}
          else{const th=rnd()<this.t3(x,-.04+(c==='under'?.1:c==='drop'?.03:0)),rm=rnd()<clamp(.5+(x.A[0]-x.A[2])*.012+X[4]*4,.2,.85);go=this.shoot(o,k,th?3:rm?'rim':'mid',e+(th||!rm?X[3]:X[4])-.012,-1,.14,lab)}
        }else if(act==='stag'){
          const g=Dt.stg,w=s.scw.slice();w[k]=0;const y=s.five[choose(w)];
          let ex=(g==='chase'?D.A[17]*.35+D.A[14]*.3+D.A[12]*.35:g==='switch'?d.av.per*.6+d.av.spd*.4:g==='top'?D.A[12]*.5+D.A[18]*.5:D.A[18]*.5+D.A[12]*.5)-70-(s.av.ov-70)*.55;
          const e=G+fo+cs.dp*.012-cs.sw*.015-ex*.0018-(d.fam.stgd-55)*.0008+(y.A[7]-74)*.0009+(x.A[17]-74)*.0006;
          if(g==='chase')D.e=Math.max(25,D.e-.35);x.e=Math.max(25,x.e-.25);
          if(rnd()<clamp(tb-.02,.03,.25)){this.tov(o,rnd()<.5?x:s.five[choose(s.pw)]);break}
          if(g==='top'&&rnd()<.35)go=this.shoot(o,k,'rim',e+.03,-1,.85,'Backdoor against the top-lock:');
          else if(rnd()<.16)go=this.shoot(o,s.five.indexOf(y),'rim',e+.015,k,.8,'Slip out of the stagger:');
          else{const th=rnd()<this.t3(x,.16+(g==='gap'?.1:g==='top'?-.15:0));go=this.shoot(o,k,th?3:rnd()<.4?'rim':'mid',e+(g==='gap'&&th?.022:g==='top'?-.012:.004),-1,.9,'Off the stagger:')}
        }else if(act==='post'){
          const g=(V&&V.post)||Dt.psd,ex=(g==='front'?d.iq-70:0)-(s.av.ov-70)*.2+(d.fam.postd-55)*.3,e=G+fo-ex*.0016+(x.A[1]-78)*.0004;
          if(rnd()<clamp(tb+(g==='dbl'?.035:g==='front'?.025:0)-.01-(x.A[6]-68)*.0012,.03,.3)){this.tov(o,x);break}
          if(rnd()<(g==='dbl'?.62:.25)+(x.A[6]-70)*.004-(x.v-1)*.3+dc){const kw=s.kw.slice();kw[k]=0;const j=choose(kw);go=this.shoot(o,j,rnd()<this.t3(s.five[j],.22)?3:'rim',e+(g==='dbl'?.034:.004)+(x.A[6]-70)*.0008,k,.88,'Kick-out from the post:')}
          else go=this.shoot(o,k,rnd()<.82?'post':'mid',e+(g==='dbl'?-.05:g==='front'?-.015:0),-1,.42,'Post-up:');
        }else if(act==='iso'){
          const e=G+fo-(D.A[12]*.6+D.A[14]*.2+D.A[16]*.2-(x.A[5]*.5+x.A[14]*.25+x.A[2]*.25))*.0022-.03-(shotclock?.02:0)-cs.dp*.008;
          if(rnd()<clamp(tb-.01,.03,.25)){this.tov(o,x);break}
          if(rnd()<.2+(x.A[6]-74)*.004-(x.v-1)*.3+dc){const kw=s.kw.slice();kw[k]=0;const j=choose(kw);go=this.shoot(o,j,rnd()<this.t3(s.five[j],.2)?3:'rim',e+.03+this.kb(x),k,.85,'Out of the isolation:')}
          else{const th=rnd()<this.t3(x,-.02);go=this.shoot(o,k,th?3:rnd()<clamp(.45+(x.A[0]-x.A[2])*.012,.15,.85)?'rim':'mid',e,-1,.06,'Isolation:')}
        }else if(act==='cut'){
          let hb=0,hs=-1;for(let j=0;j<s.five.length;j++){if(j===k)continue;const v=s.five[j].A[6]*.6+s.five[j].A[18]*.4+12*rIs(s.five[j].r,'hub');if(v>hs){hs=v;hb=j}}
          const e=G+fo*1.25+cs.hb*.012-cs.sw*.004+(hs-74)*.0012-(d.iq-70-(s.av.ov-70)*.6)*.0014-(d.fam.help-55)*.0007+.004;
          if(rnd()<clamp(tb+.012-(s.av.pas-70)*.0014,.03,.28)){this.tov(o,rnd()<.5?x:s.five[hb]);break}
          const th=rnd()<this.t3(x,-.08);go=this.shoot(o,k,th?3:rnd()<.8?'rim':'mid',e+(th?.008:.014),hb,.92,th?'Handoff:':'Backdoor cut:');
        }else{
          const ex=(D.A[12]*.6+D.A[14]*.4)-(x.A[5]*.5+x.A[14]*.5)+(d.fam.help-55)*.25+(Dt.help-50)*.05,e=G+fo-ex*.0017+(s.sp-2.7)*.004+cs.hb*.01-cs.dp*.004;
          if(rnd()<clamp(tb+.004,.03,.26)){this.tov(o,x);break}
          if(rnd()<.42+(x.A[6]-74)*.005-(x.v-1)*.3+dc*1.2+(V?V.drv==='wall'?.1:V.drv==='home'?-.12:0:0)){const kw=s.kw.slice();kw[k]=0;const j=choose(kw);go=this.shoot(o,j,rnd()<this.t3(s.five[j],.24)?3:rnd()<.7?'rim':'mid',e+.012+this.kb(x)+(Dt.help-50)*.0004,k,.88,'Drive and kick:')}
          else{const th=rnd()<this.t3(x,-.3);go=this.shoot(o,k,th?3:rnd()<.76?'rim':'mid',e-.006,-1,.16,'Drive:')}
        }
      }
      if(!go)break;const more=Math.min(this.clock,4+rnd()*7);if(this.clock<=1)break;this.tick(more);brk=false;
    }
    if(this.unsw)this.unmis();this.harm();if(this.over)return;
    if(ak){const r=s.ro[ak]=s.ro[ak]||[0,0];r[0]++;r[1]+=this.pp;const dk=zn?'zone':cvk||(prs?'press':null);if(dk){const q=d.rd[dk]=d.rd[dk]||[0,0];q[0]++;q[1]+=this.pp}}
    this.poss=1-o;if(this.live)this.margin.push([this.t,this.s[0].score-this.s[1].score]);
    for(const z of this.s){if(z.adj)z.adj*=.93;const y=this.s[1-z.i];if(y.run>=10&&z.to>0&&z.auto2!==false&&rnd()<.5)this.timeout(z.i)}
    if(this.clock<=0.5)this.endQ();else if(this.t-this.lastSub>100){this.lastSub=this.t;for(const i of[0,1]){if(this.s[i].auto)this.subs(i);this.prep(i)}this.match()}
  }
  shot(o,x,v,hit,kind){if(!this.live)return;let r,a;if(v===3){r=6.9+rnd()*1.3;a=(rnd()-.5)*2.7;if(rnd()<.25)a=(rnd()<.5?-1:1)*1.5}else if(kind!=='mid'){r=rnd()*(kind==='post'?2.6:1.8);a=(rnd()-.5)*3}else{r=2.5+rnd()*3.6;a=(rnd()-.5)*2.6}this.shots.push({o,x:1.6+Math.cos(a)*r,y:7.5+Math.sin(a)*r,hit,id:x.p.id,v})}
  tick(sec){this.t+=sec;this.clock-=sec;for(const s of this.s){const hd=.93+s.tac.tempo*.0019+this.riv*.0012;for(const x of s.e){if(x.on){x.b[B.min]+=sec;x.e=Math.max(25,x.e-sec*.0205*hd*(1.55-x.p.a[17]*.0085))}else x.e=Math.min(100,x.e+sec*.026)}}}
  /* knocks happen during the game, and somebody has to step in */
  harm(){if(this.o.noinj)return;for(const s of this.s)for(const x of s.five){if(x.out||rnd()>.0000864*this.prn(x)*(1+Math.max(0,78-x.e)*.028))continue;x.out=x.hurt=true;this.hurt.push({i:s.i,id:x.p.id});this.say(s.i,'foul',`${nm(x.p)} is hurt and leaves the game`,x);this.subs(s.i);this.prep(s.i);this.match();return}}
  prn(x){return typeof prone==='function'?prone(x.p):1}
  trouble(x){if(x.out)return true;const f=x.b[B.pf],pol=this.s.find(s=>s.e.includes(x))?.tac.ftr||'';if(f<2||pol==='play')return false;const k=this.fiba?0:1;if(this.q<=2)return pol==='strict'?f>=2:this.q===1?f>=2:f>=3||(f===2&&x.ftq===1&&this.clock>this.qlen*.6);if(this.q===3)return f>=4+k;return this.q===4&&f>=4+k&&this.clock>300}
  /* who fills the shoes of a man who is out or in foul trouble: the named backup, or the best free body, also from outside the rotation */
  cover(i){const s=this.s[i],left=Math.max(60,this.total-this.t);for(const x of s.e){const tr=x.tg>0&&this.trouble(x);if(!tr){if(x.cov&&!x.out){x.cov.y.tg=Math.max(x.cov.y.b[B.min],x.cov.y.tg-x.cov.r*.5);x.cov=null}continue}if(x.cov)continue;
      const until=x.out?left:Math.max(60,this.q<=2?this.total/2-this.t:this.q===3?this.clock+this.qlen*.5:this.clock-300),r=Math.max(0,x.tg-x.b[B.min])*Math.min(1,until/left);if(r<75)continue;
      const c=s.e.filter(y=>y!==x&&!y.out&&!this.trouble(y)),pk=s.bk[x.p.id];let b=c.find(y=>y.p.id===pk),bs=-1e9;if(!b)for(const y of c){const v=y.p.ov+slotFit(y.p,PI[x.p.pos])*.8-Math.max(0,(y.tg+r)/60-(this.fiba?31:36))*1.6-y.tg/60*.22-(100-y.e)*.05;if(v>bs){bs=v;b=y}}if(!b)continue;
      const was=b.tg;b.tg+=r;x.cov={y:b,r};const why=x.hurt?'is hurt':x.out?'has fouled out':`has ${x.b[B.pf]} fouls`;this.nt.push({i,q:this.q,x:x.p.id,y:b.p.id,why,nw:was<=0?1:0});this.say(i,'sub',`${nm(x.p)} ${why}. ${nm(b.p)} takes his minutes${was<=0?', from outside the rotation':''}`)}}
  subs(i){
    this.cover(i);
    const s=this.s[i],el=this.t,m=Math.abs(this.s[0].score-this.s[1].score),close=this.q>=4&&this.clock<270&&m<14,blow=this.q>=4&&this.clock<240&&m>22;
    if(s.e.filter(x=>!x.out).length<5)for(const x of s.e)if(x.out&&s.e.filter(y=>!y.out).length<5){if(x.hurt&&s.e.some(y=>y.out&&!y.hurt))continue;x.out=x.hurt=false}
    /* the man you named to guard somebody plays when he plays */
    let gs=null;if(s.tac.vs)for(const id in s.tac.vs){const g=s.tac.vs[id].g;if(g){const z=this.s[1-i].e.find(y=>y.p.id===id);if(z&&!z.out)(gs=gs||{})[g]=z}}
    const val=x=>{let v;const need=x.tg-x.b[B.min];if(close)v=x.p.ov*1.1+(x.e-70)*.12+(x.tg>0?4:-30)+(s.cl==='start'&&s.start.includes(x.p.id)?14:0);else if(blow)v=80-x.tg/60;else v=40+(x.tg*(el+120)/this.total-x.b[B.min])/60*4.6+need/60*.5+(x.e-75)*.24+(x.tg<=0?-60:0)+x.p.ov*.18;const pf=x.b[B.pf];if(!close&&pf>=this.q+1&&pf<this.maxf)v-=9*(pf-this.q);if(!close&&x.b[B.pf]>1&&this.trouble(x))v-=70;if(x.on)v+=5;if(gs&&!close&&x.b[B.pf]<4){const z=gs[x.p.id];if(z)v+=z.on?7:-3}return v};
    const c=s.e.filter(x=>!x.out).map(x=>({x,v:val(x)})),five=[],us=new Set(),cf=s.S.cf,fr=y=>s.S.frn.has(y.x.p.id);let nf=0;
    for(const sl of [4,0,3,1,2]){let b=null,bs=-1e9;for(const y of c){if(us.has(y)||cf&&nf>=cf&&fr(y))continue;const v=y.v+slotFit(y.x.p,sl)*1.1;if(v>bs){bs=v;b=y}}if(b){us.add(b);five.push(b.x);if(cf&&fr(b))nf++}}
    for(const y of c)if(five.length<5&&!us.has(y)){us.add(y);five.push(y.x)}
    this.setFive(i,five)}
  setFive(i,five){const s=this.s[i],inn=five.filter(x=>!s.five.includes(x)),out=s.five.filter(x=>!five.includes(x));if(!inn.length)return;for(const x of s.e)x.on=five.includes(x);s.five=[...five];this.sortFive(s);this.prep(i);if(this.s[1-i].m)this.match();this.say(i,'sub',`${s.S.name}: ${inn.map(x=>nm(x.p)).join(', ')} in for ${out.map(x=>nm(x.p)).join(', ')}`)}
  timeout(i){const s=this.s[i];if(s.to<=0||this.over)return false;s.to--;for(const y of this.s)for(const x of y.five)x.e=Math.min(100,x.e+3);this.s[1-i].run=0;s.adj=.02+((s.coach?.ovr??75)-75)*.0004;this.say(i,'to',`Timeout ${s.S.name}`);this.prep(0);this.prep(1);this.match();return true}
  endQ(){
    for(const s of this.s){s.tf=0;s.adj=0;for(const x of s.e)x.e=Math.min(100,x.e+(this.q===2?14:4))}
    this.say(0,'q',this.q<=4?`End of quarter ${this.q}`:`End of overtime ${this.q-4}`);
    if(this.q>=4&&this.s[0].score!==this.s[1].score){this.over=true;return}
    this.q++;this.clock=this.q>4?300:this.qlen;if(this.q>4)this.total+=300;this.poss=(this.q%2)?this.first:1-this.first;this.lastSub=this.t;
    for(const i of[0,1]){this.qs[i][this.q-1]=0;if(this.s[i].auto)this.subs(i);this.prep(i)}this.match()}
  run(){let g=0;while(!this.over&&g++<900)this.step();return this}
  box(){return this.s.map(s=>s.e.filter(x=>x.b[B.min]>0).map(x=>({id:x.p.id,b:Array.from(x.b,(v,i)=>i===0?Math.round(v/6)/10:v),gs:s.start.includes(x.p.id)})))}
}
function fixRot(rot,ps,tac){ // patch a manual rotation around absences without touching the saved plan
  const r={start:rot.start.filter(id=>ps.some(p=>p.id===id)),mins:{...rot.mins}};let lost=0;for(const id in r.mins)if(!ps.some(p=>String(p.id)===String(id))){lost+=r.mins[id];delete r.mins[id]}
  for(const id of rot.start)if(!r.start.includes(id)&&rot.bk&&rot.bk[id]&&r.start.length<5&&!r.start.includes(rot.bk[id])&&ps.some(p=>p.id===rot.bk[id])){const b=rot.bk[id],g=Math.max(0,Math.min(lost,(rot.mins[id]||24)-4,34-(r.mins[b]||0)));r.start.push(b);r.mins[b]=(r.mins[b]||0)+g;lost-=g}
  while(r.start.length<5){const c=ps.filter(p=>!r.start.includes(p.id)).sort((a,b)=>(r.mins[b.id]||0)+b.ov*.3-(r.mins[a.id]||0)-a.ov*.3)[0];if(!c)break;r.start.push(c.id);r.mins[c.id]=Math.max(r.mins[c.id]||0,18)}
  const c=ps.filter(p=>(r.mins[p.id]||0)<30).sort((a,b)=>b.ov-a.ov);for(const p of c){if(lost<=0)break;const g=Math.min(lost,10,34-(r.mins[p.id]||0));if(g>0){r.mins[p.id]=(r.mins[p.id]||0)+g;lost-=g}}
  return r}
const NOI=Object.freeze({});
/* how many things on a player’s sheet differ from what comes naturally */
const planN=(p,pl)=>{let n=0;if(pl.role&&pl.role!==(p.nr||(p.nr=natural(p))))n+=1.5;if(pl.role2&&pl.role2!=='none')n+=1;if(pl.vol&&pl.vol!=='norm')n+=.5;if(pl.dj&&pl.dj!=='std')n+=.7;for(const k in INS)if(pl[k])n+=.6;return n};
const pir=b=>b[B.pts]+b[B.orb]+b[B.drb]+b[B.ast]+b[B.stl]+b[B.blk]-b[B.tov]-(b[B.a2]-b[B.m2])-(b[B.a3]-b[B.m3])-(b[B.fa]-b[B.fm])-b[B.pf]*.5;
