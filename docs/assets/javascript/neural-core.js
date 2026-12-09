/* AI Engineering — Infinity of Learning, a procedural 3D sculpture.
   A conceptual illustration, not a scientific visualization. */
(() => {
  'use strict';
  const LIB='https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js';
  const motion=window.matchMedia('(prefers-reduced-motion: reduce)');
  async function init(){
    const host=document.querySelector('.ap-neural');
    if(!host||host.dataset.neuralInit||motion.matches)return;
    const stage=host.querySelector('.ap-neural-stage'),toggle=host.querySelector('.ap-neural-toggle'),hint=host.querySelector('.ap-neural-hint');
    if(!stage||!toggle||!hint)return;
    host.dataset.neuralInit='1';
    let T,renderer;
    try{
      T=await import(LIB);
      if(!host.isConnected||motion.matches)return;
      renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'low-power'});
    }catch(error){return;}
    const resources=[],keep=r=>(resources.push(r),r);
    const scene=new T.Scene(),camera=new T.PerspectiveCamera(38,1,.1,80);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5));
    renderer.setClearColor(0,0);
    renderer.outputColorSpace=T.SRGBColorSpace;
    renderer.toneMapping=T.ACESFilmicToneMapping;
    renderer.toneMappingExposure=1.15;
    stage.appendChild(renderer.domElement);
    const root=new T.Group();scene.add(root);
    // A locally generated studio environment: broad softboxes, cold highlights
    // and warmer accents. No external HDR image or texture dependency.
    const envCanvas=document.createElement('canvas');envCanvas.width=1024;envCanvas.height=512;
    const ec=envCanvas.getContext('2d');
    if(!ec){renderer.dispose();stage.replaceChildren();return;}
    ec.fillStyle='#192334';ec.fillRect(0,0,1024,512);
    function light(x,y,rx,ry,c){
      ec.save();ec.translate(x,y);ec.scale(rx,ry);
      const g=ec.createRadialGradient(0,0,.03,0,0,1);
      g.addColorStop(0,c);g.addColorStop(.4,c);g.addColorStop(1,'rgba(0,0,0,0)');
      ec.fillStyle=g;ec.fillRect(-1,-1,2,2);ec.restore();
    }
    light(225,112,185,85,'#f3f5ff');light(740,190,115,180,'#93b7ff');
    light(510,395,210,75,'#617f9d');light(920,75,90,90,'#e1c4ef');light(70,305,72,170,'#75e4c9');
    const env=keep(new T.CanvasTexture(envCanvas));env.mapping=T.EquirectangularReflectionMapping;env.colorSpace=T.SRGBColorSpace;
    const pmrem=new T.PMREMGenerator(renderer);
    const targetEnv=keep(pmrem.fromEquirectangular(env));scene.environment=targetEnv.texture;pmrem.dispose();
    const ambient=new T.HemisphereLight(0xdce9ff,0x263344,2.1);scene.add(ambient);
    function lamp(color,intensity,x,y,z){const l=new T.DirectionalLight(color,intensity);l.position.set(x,y,z);scene.add(l);}
    lamp(0xe4efff,3.0,-3,5,4);lamp(0x899cff,2.5,4,0,-3);lamp(0x9df7dd,1.55,0,-4,3);
    // A continuous three-lobed knot, built as a closed, flattened 3D ribbon.
    // The local Frenet-like basis controls ribbon twist; smooth normals catch light.
    const tau=Math.PI*2;
    const path=(t,phase=0)=>{
      const r=1.49+.58*Math.cos(3*t+phase);
      return new T.Vector3(r*Math.cos(2*t),r*Math.sin(2*t),.69*Math.sin(3*t+phase));
    };
    function ribbon(phase,width,thickness,offset){
      const U=280,V=18,positions=[],indices=[];
      for(let i=0;i<=U;i++){
        const t=i/U*tau,c=path(t,phase);
        const tangent=path(t+.0005,phase).sub(path(t-.0005,phase)).normalize();
        const radial=c.clone().normalize();
        const side=new T.Vector3().crossVectors(tangent,radial).normalize();
        const normal=new T.Vector3().crossVectors(side,tangent).normalize();
        // An integer turn around the full loop keeps the cross section continuous.
        const ang=.57*Math.sin(3*t+phase)+t;
        const a=normal.clone().multiplyScalar(Math.cos(ang)).addScaledVector(side,Math.sin(ang));
        const b=side.clone().multiplyScalar(Math.cos(ang)).addScaledVector(normal,-Math.sin(ang));
        const center=c.clone().addScaledVector(b,offset);
        const w=width*(.83+.17*Math.cos(3*t+.4));
        for(let j=0;j<=V;j++){
          const v=j/V*tau,p=center.clone().addScaledVector(a,w*Math.cos(v)).addScaledVector(b,thickness*Math.sin(v));
          positions.push(p.x,p.y,p.z);
          if(i<U&&j<V){const k=i*(V+1)+j;indices.push(k,k+1,k+V+1,k+1,k+V+2,k+V+1);}
        }
      }
      const g=keep(new T.BufferGeometry());
      g.setAttribute('position',new T.Float32BufferAttribute(positions,3));g.setIndex(indices);g.computeVertexNormals();
      // Weld the duplicated normals along the two parametric seams.
      const ns=g.getAttribute('normal');
      function smooth(a,b){const v=new T.Vector3(ns.getX(a)+ns.getX(b),ns.getY(a)+ns.getY(b),ns.getZ(a)+ns.getZ(b)).normalize();ns.setXYZ(a,v.x,v.y,v.z);ns.setXYZ(b,v.x,v.y,v.z);}
      for(let i=0;i<=U;i++)smooth(i*(V+1),i*(V+1)+V);
      for(let j=0;j<=V;j++)smooth(j,U*(V+1)+j);
      ns.needsUpdate=true;
      return g;
    }
    const satin=keep(new T.MeshPhysicalMaterial({
      color:0xb5c6e8,metalness:.78,roughness:.27,clearcoat:1,clearcoatRoughness:.2,
      iridescence:.82,iridescenceIOR:1.35,iridescenceThicknessRange:[180,460],envMapIntensity:1.4,side:T.DoubleSide
    }));
    const companion=keep(new T.MeshPhysicalMaterial({
      color:0x7dacae,metalness:.74,roughness:.31,clearcoat:.65,
      iridescence:.75,iridescenceIOR:1.4,iridescenceThicknessRange:[150,330],envMapIntensity:1.05,side:T.DoubleSide
    }));
    const main=new T.Mesh(ribbon(0,.35,.075,0),satin);root.add(main);
    const second=new T.Mesh(ribbon(.12,.105,.044,.43),companion);root.add(second);
    // Thin luminous filament follows the shape without covering its surface.
    const filamentPoints=[];
    for(let i=0;i<=360;i++){const t=i/360*tau,p=path(t,.12);filamentPoints.push(p.x*1.14,p.y*1.14,p.z*1.14);}
    const fg=keep(new T.BufferGeometry());fg.setAttribute('position',new T.Float32BufferAttribute(filamentPoints,3));
    const fm=keep(new T.LineBasicMaterial({color:0xb9f9e9,transparent:true,opacity:.32,depthWrite:false,blending:T.AdditiveBlending}));
    const filament=new T.Line(fg,fm);root.add(filament);
    // Restrained particles provide depth, rather than forming the object itself.
    const sprite=document.createElement('canvas');sprite.width=sprite.height=32;
    const sc=sprite.getContext('2d');
    if(sc){const grad=sc.createRadialGradient(16,16,0,16,16,16);grad.addColorStop(0,'#ffffff');grad.addColorStop(.22,'rgba(255,255,255,.5)');grad.addColorStop(1,'rgba(255,255,255,0)');sc.fillStyle=grad;sc.fillRect(0,0,32,32);}
    const map=keep(new T.CanvasTexture(sprite));
    let seed=8123;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
    const dust=[];
    for(let i=0;i<380;i++)dust.push((rand()-.5)*18,(rand()-.5)*10,-3-rand()*12);
    const dg=keep(new T.BufferGeometry());dg.setAttribute('position',new T.Float32BufferAttribute(dust,3));
    const dm=keep(new T.PointsMaterial({color:0xadc4ed,size:.075,map,transparent:true,opacity:.48,depthWrite:false,blending:T.AdditiveBlending}));
    const stars=new T.Points(dg,dm);scene.add(stars);
    const pointer={x:0,y:0};
    let frame=0,last=0,elapsed=0,paused=false,visible=true,disposed=false;
    root.rotation.set(.30,-.45,-.28);
    function draw(dt){
      elapsed+=dt;
      root.rotation.x+=(.30+pointer.y*.23+.12*Math.sin(elapsed*.22)-root.rotation.x)*Math.min(1,dt*3);
      root.rotation.y=-.45+elapsed*.15+pointer.x*.18;
      root.rotation.z=-.28+.11*Math.sin(elapsed*.29);
      stars.rotation.y=pointer.x*.025;
      renderer.render(scene,camera);
    }
    function resize(){
      const w=Math.max(1,stage.clientWidth),h=Math.max(1,stage.clientHeight);
      renderer.setSize(w,h,false);camera.aspect=w/h;
      const mobile=w<850;
      camera.position.set(0,0,mobile?11.8:9.4);camera.lookAt(0,0,0);camera.updateProjectionMatrix();
      const hh=Math.tan(T.MathUtils.degToRad(camera.fov*.5))*camera.position.z,hw=hh*camera.aspect;
      const scale=mobile?Math.min(.88,hw/2.6):Math.min(1.22,hw*.43/2.25);
      root.scale.setScalar(scale);root.position.set(mobile?0:hw*.43,mobile?hh*.48:hh*.07,0);
      draw(0);
    }
    const stop=()=>{if(frame)cancelAnimationFrame(frame);frame=0;last=0;};
    const active=()=>!disposed&&host.isConnected&&visible&&!document.hidden&&!paused&&!motion.matches;
    const tick=now=>{frame=0;if(!host.isConnected){dispose();return;}if(!active())return;const dt=last?Math.min((now-last)/1000,.05):0;last=now;draw(dt);frame=requestAnimationFrame(tick);};
    const sync=()=>{if(active()){if(!frame)frame=requestAnimationFrame(tick);}else stop();};
    const update=()=>{toggle.textContent=paused?'Reprendre':'Pause';toggle.setAttribute('aria-pressed',String(paused));hint.textContent=paused?'ANIMATION EN PAUSE':'SCULPTURE NUMÉRIQUE · INTERACTIVE';};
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
    document.addEventListener('visibilitychange',sync);motion.removeEventListener?.('change',change);motion.addEventListener?.('change',change);window.addEventListener('pagehide',hide);window.addEventListener('pageshow',sync);
    if(ro)ro.observe(stage);else window.addEventListener('resize',resize);if(io)io.observe(host);
    resize();host.classList.add('is-ready');toggle.hidden=false;update();sync();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
  if(typeof document$!=='undefined')document$.subscribe(init);
})();
