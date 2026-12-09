/* AI Engineering — abstract 3D computational landscape, decorative only. */
(() => {
  'use strict';
  const LIB='https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js';
  const motion=window.matchMedia('(prefers-reduced-motion: reduce)');
  async function init(){
    const host=document.querySelector('.ap-neural');
    if(!host||host.dataset.neuralInit)return;
    const stage=host.querySelector('.ap-neural-stage'),toggle=host.querySelector('.ap-neural-toggle'),hint=host.querySelector('.ap-neural-hint');
    if(!stage||!toggle||!hint||motion.matches)return;
    host.dataset.neuralInit='1';
    let T,renderer;
    try{T=await import(LIB);if(!host.isConnected||motion.matches)return;renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'});}
    catch(e){return;}
    const scene=new T.Scene(),camera=new T.PerspectiveCamera(42,1,.1,80);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5));renderer.setClearColor(0,0);
    stage.appendChild(renderer.domElement);
    const resources=[],keep=r=>(resources.push(r),r);
    const root=new T.Group();scene.add(root);
    let seed=38615;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    const sprite=document.createElement('canvas');sprite.width=sprite.height=64;
    const ctx=sprite.getContext('2d');
    if(!ctx){renderer.dispose();stage.replaceChildren();return;}
    const grad=ctx.createRadialGradient(32,32,0,32,32,32);
    grad.addColorStop(0,'rgba(255,255,255,1)');grad.addColorStop(.18,'rgba(255,255,255,.92)');grad.addColorStop(.44,'rgba(255,255,255,.20)');grad.addColorStop(1,'rgba(255,255,255,0)');
    ctx.fillStyle=grad;ctx.fillRect(0,0,64,64);
    const texture=keep(new T.CanvasTexture(sprite));
    const geometry=(positions,colors)=>{
      const g=keep(new T.BufferGeometry());
      g.setAttribute('position',new T.Float32BufferAttribute(positions,3));
      if(colors)g.setAttribute('color',new T.Float32BufferAttribute(colors,3));
      return g;
    };
    const pointMat=(size,opacity,vertexColors,color=0xffffff)=>keep(new T.PointsMaterial({size,opacity,vertexColors,color,map:texture,transparent:true,depthWrite:false,blending:T.AdditiveBlending,sizeAttenuation:true}));
    const blue=new T.Color(0x466edc),cyan=new T.Color(0x8be9ff),violet=new T.Color(0x9875e6);
    const col=new T.Color();
    // Continuous folded data surface: a field of independent curves and point samples.
    // The asymmetric crests, graded colors and perspective give the scene depth.
    const strands=58,samples=105,positions=[],colors=[],linePos=[],lineColors=[];
    const width=10.4,depth=7.1;
    const shape=(u,v,t)=>{
      const x=(u-.5)*width,z=(v-.5)*depth;
      const envelope=Math.exp(-Math.pow((x-1.0)*.25,2));
      const y=(Math.sin(x*.96+z*.65-t*.34)*.62+Math.sin(z*1.05-x*.52+t*.22)*.38)*envelope
        +1.28*Math.exp(-Math.pow((x-1.1)*.52,2)-Math.pow((z+.55)*.34,2))
        -.20*z;
      return y;
    };
    for(let i=0;i<strands;i++){
      const v=i/(strands-1);
      for(let k=0;k<samples;k++){
        const u=k/(samples-1),x=(u-.5)*width,z=(v-.5)*depth;
        positions.push(x,shape(u,v,0),z);
        const mix=.5+.5*Math.sin(u*4.4+v*3.5);
        col.copy(blue).lerp(violet,1-v).lerp(cyan,mix*.72);
        const fade=Math.pow(Math.sin(Math.PI*u),.6)*(.35+.65*Math.sin(Math.PI*v));
        col.multiplyScalar(.28+.72*fade);
        colors.push(col.r,col.g,col.b);
        if(k<samples-1){
          const u2=(k+1)/(samples-1);
          linePos.push(x,shape(u,v,0),z,(u2-.5)*width,shape(u2,v,0),z);
          lineColors.push(col.r,col.g,col.b,col.r,col.g,col.b);
        }
      }
    }
    const surface=geometry(positions,colors),lineGeo=geometry(linePos,lineColors);
    const field=new T.Points(surface,pointMat(.085,.9,true));field.frustumCulled=false;root.add(field);
    const lines=new T.LineSegments(lineGeo,keep(new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.22,depthWrite:false,blending:T.AdditiveBlending})));lines.frustumCulled=false;root.add(lines);
    const sattr=surface.getAttribute('position'),lattr=lineGeo.getAttribute('position');
    // Brighter signals travel along selected paths across the surface.
    const pulses=Array.from({length:95},()=>({u:rand(),v:rand(),speed:.035+rand()*.07,offset:.06+rand()*.18}));
    const pulseGeo=geometry(new Float32Array(pulses.length*3)),pattr=pulseGeo.getAttribute('position');
    const pulseCloud=new T.Points(pulseGeo,pointMat(.19,.97,false,0xb7f6ff));pulseCloud.frustumCulled=false;root.add(pulseCloud);
    const dust=[],dustColors=[];
    for(let i=0;i<650;i++){
      dust.push((rand()-.5)*19,(rand()-.5)*11,-3-rand()*12);
      col.copy(blue).lerp(cyan,rand()*.5).multiplyScalar(.25+rand()*.75);dustColors.push(col.r,col.g,col.b);
    }
    const stars=new T.Points(geometry(dust,dustColors),pointMat(.10,.65,true));scene.add(stars);
    const target={x:0,y:0};let frame=0,last=0,elapsed=0,paused=false,visible=true,disposed=false;
    const draw=(dt)=>{
      elapsed+=dt;
      // Update position buffers in place; no per-frame object allocations.
      for(let i=0;i<strands;i++){
        const v=i/(strands-1);
        for(let k=0;k<samples;k++){
          const u=k/(samples-1),y=shape(u,v,elapsed);
          sattr.setY(i*samples+k,y);
          if(k<samples-1){const idx=2*(i*(samples-1)+k);lattr.setY(idx,y);lattr.setY(idx+1,shape((k+1)/(samples-1),v,elapsed));}
        }
      }
      sattr.needsUpdate=lattr.needsUpdate=true;
      pulses.forEach((p,i)=>{
        const u=(p.u+elapsed*p.speed)%1;
        pattr.setXYZ(i,(u-.5)*width,shape(u,p.v,elapsed)+p.offset,(p.v-.5)*depth);
      });pattr.needsUpdate=true;
      root.rotation.x+=(.10+target.y*.07-root.rotation.x)*Math.min(1,dt*3);
      root.rotation.y+=(-.22+target.x*.10-root.rotation.y)*Math.min(1,dt*3);
      stars.rotation.y=target.x*.025;
      renderer.render(scene,camera);
    };
    const resize=()=>{
      const w=Math.max(1,stage.clientWidth),h=Math.max(1,stage.clientHeight);
      renderer.setSize(w,h,false);camera.aspect=w/h;
      const mobile=w<850;
      camera.position.set(0,mobile?5.3:4.7,mobile?13.5:12.3);camera.lookAt(0,0,0);camera.updateProjectionMatrix();
      const distance=camera.position.length(),halfH=Math.tan(T.MathUtils.degToRad(camera.fov*.5))*distance,halfW=halfH*camera.aspect;
      const scale=mobile?Math.min(.86,halfW/5.5):1.03;
      root.scale.setScalar(scale);root.position.set(mobile?0:halfW*.30,mobile?halfH*.55:.08,0);
      root.rotation.z=mobile?-.08:-.13;
      draw(0);
    };
    const stop=()=>{if(frame)cancelAnimationFrame(frame);frame=0;last=0;};
    const active=()=>!disposed&&host.isConnected&&visible&&!document.hidden&&!paused&&!motion.matches;
    const tick=now=>{frame=0;if(!host.isConnected){dispose();return;}if(!active())return;const dt=last?Math.min((now-last)/1000,.05):0;last=now;draw(dt);frame=requestAnimationFrame(tick);};
    const sync=()=>{if(active()){if(!frame)frame=requestAnimationFrame(tick);}else stop();};
    const updateToggle=()=>{toggle.textContent=paused?'Reprendre':'Pause';toggle.setAttribute('aria-pressed',String(paused));hint.textContent=paused?'ANIMATION EN PAUSE':'VISUALISATION CONCEPTUELLE';};
    const click=()=>{paused=!paused;updateToggle();sync();};
    const move=e=>{if(e.pointerType==='touch')return;const r=host.getBoundingClientRect();target.x=(e.clientX-r.left)/r.width*2-1;target.y=(e.clientY-r.top)/r.height*2-1;};
    const leave=()=>{target.x=target.y=0;};
    const change=()=>{if(motion.matches){paused=true;updateToggle();}sync();};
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
    resize();host.classList.add('is-ready');toggle.hidden=false;updateToggle();sync();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  if(typeof document$!=='undefined')document$.subscribe(init);
})();
