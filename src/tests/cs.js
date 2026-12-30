load('tw.js');W.newWorld(DATA,'E-ZAL');const S=W.S,me=W.me();const ok=(n,c,x)=>print(c?'ok  ':'FAIL',n,x??'');
// level + home direct
const f=(l)=>Object.values(S.p).find(p=>p.l===l&&p.tm);
const show=(p,c)=>{const t=W.T(c);const a=W.askEU(p,t);print(W.pn(p),p.ov,p.ct,W.T(p.tm).sh,'->',t.sh,'step',W.stepOf(p,t).toFixed(0),'home',W.homeOf(p,t),'ask',a,'interest at ask',W.interestEU(p,t,a,2,W.roleFor(p,t)))};
const v=f('Tubelis');for(const c of['E-ZAL','E-BAR','E-MIL','E-RMB'])if(W.T(c))show(v,c);
const lt=Object.values(S.p).filter(p=>p.ct==='LTU'&&p.tm&&p.tm!=='E-ZAL'&&W.isEU(W.T(p.tm))).sort((a,b)=>b.ov-a.ov).slice(0,5);for(const p of lt){show(p,'E-ZAL')}
// average interest by level step, same players
const E=Object.values(S.t).filter(t=>t.lg==='E'),U=Object.values(S.t).filter(t=>t.lg==='U');const avg=(from,to)=>{let s=0,n=0;for(const a of from)for(const p of W.roster(a.id).slice(0,8))for(const b of to){if(a===b||W.homeOf(p,a)||W.homeOf(p,b))continue;s+=W.interestEU(p,b,W.askEU(p,b),2,W.roleFor(p,b));n++}return(s/n).toFixed(1)};
print('interest at asked wage: EuroCup->EuroLeague',avg(U,E),'EL->EL',avg(E,E),'EL->EuroCup',avg(E,U));
// 2 clubs and offset
const p=W.roster(me.id).sort((a,b)=>b.ov-a.ov)[3],sal=p.sal,pay=W.payNet(me);W.release(p,me);ok('pay unchanged on release',W.payNet(me)===pay);
const bar=W.T('E-BAR');W.joinEU(p,bar,300,1,{});S.day++;ok('difference only',W.sevNet(me)===sal-300,W.sevNet(me));const p0=W.payNet(bar);W.release(p,bar);ok('second club owes',W.sevNet(bar)===300&&W.sevNet(me)===sal-300);
W.joinEU(p,W.T('E-MIL'),200,1,{});print('mine',W.sevNet(me),'bar',W.sevNet(bar),'total he gets',W.sevNet(me)+W.sevNet(bar)+200,'old',sal);
// NBA set-off
const ok2=W.T('N-OKC'),q=W.nbaStd(ok2).filter(p=>p.sal>9000&&p.un>2027)[0],pp=W.nbaPay(ok2);W.waive(q,ok2);ok('nba pay same after waive',Math.abs(W.nbaPay(ok2)-pp)<2);S.wv=[];delete q.wv;W.signNBA(q,W.T('N-CHA'),6000,2,'mle');print('payroll',pp,'->',W.nbaPay(ok2),q.l);
// coach
const c=W.coachOf(me);c.tc=1;S.fin={};W.sackCoach();ok('clause: one payment, nothing owed',!W.sevOf(me,'c').length&&S.fin['Coach contracts']<0,JSON.stringify(S.fin));
const k=S.c.filter(x=>!x.tm).sort((a,b)=>b.ov-a.ov)[5];W.hire(me,k,{y:3,tc:0});S.fin={};W.sackCoach();ok('no clause: owed',W.sevOf(me,'c')[0]?.sal===k.sal&&!S.fin['Coach contracts']);W.weekFinance();print(JSON.stringify(S.fin));
ok('AI coach vs rehire',W.sevOf(me,'c').length===1);W.hire(me,k,{y:1,tc:0});ok('rehired by me: debt gone',!W.sevOf(me,'c').length);
// listed, bid, sell
const z=W.roster(me.id).sort((a,b)=>b.ov-a.ov)[5];W.sellAt(z,0);let d=0;while(!S.inb.some(m=>m.act&&m.act.t==='bid'&&m.act.p===z.id)&&d++<60)W.saleDay();const m=S.inb.find(m=>m.act&&m.act.t==='bid'&&m.act.p===z.id);print('bid after',d,m&&m.txt);if(m){print(W.answerBid(m,true));ok('no list flag',!z.lst&&!S.inb.some(x=>x.act&&x.act.p===z.id))}
print(S.inb.slice(0,12).map(m=>m.ti+': '+m.txt).join('\n'));
