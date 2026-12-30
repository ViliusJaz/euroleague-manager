load('ab.js');const n=3000,b=(m,h='E-RED',a='E-ZAL',o)=>games(h,a,m,n,o)[0];
const mot=v=>(H,A)=>{};function gm(v,opt){let d=0;for(let i=0;i<n;i++){const G=new W.Game(W.side(W.T('E-RED'),null),W.side(W.T('E-ZAL'),null),{neutral:1,noinj:1});G.s[0].mot=v;while(!G.over)G.step();d+=G.s[0].score-G.s[1].score}return d/n}
const z=gm(0);print('base',z.toFixed(2),'new coach peak .0185:',(gm(.0185)-z).toFixed(2),'one ego .0026:',(gm(.0026)-z).toFixed(2),'tension 60:',(gm(-.0072)-z).toFixed(2));
const T8=()=>W.roster('E-RED').sort((a,b)=>b.ov-a.ov).slice(0,9),nr=p=>p.nr||(p.nr=W.natural(p));const best=(p)=>Object.keys(W.ROLE).filter(r=>r!==nr(p)).sort((a,b)=>W.roleScore(p,b)-W.roleScore(p,a));
const set=(f,w)=>H=>{for(const p of T8())H.tac.plans[p.id]={lr:1,role2:f(p),r2w:w}};
const none=b(set(()=>'none'));print('one job only',none.toFixed(2));for(const w of['mix','star','bench','late'])print('best second role',w,(b(set(p=>best(p)[0],w))-none).toFixed(2),'worst',(b(set(p=>best(p).slice(-1)[0],w))-none).toFixed(2));
const f=b((H)=>{const L=T8();H.fd=[{a:L[0].id,b:L[1].id,l:2}]});print('feud lvl2 between two best',(f-b()).toFixed(2));
// court rule check
let v=0,g=0;for(const[h,a,l]of[['E-IST','E-ULK','BSL'],['E-TEL','E-HTA','ISR'],['JP-RYU','JP-CHI','BLG'],['E-ZAL','D-254','LKL'],['E-MAD','E-BAR','ACB'],['E-OLY','E-PAN','GBL']]){if(!W.T(h)||!W.T(a)){print('no',h,a);continue}for(const t of[h,a]){const D=W.dress(W.T(t),{lg:l,h:h,a:a,d:0});print(l,t,'dress',D.ps.length,'non-locals',D.ps.filter(p=>!W.isLoc(p,l,W.T(t))).length,'sit:',D.sat.map(p=>p.l).join(','))}
 if(['BSL','ISR','BLG'].includes(l))for(let i=0;i<30;i++){const G=new W.Game(W.side(W.T(h),{lg:l,h,a,d:0}),W.side(W.T(a),{lg:l,h,a,d:0}),{});while(!G.over){G.step();for(const s of G.s){g++;if(s.five.filter(x=>s.S.frn.has(x.p.id)).length>s.S.cf)v++}}}}print('floor rule broken',v,'of',g);
