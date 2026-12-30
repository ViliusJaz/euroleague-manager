load('ab.js');const f=x=>((x>=0?'+':'')+x.toFixed(1));const N=3500;
// mid-season reference
for(const t of Object.values(W.S.t)){for(const k in t.fam)t.fam[k]=66;for(const p of W.roster(t.id)){W.knowOf(p,t);p.sk=84}}
const R=(id)=>W.roster(id).filter(p=>!p.inj).sort((a,b)=>b.ov-a.ov);
const go=(l,h,a,setup,mut)=>{const u=setup?setup():null;const r=games(h,a,mut,N);if(u)u();return print(l,f(r[0]))||r[0]};
const setK=(L,v)=>()=>{const o=L.map(p=>p.sk);L.forEach(p=>p.sk=v);return()=>L.forEach((p,i)=>p.sk=o[i])};
for(const id of['E-MAD']){const L=R(id);print(id,L.slice(0,8).map(p=>p.l+p.ov).join(' '));go(' normal',id,'E-PAN');go(' best player new (35)',id,'E-PAN',setK([L[0]],35));go(' 3 of top 8 new',id,'E-PAN',setK([L[0],L[3],L[5]],35));go(' everybody new',id,'E-PAN',setK(L,35));go(' everybody half (60)',id,'E-PAN',setK(L,60));go(' chem 30',id,'E-PAN',()=>{const t=W.T(id),c=t.chem;t.chem=30;return()=>t.chem=c});go(' chem 90',id,'E-PAN',()=>{const t=W.T(id),c=t.chem;t.chem=90;return()=>t.chem=c});
 go(' morale 25',id,'E-PAN',()=>{const o=L.map(p=>p.mo);L.forEach(p=>p.mo=25);return()=>L.forEach((p,i)=>p.mo=o[i])});go(' sys fully rehearsed 90',id,'E-PAN',()=>{const t=W.T(id),o={...t.fam};for(const k in t.fam)t.fam[k]=90;return()=>Object.assign(t.fam,o)});
}
