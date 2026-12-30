load('tw.js');W.newWorld(DATA,'E-RED');
const clone=o=>JSON.parse(JSON.stringify(o));
function games(h,a,mut,n,o={}){let d=0,w=0,z={};for(let i=0;i<n;i++){const H=W.side(W.T(h),null),A=W.side(W.T(a),null);H.tac=clone(H.tac);A.tac=clone(A.tac);if(mut)mut(H,A);const G=new W.Game(H,A,{neutral:1,noinj:1,...o});let k=0;while(!G.over&&k++<2000)G.step();const s=G.s.map(x=>x.score);d+=s[0]-s[1];w+=s[0]>s[1];z.p=(z.p||0)+s[1]}return[d/n,w/n,z.p/n]}
globalThis.games=games;globalThis.clone=clone;
