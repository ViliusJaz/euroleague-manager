load('tw.js');const cnt={};function run(mode){W.newWorld(DATA,'E-ZAL');const S=W.S;let clash=0,ult=0,res=[],peak=0;for(let i=0;i<262;i++){S.stop=null;S.ask=null;S.fired=false;const t=W.me();
 if(mode==='ego'&&S.day===0)W.roster('E-ZAL').sort((a,b)=>b.ov-a.ov).slice(0,3).forEach(p=>{p.ps.ego=92;p.ps.pro=45});
 if(mode==='ult'&&S.day>40&&S.day<180&&S.day%40===2)t.fp=95;
 if(mode==='lose')for(const p of W.roster('E-ZAL'))p.form=-6;
 for(const m of S.inb)if(m.act&&m.act.t==='dec'){const k=m.act.k;if(k==='clash')clash++;if(k==='ult')ult++;const o=k==='ult'?['bet','buy','sack','none'][ult%4]:k==='clash'?['both','cap','a','no','fine'][clash%5]:'coach';const a=m.act;if(o==='none')continue;const r=W.DEC[k].f(m,o);res.push(k+':'+o+' '+r.slice(0,60));if(m.act===a)m.act=null}
 W.playDay();peak=Math.max(peak,t.tens)}
 print('---',mode,W.me().w,W.me().l,'board',S.board|0,'clash',clash,'ult',ult,'peak tension',peak|0);res.slice(0,10).forEach(x=>print('  ',x));print('  inbox:',S.inb.filter(m=>/coach|dismiss|weeks|out!|Whist|cannot|right to/i.test(m.ti)).slice(0,8).map(m=>m.ti).join(' | '))}
run('ego');run('ult');run('lose');
// college moves in season, two years
W.newWorld(DATA,'E-RED');const S=W.S;let mv=0,out=0,prev={},small=[];for(let i=0;i<1100;i++){S.stop=null;S.ask=null;S.fired=false;S.inb.length=Math.min(S.inb.length,50);W.playDay();if(S.day>=0&&S.day<193){for(const p of Object.values(S.p)){const c=W.isCol(p)?p.x.sc:'';if(prev[p.id]!==undefined&&prev[p.id]!==c)(prev[p.id]&&c?mv++:out++);prev[p.id]=c}}else prev={};
 if(S.day===30){const T=Object.values(S.t).filter(t=>t.lg!=='G');const R=T.map(t=>W.roster(t.id).length);const y=Object.values(S.p).filter(p=>W.isCol(p)).length;const r=['E-RED','E-MAD','N-DAL'].map(t=>W.roster(t).sort((a,b)=>b.ov-a.ov).slice(0,8).reduce((s,p)=>s+p.ov,0)/8|0);let sh=0,n=0;for(const t of T){const R0=W.RULE[t.d];if(!R0)continue;n++;const loc=W.roster(t.id).filter(p=>W.isLoc(p,t.d,t)).length;if(loc<12-R0.f)sh++}print('season',S.season,'min roster',Math.min(...R),'avg',(R.reduce((a,b)=>a+b)/R.length).toFixed(1),'college',y,'top8',r.join('/'),'clubs short of locals',sh,'of',n,'players',Object.keys(S.p).length)}}
print('college school changes in season',mv,'other',out);
