const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let m=1;m<=49;m++){
 const a=camera(m);assert.ok(a.N>=a.lower&&a.N<=2**m);
 if(m<=20){
  const bins=new Set();
  for(let j=1;j<=a.k;j++){
   const d=Math.min(j*j,m);
   for(let t=0;t<=2**(d-j);t++)bins.add(t*2**(m-d));
  }
  assert.equal(a.N,bins.size);
 }
}
assert.equal(camera(16).lower,4097);
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
