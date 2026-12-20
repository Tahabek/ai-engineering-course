// Tests de comportement des trois laboratoires (Node.js, sans réseau ni dépendance).
const fs = require("node:fs"), vm = require("node:vm"), assert = require("node:assert/strict");
const path=require("node:path");
function lab(name,initial){
 const objects={}; const canvas=new Proxy({}, {get:(t,k)=>t[k]??(()=>{}),set:(t,k,v)=>(t[k]=v,true)});
 const make=(id)=>({id,value:initial[id]??"",checked:false,disabled:false,textContent:"",innerHTML:"",listeners:{},children:[],width:900,height:270,addEventListener(e,fn){this.listeners[e]=fn},append(...x){this.children.push(...x)},replaceChildren(){this.children=[]},getContext(){return canvas}});
 const document={getElementById(id){return objects[id]??=(make(id))},createElement(tag){return make(tag)}};
 const src=fs.readFileSync(path.join(__dirname,"../docs/assets/labs",name+".html"),"utf8").match(/<script>([\s\S]*?)<\/script>/)[1];
 vm.runInNewContext(src,{document,console,Math,Number});
 return {get:document.getElementById,fire(id,event){objects[id].listeners[event]();}};
}
let x=lab("seuil",{threshold:".5"});
assert.equal(x.get("tp").textContent,7);assert.equal(x.get("fp").textContent,3);assert.equal(x.get("fn").textContent,3);assert.equal(x.get("tn").textContent,7);
x.get("threshold").value="1";x.fire("threshold","input");assert.equal(x.get("tp").textContent,0);assert.equal(x.get("fn").textContent,10);
let y=lab("retrieval",{query:"0",k:"2"});
assert.match(y.get("context").textContent,/D1/);y.get("query").value="3";y.fire("query","input");assert.match(y.get("status").textContent,/Abstention/);
let z=lab("agent",{task:"write"});for(let i=0;i<4;i++)z.fire("next","click");assert.match(z.get("state").textContent,/refusée/);z.fire("reset","click");z.get("allowWrite").checked=true;z.get("confirm").checked=true;for(let i=0;i<4;i++)z.fire("next","click");assert.match(z.get("state").textContent,/résultat simulé/);z.fire("reset","click");z.get("task").value="inject";for(let i=0;i<4;i++)z.fire("next","click");assert.match(z.get("state").textContent,/refusée/);
console.log("Laboratoires : seuil, retrieval, abstention et refus/autorisation vérifiés.");
