const W='#fff6de'
const list=[
[169,522,1.43,14,20,.22,'Chotu protests and points • low push','angry'],
[270,445,.85,-12,12,.18,'Passing rickshaw frames the stall • wide','happy'],
[260,729,2.5,19,2,.46,'Puddle spreads along wood • tilt','ask'],
[398,472,1.68,-15,-18,.22,'Seller raises a brow • reverse','ask'],
[270,676,2.2,0,23,.53,'Red syrup and ice • insert','happy'],
[298,696,3.2,-12,31,.6,'Clear beads catch the light • macro','ask'],
[250,662,1.67,20,8,.28,'Cloth travels right across the rim','angry'],
[148,454,2,0,-12,.28,'Eyes pop open • reaction','shock'],
[272,506,1.05,14,-20,.23,'Cold cabinet opens • rack to spare glass','happy'],
[331,673,1.74,-40,22,.17,'Empty glass comes down beside pink one','happy'],
[156,460,2.12,12,14,.22,'Chotu studies the second glass','ask'],
[351,692,2.56,0,0,.6,'Moisture forms on empty glass','shock'],
[265,528,1.05,12,-14,.15,'They exchange a puzzled glance','ask'],
[270,505,.98,13,-14,.19,'Breeze sweeps across the stall','happy'],
[270,480,1,0,10,.14,'Magnified airborne moisture','happy'],
[270,480,1.09,18,0,.15,'Vapour reaches cold surface','happy'],
[270,480,1.15,44,8,.22,'Tiny drops join at the boundary','happy'],
[350,680,3.14,0,55,.21,'Follow the falling drop • match cut','happy'],
[145,453,1.68,10,0,.21,'Chotu grins in relief','happy'],
[388,456,1.86,0,-14,.21,'Seller waits • raised brow','ask'],
[272,567,1.34,2,8,-.28,'Chotu points at the spare • seller laughs','laugh']]
export const shots=list.map(l=>({camera:l.slice(0,6),action:l[6],face:l[7]}))
export function world({a,c,t,b,u,q,amp,layer,shot}){
const {box,e,p,line,arc,at,grad,label,glow,street,stall,table,person,glass,bead}=a,s=b.shot,n=b.n,F=shot.face,S=Math.sin
if(['micro','cool','merge'].includes(s)){
 layer(0,()=>{
 box(-500,-300,1600,1700,grad(0,960,'#091638','#155274','#061c3f'))
 let k=s==='micro'?0:s==='cool'?q:1
 glow(300,455,325,'#26daff59')
 box(570-226*k,-100,470,1300,'#72d6de',5);box(590-226*k,-100,470,1300,'#c8f6ff')
 for(let i=0;i<65;i++){let x=(i*233+t*72)%680-110,y=(i*177)%1050+15*S(i+t*3)
 if(x<565-226*k){e(x,y,2+i%5,2+i%5,'#bbf9ff94');e(x-2,y-2,1,1,'white')}}
 for(let j=0;j<7;j++){let y=174+j*102,x=562-226*k
 if(k>.05)bead(x,y,k*(s==='merge'?7+q*10:7))
 for(let i=0;i<5;i++){let d=s==='merge'?1-q:1;bead(x-(72+i*48)*d,y+S(t*3+i)*32*d,3+i*.5)}}
 if(s==='micro'){for(let i=0;i<6;i++){let x=110+(i%3)*145+12*S(i+t*3),y=410+Math.floor(i/3)*152+28*S(i+t*2);glow(x,y,72,'#78ecff88');bead(x,y,17);bead(x-16,y-17,9);bead(x+16,y-17,9)}}
 label(s==='micro'?'हवा में नमी':s==='cool'?'ठंडा काँच':'पानी की बूँदें',200,285,32)
 if(k>.55&&s==='cool')line([217,310,312,347,354,347,336,333,354,347,336,361],'#ffdd6a',5)
 })
 return
}
layer(-410,()=>street(t))
layer(-90,()=>stall(t,'गुलाब शरबत'))
layer(0,()=>{
 person(144,545,1,t,{look:1,face:[4,5,6,20].includes(n)?'ask':F,point:[1,19,21].includes(n),talk:[1,8,19,21].includes(n)},amp)
 person(393,537,1.08,t,{adult:true,look:-1,face:n===21?(u>.47?'laugh':'shock'):n===1?'ask':n===20?'ask':'happy',talk:[4,5,6,13].includes(n),point:[4,5,10].includes(n)},amp)
})
layer(12,()=>{
 table(t)
 if(n>=3){e(262,779,(n===3?38+q*58:96),16,'#99dce49c',1);arc(272,782,59,9,0,'#efffff',2);e(190,795,10,3,'#d0f5fb')}
 let x=n>=10?201:270
 glass(x,774,1,t,{wet:n===7?1-q:n===8?q:1,fill:.88})
 if(n===18){let v=Math.min(1,Math.max(0,(u-.45)*2.3));bead(352,675+v*v*106,5+Math.min(1,u*2)*6);if(v===1)e(353,784,8+30*(u-.88)*8,4,null,1,'#f5ffff')}
 if(n>=10)glass(350,774-(n===10?Math.max(0,1-u*2)**3*171:0),1,t,{wet:n<12?0:n===12?q:1,fill:0})
 if(n===10&&u<.72){let y=704-Math.max(0,1-u*2)**3*171,xx=390+Math.max(0,u-.47)**2*3700
 line([663,555,xx,y], '#241729',10);e(xx,y,15,19,'#ba6b39',4)}
 if(n===7)at(142+q*284,709,1,-.18,()=>{box(-61,-74,122,151,'#fff3c1',3,13);for(let i of [-47,-38,40])box(i,-74,4,151,'#d95138');line([-485,41,-36,0],'#231326',9);e(-33,2,19,18,'#db8536',3)})
 for(let i=0;i<6;i++){let x=10+32*(i%3),y=766-Math.floor(i/3)*29;e(x,y,19,17,i%2?'#a7c632':'#ffd246',2);e(x-5,y-6,6,3,'#fff892')}
 if(n===21&&u>.47){let k=Math.min(1,(u-.47)*6);for(let i=-1;i<=1;i++)line([352+i*24,607,352+i*(24+17*k),607-32*k+8*Math.abs(i)],'#ffda2e',7)}
 if(n===14)for(let j=0;j<6;j++)arc((u*900+j*81)%1050-190,300+j*79,78,42,-5,'#f1ffffbc',3)
})
if(n===9)layer(28,()=>{
 box(19,177,492,633,'#17405c',7,26);box(41,202,448,580,grad(200,580,'#24607e','#b0fbfc'),3,14);glow(265,332,233,'#d2fcff')
 for(let i=0;i<7;i++)box(90+i*49,285,41,88,'#c9faff',2,9)
 box(44,370,440,21,W,3);box(44,649,440,21,W,3)
 glass(274+Math.max(0,u-.72)*410,645-117*Math.max(0,u-.72),1.45,t,{wet:0,fill:0})
 if(u>.38){let x=340+Math.max(0,u-.72)*410+Math.max(0,.68-u)**2*3150,y=551-117*Math.max(0,u-.72)
 line([697,665,x,y],'#241729',12);e(x,y,24,31,'#b96b39',5);arc(x-9,y-5,13,7,4,'#5f3028',3)}
 for(let i=0;i<42;i++)e(56+i*87%420,245+((i*79+t*65)%485),2,2,'white')
 let x=24-Math.min(1,u*2.3)*522;box(x,180,487,624,'#b2dbce',5,25);box(x+419,348,34,213,'#498291',4,10)
})
layer(36,()=>{glow(57,296,188,'#ffce5552');glow(478,302,168,'#ffbf4435')})
}
