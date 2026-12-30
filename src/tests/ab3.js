load('ab.js');const A=arguments;const N=2500,f=x=>((x>=0?'+':'')+x.toFixed(1)).padStart(5);
const [me,op,nm]=A;const R=id=>W.roster(id).filter(p=>!p.inj).sort((a,b)=>b.ov-a.ov);const p=R(op).find(q=>q.l===nm);const b=games(me,op,null,N*2);
const O={clo:['hard','leave'],drv:['wall','weak','home'],post:['dbl','front'],deny:['deny','let'],phys:['phys'],hc:['switch','blitz','under'],atk:['pnr','iso','post','foul','space','avoid']};let out=`${op} ${nm} ${p.pos} ${p.ov} u${p.u} t3 ${p.t3} thr${p.a[3]} fin${p.a[0]} pas${p.a[6]} per${p.a[12]} int${p.a[13]} blk${p.a[11]} spd${p.a[14]} ft${p.a[4]} hnd${p.a[5]}\n  `;
for(const k in O)for(const v of O[k]){const r=games(me,op,H=>{H.tac.vs={[p.id]:{[k]:v}}},N);out+=`${v}${f(r[0]-b[0])} | `}
const stop=R(me).filter(q=>['PG','SG','SF'].includes(q.pos)).slice(0,9).sort((a,b)=>b.a[12]-a.a[12]);for(const g of[stop[0],stop[stop.length-1]]){const r=games(me,op,H=>{H.tac.vs={[p.id]:{g:g.id}}},N);out+=`guard ${g.l}(${g.a[12]})${f(r[0]-b[0])} | `}
print(out);
