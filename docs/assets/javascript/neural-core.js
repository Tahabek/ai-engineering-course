/* AI Engineering — decorative 3D neural network, not a model simulation.
   Three.js is pinned and loaded only on the homepage. No analytics or user data. */
(() => {
  'use strict';
  const LIB = 'https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js';
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  async function init() {
    const host = document.querySelector('.ap-neural');
    if (!host || host.dataset.neuralInit) return;
    host.dataset.neuralInit = '1';
    const stage = host.querySelector('.ap-neural-stage');
    const toggle = host.querySelector('.ap-neural-toggle');
    const hint = host.querySelector('.ap-neural-hint');
    if (!stage || !toggle || !hint || motion.matches) return;
    let T, renderer;
    try {
      T = await import(LIB);
      if (!host.isConnected || motion.matches) return;
      renderer = new T.WebGLRenderer({alpha:true, antialias:true, powerPreference:'low-power'});
    } catch (error) {
      // Static core and its links remain fully usable without network or WebGL.
      return;
    }
    const scene = new T.Scene();
    const camera = new T.PerspectiveCamera(42,1,.1,100);
    camera.position.set(0,0,9.3);
    const group = new T.Group(); scene.add(group);
    renderer.setClearColor(0x000000,0);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1,1.65));
    stage.appendChild(renderer.domElement);
    const resources = [];
    const remember = r => (resources.push(r),r);
    const geometry = a => {
      const g = remember(new T.BufferGeometry());
      g.setAttribute('position',new T.Float32BufferAttribute(a,3));
      return g;
    };
    // A seeded generator gives a stable, reproducible constellation.
    let seed=34127;
    const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    const nodes=[];
    const total=430, golden=Math.PI*(3-Math.sqrt(5));
    for(let i=0;i<total;i++){
      const y=1-2*(i+.5)/total, r=Math.sqrt(1-y*y), a=i*golden;
      const scale=1.65+(random()-.5)*.62;
      nodes.push(new T.Vector3(Math.cos(a)*r*scale,y*scale,Math.sin(a)*r*scale));
    }
    for(let i=0;i<76;i++){
      const a=random()*Math.PI*2, y=random()*2-1, r=Math.sqrt(1-y*y), k=.35+random()*.85;
      nodes.push(new T.Vector3(Math.cos(a)*r*k,y*k,Math.sin(a)*r*k));
    }
    // A soft radial point sprite avoids square particles and expensive bloom passes.
    const sprite=document.createElement('canvas');sprite.width=sprite.height=64;
    const ctx=sprite.getContext('2d');
    if(!ctx){renderer.dispose();stage.replaceChildren();return;}
    const gradient=ctx.createRadialGradient(32,32,1,32,32,32);
    gradient.addColorStop(0,'rgba(255,255,255,1)');
    gradient.addColorStop(.22,'rgba(255,255,255,.9)');
    gradient.addColorStop(.55,'rgba(255,255,255,.23)');
    gradient.addColorStop(1,'rgba(255,255,255,0)');
    ctx.fillStyle=gradient;ctx.fillRect(0,0,64,64);
    const map=remember(new T.CanvasTexture(sprite));
    const pointMaterial=(color,size,opacity)=>remember(new T.PointsMaterial({color,size,map,transparent:true,opacity,depthWrite:false,blending:T.AdditiveBlending,sizeAttenuation:true}));
    const positions=nodes.flatMap(v=>[v.x,v.y,v.z]);
    group.add(new T.Points(geometry(positions),pointMaterial(0x9bd5ff,.115,.95)));
    const highlights=nodes.filter((_,i)=>i%9===0).flatMap(v=>[v.x,v.y,v.z]);
    group.add(new T.Points(geometry(highlights),pointMaterial(0xb9edff,.22,1)));
    // Connect each point to nearby neighbors, avoiding duplicate edges.
    const edges=[], linePositions=[], keys=new Set();
    nodes.forEach((v,i)=>{
      const near=nodes.map((w,j)=>({j,d:v.distanceToSquared(w)})).filter(x=>x.j!==i&&x.d<1.15).sort((a,b)=>a.d-b.d).slice(0,4);
      near.forEach(({j})=>{
        const key=[Math.min(i,j),Math.max(i,j)].join(':');
        if(keys.has(key))return;keys.add(key);
        edges.push([v,nodes[j]]);linePositions.push(v.x,v.y,v.z,nodes[j].x,nodes[j].y,nodes[j].z);
      });
    });
    group.add(new T.LineSegments(geometry(linePositions),remember(new T.LineBasicMaterial({color:0x6199e6,transparent:true,opacity:.34,depthWrite:false,blending:T.AdditiveBlending}))));
    // A luminous, faceted central nucleus and an enclosing wire structure.
    const coreGeo=remember(new T.IcosahedronGeometry(.53,2));
    const core=new T.Mesh(coreGeo,remember(new T.MeshBasicMaterial({color:0x457bc1,transparent:true,opacity:.12,wireframe:false,depthWrite:false,blending:T.AdditiveBlending})));
    const wire=new T.Mesh(coreGeo,remember(new T.MeshBasicMaterial({color:0xa6e6ff,wireframe:true,transparent:true,opacity:.45,depthWrite:false,blending:T.AdditiveBlending})));
    group.add(core,wire);
    const coreGlow=new T.Points(geometry([0,0,0]),pointMaterial(0x82c9ff,1.55,.64));group.add(coreGlow);
    const ringGroup=new T.Group();scene.add(ringGroup);
    for(let n=0;n<3;n++){
      const points=[];
      for(let i=0;i<=128;i++){const a=i/128*Math.PI*2;points.push(Math.cos(a)*2.12,Math.sin(a)*2.12,0);}
      const ring=new T.Line(geometry(points),remember(new T.LineBasicMaterial({color:n===1?0x79d9cc:0x749be3,transparent:true,opacity:.16,depthWrite:false,blending:T.AdditiveBlending})));
      ring.rotation.set(.5+n*.68,.25+n*.82,.3*n);ringGroup.add(ring);
    }
    const pulses=Array.from({length:72},()=>({edge:Math.floor(random()*edges.length),phase:random(),speed:.13+random()*.32}));
    const pulseGeo=geometry(new Float32Array(pulses.length*3));
    const pulsePoints=new T.Points(pulseGeo,pointMaterial(0xb6fff1,.17,.95));pulsePoints.frustumCulled=false;group.add(pulsePoints);
    const arr=pulseGeo.getAttribute('position');
    // Wide cinematic starfield and luminous data streams behind the main core.
    const stars=[], starBright=[];
    for(let i=0;i<1450;i++){
      const x=(random()-.5)*27,y=(random()-.5)*15,z=-2-random()*15;
      stars.push(x,y,z); if(i%17===0)starBright.push(x,y,z);
    }
    const field=new T.Group();scene.add(field);
    field.add(new T.Points(geometry(stars),pointMaterial(0x7197e3,.07,.45)));
    field.add(new T.Points(geometry(starBright),pointMaterial(0xa6cfff,.16,.75)));
    const streams=new T.Group();scene.add(streams);
    const flowPaths=[];
    for(let k=0;k<19;k++){
      const phase=k/19*Math.PI*2;
      const path=[];
      for(let i=0;i<=100;i++){
        const t=i/100, a=phase+t*Math.PI*1.1;
        const radius=7.6*(1-t)+1.85*t;
        path.push(new T.Vector3(Math.cos(a)*radius,Math.sin(a)*radius*.48+(1-t)*.5,Math.sin(a*.7+phase)*1.8-1));
      }
      flowPaths.push(path);
      streams.add(new T.Line(geometry(path.flatMap(v=>[v.x,v.y,v.z])),remember(new T.LineBasicMaterial({color:k%3===0?0x78e4f0:0x567ede,transparent:true,opacity:k%3===0?.19:.09,depthWrite:false,blending:T.AdditiveBlending}))));
    }
    const flowGeo=geometry(new Float32Array(flowPaths.length*3));
    const flowDots=new T.Points(flowGeo,pointMaterial(0x9cecff,.19,.85));flowDots.frustumCulled=false;streams.add(flowDots);
    const flowAttr=flowGeo.getAttribute('position');
    const flowPhases=flowPaths.map(()=>random());
    const ambientGlow=new T.Points(geometry([0,0,-.8]),pointMaterial(0x4768ff,5.5,.20));group.add(ambientGlow);
    const target={x:0,y:0};
    let frame=0,last=0,elapsed=0,paused=false,visible=true,disposed=false;
    const resize=()=>{
      const w=Math.max(1,stage.clientWidth),h=Math.max(1,stage.clientHeight);
      renderer.setSize(w,h,false);camera.aspect=w/h;
      const mobile=window.innerWidth<=850;
      camera.position.z=mobile?11.8:8.6;
      camera.updateProjectionMatrix();
      const halfH=Math.tan(T.MathUtils.degToRad(camera.fov*.5))*camera.position.z;
      const halfW=halfH*camera.aspect;
      const x=mobile?0:halfW*.45, y=mobile?halfH*.46:halfH*.07;
      const scale=mobile?Math.min(1.02,halfW/2.5):1.20;
      group.position.set(x,y,0);group.scale.setScalar(scale);
      ringGroup.position.copy(group.position);ringGroup.scale.setScalar(scale);
      streams.position.copy(group.position);streams.scale.setScalar(scale);
      if(paused||motion.matches)renderer.render(scene,camera);
    };
    const setHint=()=>{hint.textContent=paused?'ANIMATION EN PAUSE':'MOUVEMENT DE LA SOURIS · EXPLORER';toggle.textContent=paused?'Reprendre':'Pause';toggle.setAttribute('aria-pressed',String(paused));};
    const stop=()=>{if(frame)cancelAnimationFrame(frame);frame=0;last=0;};
    const active=()=>!disposed&&host.isConnected&&visible&&!document.hidden&&!paused&&!motion.matches;
    const tick=(now)=>{
      frame=0;if(!host.isConnected){dispose();return;}if(!active())return;
      const dt=last?Math.min((now-last)/1000,.05):0;last=now;elapsed+=dt;
      group.rotation.y+=dt*.21;
      group.rotation.x+=(target.y*.34+.13-group.rotation.x)*Math.min(1,dt*4);
      group.rotation.z+=(target.x*.17-group.rotation.z)*Math.min(1,dt*4);
      ringGroup.rotation.y=elapsed*.10;ringGroup.rotation.x=target.x*.11;
      wire.rotation.y=elapsed*.4;wire.rotation.x=elapsed*.25;
      coreGlow.material.opacity=.52+.12*Math.sin(elapsed*1.7);
      pulses.forEach((p,i)=>{
        p.phase+=dt*p.speed;
        if(p.phase>=1){p.phase-=1;p.edge=Math.floor(random()*edges.length);}
        const [a,b]=edges[p.edge],t=p.phase;
        arr.setXYZ(i,a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,a.z+(b.z-a.z)*t);
      });
      arr.needsUpdate=true;
      flowPaths.forEach((path,i)=>{
        const t=(flowPhases[i]+elapsed*(.055+i%4*.012))%1;
        const p=t*(path.length-1), a=Math.floor(p), b=Math.min(path.length-1,a+1), f=p-a;
        const u=path[a],v=path[b];
        flowAttr.setXYZ(i,u.x+(v.x-u.x)*f,u.y+(v.y-u.y)*f,u.z+(v.z-u.z)*f);
      });
      flowAttr.needsUpdate=true;
      field.rotation.y=target.x*.025;
      renderer.render(scene,camera);frame=requestAnimationFrame(tick);
    };
    const sync=()=>{if(active()){if(!frame)frame=requestAnimationFrame(tick);}else stop();};
    const move=e=>{if(e.pointerType==='touch')return;const r=host.getBoundingClientRect();target.x=(e.clientX-r.left)/r.width*2-1;target.y=(e.clientY-r.top)/r.height*2-1;};
    const leave=()=>{target.x=target.y=0;};
    const click=()=>{paused=!paused;setHint();sync();};
    const onMotion=()=>{if(motion.matches){paused=true;setHint();}sync();};
    const ro=typeof ResizeObserver==='function'?new ResizeObserver(resize):null;
    const io=typeof IntersectionObserver==='function'?new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();}):null;
    function dispose(){
      if(disposed)return;disposed=true;stop();ro?.disconnect();io?.disconnect();
      window.removeEventListener('resize',resize);document.removeEventListener('visibilitychange',sync);window.removeEventListener('pagehide',onHide);window.removeEventListener('pageshow',onShow);
      motion.removeEventListener?.('change',onMotion);host.removeEventListener('pointermove',move);host.removeEventListener('pointerleave',leave);toggle.removeEventListener('click',click);
      resources.forEach(r=>r.dispose());renderer.dispose();stage.replaceChildren();host.classList.remove('is-ready');toggle.hidden=true;hint.textContent='EXPLORE THE SYSTEM';delete host.dataset.neuralInit;
    }
    const onHide=e=>{if(e.persisted){stop();}else dispose();};
    const onShow=()=>sync();
    renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();dispose();},{once:true});
    host.addEventListener('pointermove',move,{passive:true});host.addEventListener('pointerleave',leave);
    toggle.addEventListener('click',click);motion.addEventListener?.('change',onMotion);document.addEventListener('visibilitychange',sync);
    window.addEventListener('pagehide',onHide);window.addEventListener('pageshow',onShow);
    if(ro)ro.observe(stage);else window.addEventListener('resize',resize);if(io)io.observe(host);
    resize();renderer.render(scene,camera);host.classList.add('is-ready');toggle.hidden=false;setHint();sync();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  if(typeof document$!=='undefined')document$.subscribe(init);
})();
