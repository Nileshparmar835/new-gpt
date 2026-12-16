import * as THREE from 'three'
export function painter(c,rule){
const I=rule.ink,W='#fff6de',sin=Math.sin,cos=Math.cos,pi=Math.PI
let seed=3,R=()=>((seed=seed*16807%2147483647)/2147483647)
c.lineJoin=c.lineCap='round'
function paint(f,l=0,k=I){if(f){c.fillStyle=f;c.fill()}if(l){c.strokeStyle=k;c.lineWidth=l;c.stroke()}}
function box(x,y,w,h,f,l=0,r=0,k){c.beginPath();c.roundRect(x,y,w,h,r);paint(f,l,k)}
function e(x,y,a,b,f,l,k){c.beginPath();c.ellipse(x,y,a,b,0,0,7);paint(f,l,k)}
function p(a,f,l,k){c.beginPath();for(let i=0;i<a.length;i+=2)c.lineTo(a[i],a[i+1]);if(f)c.closePath();paint(f,l,k)}
function line(a,k=I,l=2){p(a,null,l,k)}
function arc(x,y,w,h,d,k=I,l=3){c.beginPath();c.moveTo(x-w,y);c.quadraticCurveTo(x,y+h,x+w,y+d);paint(null,l,k)}
function at(x,y,s,r,fn){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);fn();c.restore()}
function grad(y,h,...a){let g=c.createLinearGradient(0,y,0,y+h);a.forEach((f,i)=>g.addColorStop(i/(a.length-1),f));return g}
function label(t,x,y,s,f=W){c.textAlign='center';c.font='bold '+s+'px "Noto Sans Devanagari", sans-serif';c.fillStyle=f;c.fillText(t,x,y)}
function glow(x,y,r,col){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'#ffcd6200');e(x,y,r,r,g)}
function street(t){
 seed=37;box(-950,-900,2500,2300,grad(-80,670,'#49b8d3','#ffedb7','#ed964d'))
 glow(390,190,290,'#fffcbc');e(390,190,60,60,'#fffbd8')
 for(let i=-4;i<9;i++){let x=i*123,y=300+R()*148
 box(x,y,125,500,['#d58c60','#ecc783','#9eabaa','#df9767'][i+4&3],1)
 box(x-5,y-5,135,14,'#885253',1);box(x+12,y-41,39,36,'#52475a',2,8)
 for(let j=0;j<3;j++)for(let a=0;a<2;a++){box(x+14+a*56,y+28+j*96,32,55,'#465063',3);box(x+15+a*56,y+30+j*96,11,51,'#748889')}
 }
 for(let i=0;i<3;i++)arc(276,60+i*14,520,400+i*24,-40,I,2)
 box(-900,640,2200,800,'#c8875c');box(-900,655,2200,170,'#806365')
 for(let i=-6;i<13;i++)box(i*87,700,53,6,'#fce8a3')
 for(let j=0;j<2;j++)at(j?590:-20,620,1,0,()=>{line([0,0,0,-300],I,24);for(let i=0;i<100;i++){let x=R()*300-150;e(x+sin(t+x)*3,-320+R()*170+Math.abs(x)/4,36,29,['#617433','#294f3c','#a2aa37'][i%3])}})
 at((t*135)%1400-360,692,.76,0,()=>{e(0,4,115,8,'#44253888');box(-91,-85,189,76,'#167a5e',4,18);box(-86,-125,149,69,'#ffb32d',4,16);box(-75,-115,85,52,I,2);p([30,-115,58,-115,81,-60,30,-60],'#76b4b3',4);for(let x of [-56,61]){e(x,-12,21,21,I);e(x,-12,10,10,'#d8b697')}})
 box(-800,-800,2400,2200,'#ffe3ab29')
}
function stall(t,title){
 seed=42
 for(let x of [-88,544]){box(x,80,87,850,'#954630',5);box(x+8,90,10,810,'#ffbb6380');for(let i=0;i<30;i++)box(x+R()*70,100+R()*710,2,30,'#43273677')}
 box(-90,16,724,150,'#176565',6,14);box(-60,28,665,126,null,3,12,'#ffd670');label(title,270,124,69,'#361e24');label(title,268,120,69,'#ffda73')
 for(let i=-4;i<14;i++){let x=i*55-5,y=239+3*sin(3*t+i);box(x,165,55,76,i%2?'#db3930':W,2);e(x+27.5,y,27.5,23,i%2?'#ba3433':'#fcd58c',2);line([x,167,x+55,167])}
 arc(270,266,310,107,0,I,3)
 for(let i=0;i<10;i++){let x=i*62-9,y=320-(x-270)**2*.00056;box(x-5,y-4,10,13,I);e(x,y+14,8,11,'#fff1a2',1);glow(x,y+14,34,'#ffde60aa')}
 for(let x of [-80,511]){box(x,433,113,310,'#654033',4);for(let j=0;j<3;j++){box(x,433+j*90,118,9,'#d48a4c',2);for(let a=0;a<3;a++){let u=x+7+a*35,v=456+j*90;box(u,v,27,63,['#ec822d','#a12146','#65a458'][a],2,6);box(u+6,v-9,15,10,I);box(u+2,v+20,23,23,W);box(u+5,v+3,3,16,'#ffffff99')}}}
}
function table(t){
 seed=389;p([-650,700,1200,700,1450,852,-870,852],'#e69a55',4)
 for(let i=-12;i<=12;i++)line([270+i*85,702,270+i*131,852],'#87402d',2)
 for(let i=0;i<100;i++){let x=R()*930-200,y=710+R()*130;line([x,y,x+(x-270)*.07,y+8+R()*24],'#78342755',1)}
 box(-800,846,2200,550,'#984634',4);box(-800,850,2200,14,'#ffbe68',2)
 for(let i=-10;i<20;i++)box(i*65,868,61,300,'#b75738',2)
}
function person(x,y,s,t,o,amp){
 let {adult,face='happy',look=1,talk,point,shirt,walk}=o
 let skin=adult?'#b56839':'#d98943',cloth=shirt||(adult?'#00978b':'#ffb31e')
 let bob=sin(t*4)*2+sin(t*9)*(talk?2:0)
 at(x,y,s,0,()=>{
 e(4,232,80,9,'#35182c55')
 for(let d of [-1,1]){let a=walk?d*sin(t*9)*27:0;line([d*20,119,d*22+a*.4,185,d*24+a,227-Math.max(0,a)*.55],I,7);e(d*25+a+5,228-Math.max(0,a)*.55,16,6,I)}
 at(0,bob,1,sin(t*4)*.018,()=>{
 box(-59,-40,118,188,cloth,5,44)
 c.save();c.clip();for(let i=-6;i<9;i++){box(i*19,-40,3,200,'#5424342a');box(-60,i*19,130,3,'#5424342a')}box(-65,-50,21,202,'#fff7ac55');box(37,-50,30,202,'#5d192345');c.restore()
 if(o.guard){box(-44,23,88,70,W,3,4);label('01',0,77,51,I);box(-54,113,108,12,I)}
 else if(adult){p([-41,-4,-30,43,30,43,41,-4,48,0,48,137,-48,137,-48,0],W,3);box(-25,74,50,40,'#ffe4ad',2,7);e(0,94,11,11,'#d44938')}
 else{p([-35,-3,0,29,35,-3],'#fff0b5',3);for(let i=0;i<3;i++)e(0,43+i*23,3,3,I)}
 for(let d of [-1,1]){
 let active=d===look&&point, k=active?(.82+.15*sin(t*5)):0
 let hx=d*(48+79*k),hy=116-110*k+sin(t*5+d)*6
 line([d*54,10,d*82,78-21*k,hx,hy],I,8);e(hx,hy,10,11,skin,3)
 if(active)line([hx,hy,hx+d*18,hy-10],I,6)
 }
 at(look*4,-80+sin(t*4)*2,1,(face==='ask'?-.13:0)*look+sin(t*4)*.04,()=>{
 for(let d of [-1,1])e(d*85,-3,13,17,skin,4)
 e(0,-10,90,91,skin,5);c.save();c.clip();e(29,1,104,99,'#69203330');e(-16,-23,92,92,skin);c.restore()
 if(o.guard){box(-94,-114,188,59,'#d69f63',5,18);box(-89,-75,178,16,I);e(0,-90,13,14,'#ffdf75',3);e(12,-57,96,9,I)}
 else if(adult){e(0,-83,93,38,'#c83237',5);at(0,-87,1,-.16,()=>{box(-92,-22,184,42,'#ed4d39',4,19);box(-82,-8,161,6,'#ffb438')});e(48,-109,29,17,'#ffa72b',3)}
 else{p([-85,-20,-99,-70,-82,-69,-95,-96,-65,-89,-62,-116,-39,-100,11,-124,3,-113,56,-119,47,-103,87,-97,76,-86,94,-75,85,-24,64,-60,26,-51,42,-68,-26,-52,-17,-65,-63,-57],I,4);line([-66,-82,-30,-90,-41,-83,2,-95],'#594252',5)}
 let wide=['shock','ask'].includes(face),blink=(t+(adult?.87:0))%2.65<.105
 for(let d of [-1,1]){
 let u=d*32+look*10
 if(blink||face==='laugh')arc(u,-15,12,-12,0,I,4)
 else{if(wide)e(u,-14,17,20,W,3);e(u+look*5,-13,6,wide?10:8,I);e(u+look*4,-16,2,2,W)}
 let v=face==='angry'? d*-14:face==='ask'?d*8:0
 line([u-13,-39-v*.5,u+12,-40+v*.5],I,5)
 e(d*55,11,13,5,'#cc483a66')
 }
 let h=4+amp*22
 if(talk&&amp>.09||face==='shock'||face==='laugh'){e(look*12,34,face==='shock'?10:21,face==='laugh'?17:h,I,2);e(look*12,35+h*.45,face==='shock'?5:10,h*.29,'#f6756e')}
 else arc(look*10,34,19,face==='angry'||face==='ask'?-13:22,0,I,4)
 if(adult)for(let d of [-1,1])at(look*10+d*15,14,1,d*.18,()=>e(0,0,19,8,I))
 })
 })
 })
}
function bead(x,y,r){
 e(x+1,y+2,r,r*1.18,'#26537566');e(x,y,r,r*1.08,grad(y-r,2*r,'#7cd6f7','#deffff'),1,'#296185');e(x-r*.27,y-r*.35,r*.3,r*.24,'white')
}
function glass(x,y,s,t,o){
 at(x,y,s,0,()=>{
 e(8,1,54,8,'#40233755')
 p([-51,-138,51,-138,37,-5,28,1,-26,1,-37,-5],'#beedff9e',3)
 if(o.fill){let h=o.fill*115
 p([-34,-9,-34-h*.1,-h,34+h*.1,-h,34,-9],grad(-h,h,'#ff3755','#a70c42'),1);e(0,-h,34+h*.1,7,'#ff6f78',1)
 for(let j=0;j<3;j++)at(-20+j*19,-h+sin(t*3+j)*2,1,j*.55,()=>box(-10,-9,21,17,'#fff4e2ac',1,4))
 }
 e(0,-139,51,9,'#d8fcff80',3);line([-41,-124,-32,-22],'#ffffffaf',5);line([35,-117,31,-80],'#ffffffbb',2);arc(0,-12,34,7,0,'#fff',2)
 seed=33;for(let j=0;j<24;j++){let a=R()*64-32,b=R()*100-120,r=(1+R()*3)*o.wet;if(r>.3)bead(a,b,r)}
 if(o.wet>.2)bead(19,-82+78*((t*.59)%1)**2,5*o.wet)
 })
}
return {box,e,p,line,arc,at,grad,label,glow,street,stall,table,person,glass,bead}
}
