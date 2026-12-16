import {createCanvas} from '@napi-rs/canvas'
import fs from 'node:fs'
import {stage} from './stage.mjs'
import {once} from 'node:events'
const [dir,mode,width,from,to]=process.argv.slice(2),read=f=>JSON.parse(fs.readFileSync(f)),cfg=read(dir+'/config.json'),rules=read('analysis/production-rules.json'),beats=read(dir+'/timeline.json'),{world,shots}=await import('./'+cfg.module+'.mjs')
let w=+width,h=cfg.landscape?w*9/16:w*16/9,canvas=createCanvas(w,h),c=canvas.getContext('2d'),draw=stage(c,rules,w,h),env=read(dir+'/env.json')
if(beats.length!==shots.length)throw Error('missing shot')
fs.writeFileSync(dir+'/shots.json',JSON.stringify(shots,null,2))
function render(t,b){draw(t,b,shots[b.n-1],env[Math.floor(t*30)]||0,world)}
if(mode==='preview'){
 for(let b of beats){render(b.start+(b.end-b.start)*.65,b);fs.writeFileSync(dir+'/'+b.n+'.jpg',canvas.toBuffer('image/jpeg',92))}
}else for(let j=+from;j<+to;j++){
 let t=j/30,b=beats.find(i=>t<i.until)||beats.at(-1);render(t,b)
 if(!process.stdout.write(canvas.data()))await once(process.stdout,'drain')
}
