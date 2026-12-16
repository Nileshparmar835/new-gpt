import * as T from 'three'
import {painter} from './art.mjs'
export function stage(c,rules,w,h){
 let a=painter(c,rules),cam=new T.PerspectiveCamera(rules.fov,w/h,1,5000)
 return function frame(t,b,shot,amp,world){
 let u=Math.min(1,(t-b.start)/(b.until-b.start)),q=u*u*(3-2*u),[x,y,z,dx,dy,dz]=shot.camera
 c.setTransform(1,0,0,1,0,0);c.fillStyle='#ffd193';c.fillRect(0,0,w,h)
 if((b.n===14&&u>.32&&u<.55)||(b.n===24&&u<.16)||b.n===23){x+=4*Math.sin(t*101);y+=3*Math.sin(t*87)}
 cam.position.set(x+dx*q,-y-dy*q,1000/(z+dz*q));cam.updateMatrixWorld()
 function layer(depth,fn){
 let v=new T.Vector3(0,0,depth).project(cam),s=h/(2*Math.tan(rules.fov*Math.PI/360)*(cam.position.z-depth))
 c.save();c.setTransform(s,0,0,s,w*(1+v.x)/2,h*(1-v.y)/2);fn();c.restore()
 }
 world({a,c,t,b,u,q,amp,layer,shot})
 c.setTransform(w/540,0,0,h/960,0,0)
 let g=c.createRadialGradient(270,450,80,270,450,555);g.addColorStop(0,'#ffdc8500');g.addColorStop(1,'#020216ba');a.box(0,0,540,960,g)
 }
}
