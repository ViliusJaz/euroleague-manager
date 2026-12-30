load('tw.js');const J=W;J.newWorld(DATA,'E-ZAL');const pl=Object.values(J.S.p);
const top=(f,n=8)=>pl.filter(p=>p.tm&&f(J.T(p.tm))).sort((a,b)=>b.ov-a.ov).slice(0,n).map(p=>p.l+' '+p.ov).join(', ');
print('E',top(t=>t.lg==='E',14));print('U',top(t=>t.lg==='U'));for(const l of['CBA','BLG','NBL','G'])print(l,top(t=>t.d===l||t.lg===l,6));
const run=(id,tm)=>{for(let i=0;i<250;i++){const S=J.S;S.stop=null;S.ask=null;S.fired=false;J.agmFix(1);J.playDay()}};
const V=pl.filter(p=>p.l==='Vezenkov')[0];V.tm='N-POR';V.un=2028;V.sal=8000;V.lo=null;delete V.lo;J.W2&&0;W.index();
run();const s=(p,l)=>{const z=p.st[l];return z&&z.g?`${p.l} ${p.ov} ${z.g}g ${(z.b[0]/z.g).toFixed(0)}m ${(z.b[1]/z.g).toFixed(1)}p`:p.l+' -'};
print('Vezenkov in the NBA:',s(V,'N'));
const L=Object.values(J.S.p).filter(p=>p.st&&p.st.E&&p.st.E.g>20).sort((a,b)=>b.st.E.b[1]/b.st.E.g-a.st.E.b[1]/a.st.E.g);print(L.slice(0,14).map(p=>s(p,'E')).join(' | '));
print('NBA',Object.values(J.S.p).filter(p=>p.st&&p.st.N&&p.st.N.g>30).sort((a,b)=>b.st.N.b[1]/b.st.N.g-a.st.N.b[1]/a.st.N.g).slice(0,6).map(p=>s(p,'N')).join(' | '));
print(J.table('E').map(t=>t.sh+' '+JSON.stringify(J.S.tb.E[t.id]).slice(0,30)).join('; '))
