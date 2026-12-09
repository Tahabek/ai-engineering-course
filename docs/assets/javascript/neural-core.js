/* Neural Atlas — conceptual feed-forward network, not a trained model. */
(() => {
  'use strict';
  const LIB='https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js';
  const motion=window.matchMedia('(prefers-reduced-motion: reduce)');
  async function init(){
    const host=document.querySelector('.ap-compact.ap-neural');
    if(!host||host.dataset.neuralInit||motion.matches)return;
    const stage=host.querySelector('.ap-neural-stage'),toggle=host.querySelector('.ap-neural-toggle'),hint=host.querySelector('.ap-neural-hint');
    if(!stage||!toggle||!hint)return;
    host.dataset.neuralInit='1';
    let T,renderer;
    try{T=await import(LIB);if(!host.isConnected||motion.matches)return;renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'});}catch(e){return;}
    const scene=new T.Scene(),camera=new T.OrthographicCamera(-4,4,2,-2,.1,50);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.6));renderer.setClearColor(0,0);
    renderer.outputColorSpace=T.SRGBColorSpace;
    stage.appendChild(renderer.domElement);
    const resources=[],keep=r=>(resources.push(r),r);
    const root=new T.Group();scene.add(root);
    const palette=[0x86a9ff,0xa6a4ff,0x80dacf,0xb1f1d8];
    const sprite=document.createElement('canvas');sprite.width=sprite.height=64;
    const ctx=sprite.getContext('2d');if(!ctx){renderer.dispose();stage.replaceChildren();return;}
    const grad=ctx.createRadialGradient(32,32,1,32,32,32);
    grad.addColorStop(0,'rgba(255,255,255,1)');grad.addColorStop(.24,'rgba(255,255,255,.82)');grad.addColorStop(.5,'rgba(255,255,255,.15)');grad.addColorStop(1,'rgba(255,255,255,0)');
    ctx.fillStyle=grad;ctx.fillRect(0,0,64,64);
    const map=keep(new T.CanvasTexture(sprite));
    const geometry=(p,c)=>{const g=keep(new T.BufferGeometry());g.setAttribute('position',new T.Float32BufferAttribute(p,3));if(c)g.setAttribute('color',new T.Float32BufferAttribute(c,3));return g;};
    const mat=(color,size,opacity,vertexColors=false)=>keep(new T.PointsMaterial({color,size,opacity,map,vertexColors,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));
    const layers=[],points=[],colors=[],col=new T.Color(),counts=[3,4,4,3];
    for(let i=0;i<4;i++){
      const x=(i-1.5)*1.75,n=counts[i],layer=[];
      const plate=new T.Mesh(keep(new T.PlaneGeometry(1.65,2.34)),keep(new T.MeshBasicMaterial({color:palette[i],transparent:true,opacity:.055,side:T.DoubleSide,depthWrite:false})));
      plate.rotation.y=Math.PI/2;plate.position.x=x;root.add(plate);
      const border=new T.LineSegments(keep(new T.EdgesGeometry(plate.geometry)),keep(new T.LineBasicMaterial({color:palette[i],transparent:true,opacity:.34,depthWrite:false})));
      border.rotation.copy(plate.rotation);border.position.copy(plate.position);root.add(border);
      for(let y=0;y<n;y++)for(let z=0;z<3;z++){
        const v=new T.Vector3(x,(y-(n-1)/2)*(n===3?.67:.51),(z-1)*.52);
        layer.push(v);points.push(v.x,v.y,v.z);col.setHex(palette[i]);colors.push(col.r,col.g,col.b);
      }
      layers.push(layer);
    }
    root.add(new T.Points(geometry(points,colors),mat(0xffffff,.30,.70,true)));
    const balls=keep(new T.SphereGeometry(.052,10,8));
    layers.forEach((layer,i)=>{const m=keep(new T.MeshBasicMaterial({color:palette[i]}));layer.forEach(p=>{const node=new T.Mesh(balls,m);node.position.copy(p);root.add(node);});});
    const edgePos=[],edgeColors=[],paths=[];
    for(let k=0;k<layers.length-1;k++){
      const a=layers[k],b=layers[k+1],endColor=new T.Color(palette[k+1]);
      a.forEach((p,i)=>{
        const targets=b.map((q,j)=>({q,j,d:p.distanceToSquared(q)})).sort((u,v)=>u.d-v.d).slice(0,3);
        targets.forEach(({q,j},z)=>{
          const curve=new T.CubicBezierCurve3(p,new T.Vector3(p.x+.73,p.y,p.z),new T.Vector3(q.x-.73,q.y,q.z),q);
          paths.push({curve,layer:k,phase:(i*.137+z*.271+j*.053)%1});
          for(let l=0;l<12;l++){const u=curve.getPoint(l/12),v=curve.getPoint((l+1)/12);edgePos.push(u.x,u.y,u.z,v.x,v.y,v.z);col.setHex(palette[k]).lerp(endColor,l/12);edgeColors.push(col.r,col.g,col.b,col.r,col.g,col.b);}
        });
      });
    }
    root.add(new T.LineSegments(geometry(edgePos,edgeColors),keep(new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.23,depthWrite:false,blending:T.AdditiveBlending}))));
    const selected=paths.filter((_,i)=>i%3===0),pulseColors=[];
    selected.forEach(p=>{col.setHex(palette[p.layer+1]);pulseColors.push(col.r,col.g,col.b);});
    const pulseGeo=geometry(new Float32Array(selected.length*3),pulseColors),attr=pulseGeo.getAttribute('position');
    const signals=new T.Points(pulseGeo,mat(0xffffff,.29,.95,true));signals.frustumCulled=false;root.add(signals);
    const temp=new T.Vector3(),pointer={x:0,y:0};
    let frame=0,last=0,elapsed=0,paused=false,visible=true,disposed=false;
    camera.position.set(3.1,2.1,11);camera.lookAt(0,0,0);
    root.rotation.y=-.09;root.rotation.x=.04;
    function draw(dt){
      elapsed+=dt;
      root.rotation.y+=(-.09+pointer.x*.15+.05*Math.sin(elapsed*.35)-root.rotation.y)*Math.min(1,dt*3);
      root.rotation.x+=(.04+pointer.y*.10-root.rotation.x)*Math.min(1,dt*3);
      selected.forEach((p,i)=>{const t=(elapsed*.30+p.phase+p.layer*.19)%1;p.curve.getPoint(t,temp);attr.setXYZ(i,temp.x,temp.y,temp.z);});
      attr.needsUpdate=true;renderer.render(scene,camera);
    }
    function resize(){
      const w=Math.max(1,stage.clientWidth),h=Math.max(1,stage.clientHeight),aspect=w/h;
      renderer.setSize(w,h,false);
      const halfH=Math.max(1.65,3.3/aspect);
      camera.left=-halfH*aspect;camera.right=halfH*aspect;camera.top=halfH;camera.bottom=-halfH;camera.updateProjectionMatrix();draw(0);
    }
    const stop=()=>{if(frame)cancelAnimationFrame(frame);frame=0;last=0;};
    const active=()=>!disposed&&host.isConnected&&visible&&!document.hidden&&!paused&&!motion.matches;
    const tick=now=>{frame=0;if(!host.isConnected){dispose();return;}if(!active())return;const dt=last?Math.min((now-last)/1000,.05):0;last=now;draw(dt);frame=requestAnimationFrame(tick);};
    const sync=()=>{if(active()){if(!frame)frame=requestAnimationFrame(tick);}else stop();};
    const update=()=>{toggle.textContent=paused?'Reprendre':'Pause';toggle.setAttribute('aria-pressed',String(paused));hint.textContent=paused?'ANIMATION EN PAUSE':"SCHÉMA CONCEPTUEL · FLUX D'INFORMATION";};
    const click=()=>{paused=!paused;update();sync();};
    const move=e=>{if(e.pointerType==='touch')return;const r=host.getBoundingClientRect();pointer.x=(e.clientX-r.left)/r.width*2-1;pointer.y=(e.clientY-r.top)/r.height*2-1;};
    const leave=()=>{pointer.x=pointer.y=0;};
    const change=()=>{if(motion.matches){paused=true;update();}sync();};
    const ro=typeof ResizeObserver==='function'?new ResizeObserver(resize):null;
    const io=typeof IntersectionObserver==='function'?new IntersectionObserver(es=>{visible=es[0].isIntersecting;sync();}):null;
    const hide=e=>{if(e.persisted)stop();else dispose();};
    function dispose(){
      if(disposed)return;disposed=true;stop();ro?.disconnect();io?.disconnect();
      window.removeEventListener('resize',resize);window.removeEventListener('pagehide',hide);window.removeEventListener('pageshow',sync);document.removeEventListener('visibilitychange',sync);motion.removeEventListener?.('change',change);
      host.removeEventListener('pointermove',move);host.removeEventListener('pointerleave',leave);toggle.removeEventListener('click',click);
      resources.forEach(r=>r.dispose());renderer.dispose();stage.replaceChildren();host.classList.remove('is-ready');toggle.hidden=true;
    }
    renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();dispose();},{once:true});
    host.addEventListener('pointermove',move,{passive:true});host.addEventListener('pointerleave',leave);toggle.addEventListener('click',click);
    document.addEventListener('visibilitychange',sync);motion.addEventListener?.('change',change);window.addEventListener('pagehide',hide);window.addEventListener('pageshow',sync);
    if(ro)ro.observe(stage);else window.addEventListener('resize',resize);if(io)io.observe(host);
    resize();host.classList.add('is-ready');toggle.hidden=false;update();sync();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  if(typeof document$!=='undefined')document$.subscribe(init);
})();
