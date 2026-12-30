// pv.js <slug> [final] - captures the graphics layer of <slug>/index.html as transparent PNGs, only on frames where it changes
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const slug=process.argv[2],F=process.argv[3]=='final',D=path.join(__dirname,'work',slug,F?'ovf':'ov');fs.rmSync(D,{recursive:true,force:true});fs.mkdirSync(D,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:F?{width:1080,height:1920}:{width:720,height:1280}});
let h=fs.readFileSync(path.join(__dirname,slug,'index.html'),'utf8').replace(/<audio[^>]*><\/audio>/g,'').replace(/<video[^>]*><\/video>/,'');
fs.writeFileSync(path.join(__dirname,slug,F?'_pvf.html':'_pv.html'),h);await p.goto('file://'+path.join(__dirname,slug,F?'_pvf.html':'_pv.html'));await p.evaluate(()=>document.fonts.ready);
const plan=await p.evaluate(()=>{const tl=window.__timelines.main,F=30,N=Math.round(document.querySelector('#root').dataset.duration*F),ch=new Set([0]);
 document.head.insertAdjacentHTML('beforeend','<style>html,body{background:transparent!important}</style>');
 window.C=[...document.querySelectorAll('.clip')].map(e=>({e,s:+e.dataset.start,t:+e.dataset.start+ +e.dataset.duration}));
 for(const c of C){ch.add(Math.ceil(c.s*F-1e-3));ch.add(Math.ceil(c.t*F-1e-3))}
 for(const a of tl.getChildren(true,true,false)){if(a.targets().some(x=>x.id=='cam'))continue;const s=a.startTime(),e=s+a.totalDuration();for(let f=Math.ceil(s*F-1e-3);f<=Math.ceil(e*F);f++)ch.add(f)}
 window.see=f=>{const t=f/F+1e-4;tl.time(t);for(const c of C)c.e.style.visibility=t>=c.s&&t<c.t?'visible':'hidden'};
 const cam=[],el=document.querySelector('#cam');for(let f=0;f<N;f++){tl.time(f/F+1e-4);cam.push(+gsap.getProperty(el,'scaleX'))}
 return{N,cam,ch:[...ch].filter(f=>f<N).sort((a,b)=>a-b)}});
for(const f of plan.ch){await p.evaluate(f=>see(f),f);await p.screenshot({path:`${D}/${f}.png`,omitBackground:true})}
fs.writeFileSync(D+'/plan.json',JSON.stringify(plan));await b.close();fs.unlinkSync(path.join(__dirname,slug,F?'_pvf.html':'_pv.html'));console.log(slug,plan.N,'frames',plan.ch.length,'captures')})();
