const list=[
[270,475,.95,0,77,.3,'Night. A second pair of eyes under the bed'],
[280,478,1.07,-10,0,.25,'The playhead begins to move'],
[270,459,1.39,-14,-30,.35,'Recognition in the phone light'],
[270,516,.96,0,-26,.1,'A memory of tea with Mum'],
[243,485,.89,24,7,.22,'He starts a new recording'],
[270,457,1.02,-50,51,.32,'The bedside clock reads 02:13'],
[176,526,1.64,-16,-21,.31,'His sleeping lips move'],
[171,526,1.48,98,193,.52,'Tilt beneath the mattress'],
[268,722,1.97,3,5,.4,'Something tries the words'],
[272,416,2.04,0,-7,.37,'Eyes dart to the side'],
[270,437,1.05,0,20,.28,'The seventh trace'],
[270,727,2.05,0,-8,.39,'The same mouth in the dark'],
[268,463,1.21,-16,-26,.26,'He lowers the phone'],
[270,421,.93,0,43,.27,'Three knocks at the end of the corridor'],
[268,500,1.24,0,109,.27,'A shadow crosses the strip of light'],
[264,506,1,5,-27,.17,'A thumb hits call'],
[268,476,1.19,11,-42,.38,'He shouts into the phone'],
[270,464,1.19,0,-24,.2,'Mother sees someone opposite'],
[215,523,.98,45,-12,.16,'The silhouette in her chair'],
[266,443,1.07,24,8,.17,'The visitor leans forward'],
[271,455,1.51,0,-15,.32,'A smile too wide'],
[274,432,1.42,-4,-12,.29,'She repeats the phrase'],
[269,486,1.15,1,0,.14,'He cuts the connection'],
[264,497,.9,7,30,.21,'A different door, the same three knocks'],
[270,522,1.17,0,-58,.58,'The voice returns through the wood']]
export const shots=list.map((s,i)=>({camera:s.slice(0,6),action:s[6],face:['uneasy','watch','dread'][i%3]}))
export function world({a,c,t,b,u,q,amp,layer}){
const {box,e,p,line,arc,at,grad,label,glow}=a,N=b.n,I='#090c1c',W='#ffedcf',L='#9ae8e7',S=Math.sin,C=Math.cos,day=N===4
function wall(){
 box(-960,-730,2400,2300,grad(10,820,...(day?['#e9b476','#c98454','#703b3e']:['#10132e','#294461','#29324c','#0b1024'])))
 for(let j=-6;j<19;j++){let x=j*51;box(x,0,3,788,'#090d241f');for(let i=0;i<10;i++)p([x+23,78*i,x+32,78*i+16,x+23,78*i+34,x+14,78*i+16],'#0d122024')}
 box(-690,766,2000,611,grad(766,400,'#131225','#51354a'));box(-600,754,1600,17,'#52373b',4)
 for(let i=-10;i<=10;i++)line([270+54*i,770,270+202*i,1160],I,3)
 for(let i=0;i<7;i++)line([-400,780+13*i*i,1100,780+13*i*i],I,2)
 at(105,319,1,0,()=>{
 box(-143,-175,286,356,'#442b33',5);box(-128,-161,256,329,grad(-162,324,day?'#6bb9bb':'#17275e',day?'#ffdb91':'#378da2'),4)
 e(10,-68,39,39,W);glow(10,-68,101,'#c8eeff85')
 for(let j=0;j<8;j++){let x=-126+31*j,y=19+49*S(j*8);box(x,y,36,166-y,'#152941');for(let k=0;k<4;k++)box(x+7,y+22*k+12,8,11,(k+j)%3?'#2d5264':'#f2a95b')}
 if(!day)for(let i=0;i<64;i++){let x=-121+(i*89+t*59)%236,y=-156+(i*73+512*t)%300;line([x,y,x-7,y+23],'#ceebff75',1.4)}
 for(let y of [-130,-65,0,65,130])line([-128,y,128,y],I,4)
 box(-6,-164,12,336,I);box(-162,178,327,20,'#613835',4)
 for(let d of [-1,1])for(let j=0;j<4;j++){let x=d*(81+14*j);p([x-17,-189,x+18,-189,x+58*d+S(t*2)*12,209,x+23*d,198],j%2?'#5a3248':'#372742',2)}
 })
 for(let i=0;i<3;i++)at(342+i*83,221+36*S(i*5),1,.06*S(i*13),()=>{box(-34,-48,68,96,'#8b5a43',3);box(-26,-41,52,80,'#ebb878');e(4,-18,14,14,'#ce6742');p([-22,33,-16,0,4,14,15,-5,22,33],'#204553')})
 p([-45,250,185,245,683,831,320,853],'#88ceff13')
 glow(100,281,342,day?'#ffca829c':'#68dfff4e')
}
function face(x,y,z,kind='son',opt={}){
 const mom=kind==='mother',evil=kind==='copy',look=opt.look||0
 at(x,y,z,opt.angle||0,()=>{
 if(mom){e(0,-22,109,104,I);e(-85,-75,40,41,I);e(-92,38,15,80,I);e(92,38,15,80,I)}
 for(let d of [-1,1]){e(d*88,11,16,23,'#ad604b',4);if(mom)e(d*91,34,7,13,'#fcbb58',3)}
 e(0,-3,95,105,grad(-96,196,evil?'#1c2034':day?'#f8ba7a':'#b56c53',evil?'#46405a':'#d68b60',evil?'#66475c':'#8c453e'),5)
 c.save();c.clip();p([-111,-94,-12,-88,0,5,47,110,113,103,117,-95],'#140f2f44')
 if(!day){arc(-3,86,80,45,-9,'#77f1ed5c',29);box(-102,-117,211,222,grad(-92,207,'#15173595','#14153220','#1e3f7359'))}c.restore()
 if(mom){
 p([-102,2,-104,-72,-80,-108,-31,-123,25,-122,79,-99,98,-70,99,5,77,-22,18,-50,0,-77,-28,-48,-82,-22],I)
 for(let d of [-1,1])line([d*8,-83,d*29,-66,d*82,-45],'#6a5260',3)
 e(0,-42,7,7,'#e34546');line([0,-110,0,-80],'#d4493b',3)
 }else{
 p([-95,8,-100,-45,-116,-61,-92,-69,-101,-98,-73,-96,-63,-119,-27,-109,1,-132,46,-116,79,-124,72,-101,111,-85,91,-67,108,-55,91,10,77,-33,43,-53,48,-26,3,-53,-33,-33,-17,-58,-76,-35],I)
 line([-69,-88,-47,-97,-9,-90,1,-101,45,-89],'#25304b',6)
 for(let j=0;j<22;j++){let a=j/21*Math.PI;line([Math.cos(a)*70,Math.sin(a)*43+42,Math.cos(a)*72,Math.sin(a)*43+47],'#40263788',2)}
 }
 let blink=opt.sleep||(!evil&&(t+.06*z)%3.37<.1)
 for(let d of [-1,1]){
 let x=d*37+look*7,y=0
 arc(x,22,24,13,0,'#572f434f',7)
 if(blink)arc(x,4,23,12,0,I,5)
 else{
 e(x,y,26,evil?16:opt.wide?30:23,evil?'#ffe5b8':W,4)
 e(x+look*9,y+(opt.down?8:0),evil?5:10,evil?8:14,I)
 e(x+look*9-3,y-4+(opt.down?8:0),3,3,'#fff')
 }
 let tilt=opt.happy||opt.sleep?0:evil?8:-9
 line([x-22,-33+d*tilt,x+1,-39,x+21,-36-d*tilt],I,6)
 }
 if(mom)line([-8,17,-11,25,-3,26],'#5c3647',2)
 if(evil){
 let f=opt.talk?amp*20:0
 c.beginPath();c.moveTo(-59,24);c.quadraticCurveTo(0,58,59,24);c.quadraticCurveTo(0,104+f,-59,24);c.fillStyle=I;c.fill();c.strokeStyle=I;c.lineWidth=4;c.stroke()
 for(let j=-5;j<6;j++){let yy=41-j*j*.39;p([j*9-4,yy,j*9+4,yy,j*9,yy+9],W)}
 }else if(opt.talk&&amp>.09||opt.gasp){
 let h=opt.talk?amp*20+3:10;e(0,50,12+h*.3,h,I);e(0,52+h*.4,8,h*.29,'#cf625e')
 }else arc(0,51,16,opt.happy?14:opt.sleep?0:-9,0,I,4)
 if(opt.sweat){let k=8+46*((t*.61)%1);e(-71,k,4,8,L);e(-72,k-3,1.7,3,W)}
 })
}
function actor(x,y,z,kind,opt={}){
 let mom=kind==='mother',evil=kind==='copy',f=mom?'#008679':evil?'#672137':'#cb473a'
 at(x,y+S(t*3.3)*2,z,0,()=>{
 for(let d of [-1,1]){
 let hold=opt.call&&d===1,xx=hold?103:d*90,yy=hold?22:217
 line([d*59,136,d*101,198,xx,yy],I,34);line([d*59,136,d*101,198,xx,yy],f,26)
 if(!hold)e(xx,yy,16,21,'#bd765b',4)
 }
 box(-87,77,174,289,grad(82,290,f,f,'#251a31'),6,46)
 if(mom){p([-87,244,54,85,83,109,-80,337],'#137969',3);line([-86,240,58,86],'#ffba56',8);arc(0,86,65,154,0,'#ffba52',5)}
 else{arc(0,81,62,87,0,'#ffb159',7);for(let j=0;j<3;j++)box(-83,167+14*j,166,6,'#f2ae64');line([-18,124,-18,185],W,4);line([19,124,19,174],W,4)}
 face(0,0,1,kind,opt)
 if(opt.call){at(95,34,1,.11,()=>{box(-13,-56,32,115,'#172438',4,9);box(-15,-45,6,94,L);e(12,26,17,25,'#bb7353',4);for(let j=0;j<3;j++)line([-2,17+j*9,19,19+j*9],'#85432f',2)})}
 if(opt.read)at(0,145+54*q,1,-.07,()=>{box(-39,-64,78,131,'#1e273b',4,12);e(-19,-45,10,10,I);e(-21,-46,4,4,L);e(37,27,14,27,'#bd7055',4);glow(0,-81,133,'#6be0fa35')})
 })
}
function bedroom(){
 box(-52,348,98,493,'#412438',5,14);box(11,573,563,83,'#492535',5)
 box(16,570,553,57,'#9ba3a4',5,19)
 box(13,632,560,39,'#653739',4);box(30,658,36,174,'#4b2733',5);box(481,658,36,174,'#4b2733',5)
 box(69,672,410,108,'#050616')
 at(141,536,1,-.1,()=>box(-105,-84,207,131,'#bdd4cc',5,37))
 face(152,490, .86,'son',{sleep:true,angle:-1.08,talk:N===7})
 let lift=10*S(t*2)
 p([210,451+lift,311,413+lift,398,444,507,471,588,508,568,634,211,625,225,545],'#256974',5)
 for(let j=0;j<7;j++)line([245+j*49,455+lift+Math.max(0,j-3)*18,262+j*49,547,248+j*49,620],'#93c3ae77',7)
 box(282,299,156,62,I,3,10);label('02:13',360,344,39,'#ff6354');box(266,360,194,10,'#653933',3)
 box(133,599,99,26,I,3,7);e(213,611,5,5,'#ff4154');glow(213,611,39,'#ff2e4a80')
 if([1,8,9,12].includes(N)){
 let v=N===1?Math.max(0,(u-.47)/.53):N===8?q:1
 c.save();c.globalAlpha=v
 for(let d of [-1,1]){e(270+d*37,711,17,7+amp*3,W);e(270+d*37,711,6,7,I)}
 if(N===9||N===12){arc(270,734,47,19+amp*32,0,'#cf776a',3);if(N===12)for(let j=-4;j<=4;j++)e(270+j*8,743-j*j*.45,3,3,W)}
 c.restore()}
}
function mobile(){
 let call=N===16||N===23
 at(270+S(t*3)*3,477,1,-.06+.1*q,()=>{
 box(-181,-335,362,683,'#050718',6,49);box(-169,-322,338,656,grad(-312,628,'#213450','#101425','#0a1724'),3,42)
 box(-48,-310,96,16,I,1,12)
 label(call?'माँ':N===5?'रिकॉर्डिंग':'रात की रिकॉर्डिंग',0,-206,32,W)
 if(call){
 face(0,-60,.71,'mother',{happy:true})
 label(N===23&&u>.46?'कॉल समाप्त':'कॉल लग रही है',0,115,23,L)
 e(0,223,47,47,N===23?'#f34154':'#36c088')
 arc(0,228,24,-25,0,W,10);for(let d of [-1,1])line([d*22,223,d*22,234],W,10)
 }else{
 label(N===5?'00:0'+Math.floor(t%7):'02:13',0,-109,47,L)
 for(let i=-22;i<=22;i++){let yy=4+55*Math.abs(S(i*7.98+t)*C(i*31+t*.3));box(i*6.4-1.7,4-yy,4,yy*2,i/45+.5<u?'#ff6c63':'#62ccdb',0,2)}
 line([-140+280*u,-85,-140+280*u,89],W,2)
 if(N===11){for(let j=0;j<7;j++)e(-105+35*j,131,9,9,j<12*u?'#ff6552':'#3b4f69');label('× '+Math.min(7,1+Math.floor(u*13)),0,232,49,W)}
 else{e(0,189,53,53,'#b83748');if(N===5)box(-16,173,32,32,W,0,6);else p([-12,163,24,189,-12,215],W)}
 }
 if(N!==11)at(147+53*S(t*3),276-(N===5||call?77:12)*S(q*3.14),1,.93,()=>{box(-94,-18,267,64,'#ce8459',5,34);box(-80,-9,53,40,'#ecab80',2,19)})
 })
}
function door(){
 let last=N>21,light=last?'#fa7753':'#ffbf68'
 p([-93,-60,633,-60,437,224,103,224],'#17172a',5)
 p([-93,1025,633,1025,437,763,103,763],'#2b1e2b',3)
 for(let i=0;i<7;i++)line([107+55*i,754,-296+190*i,1083],I,3)
 box(92,175,356,607,'#160e1c',5)
 box(108,191,324,570,grad(195,572,last?'#234452':'#6f3744',last?'#1f354b':'#4f2738','#21192b'),3)
 for(let i=0;i<2;i++)for(let j=0;j<2;j++)box(130+151*i,219+277*j,129,230,null,6,3,'#101323')
 box(244,433,52,7,'#b96840',2)
 e(270,443,11,11,'#ffd39b',4);e(270,443,5,5,I)
 box(376,482,28,86,'#996449',4,6);e(388,520,15,15,'#ffba5c',4)
 if(last){box(191,251,158,63,'#10172a',4,8);label('अमन',270,296,32,'#99d9db')}
 else{arc(270,209,161,152,0,'#9d6339',7);for(let i=-12;i<=12;i++)e(270+13*i,283-i*i*.52,9,10,i%3?A:'#be4430')}
 box(109,755,322,9,light)
 p([111,764,429,764,675,1020,-124,1020],grad(761,200,light+'99','#ee774400'))
 if(N===15||last){
 let x=N===15?125+182*q:274
 for(let d of [-1,1])p([x+d*42-21,754,x+d*42+18,754,x+d*124+45,1022,x+d*124-56,1022],'#0b0a1adc')
 }
 glow(270,729,171,light+'4b')
 if(N===25){
 let k=Math.min(1,Math.max(0,(u-.29)*3.6))
 c.save();c.globalAlpha=k
 for(let d of [-1,1]){e(270+52*d,423,21,13,'#ffb264');e(270+52*d,423,6,12,I);glow(270+52*d,423,65,'#f5252644')}
 arc(270,489,72,65+amp*31,0,'#f98068',5);c.restore()
 }
}
const A='#ffa348'
layer(-180,wall)
layer(0,()=>{
 if([1,6,7,8,9,12].includes(N))bedroom()
 if([2,5,11,16,23].includes(N))mobile()
 if([3,10,13,17].includes(N)){
 actor(270,425,1.24,'son',{wide:true,sweat:N>10,call:N===17,talk:N===17,read:N!==17,down:N<10,look:N===10?(u<.5?1:-1):N===17?-1:0,gasp:N===13,angle:S(3*t)*.035})
 glow(255,577,214,'#59bbfc34')
 }
 if(N===4){
 actor(118,477,.93,'son',{look:1,happy:true})
 actor(405,419,1.06,'mother',{happy:true,look:-1,talk:true,angle:-.08})
 box(-50,667,680,320,grad(667,348,'#ac6438','#4c2932'),5)
 for(let x of [152,344]){e(x,733,68,10,I);e(x+34,690,23,19,null,7,W);box(x-36,664,72,68,W,3,11);e(x,667,36,9,'#884226',3);for(let j=0;j<3;j++)arc(x-15+16*j,656,6,-54-9*S(t*3+j),-73,'#faf1d388',4)}
 }
 if([14,15,24,25].includes(N))door()
 if([18,19,20,21,22].includes(N)){
 box(-150,622,835,320,'#2f2031',6);box(-123,609,849,39,'#b38059',4,8)
 if(N===18||N===22){
 actor(260,428,1.19,'mother',{call:true,wide:true,talk:true,angle:N===18?-.09:.04,look:-1,sweat:N===22})
 }else{
 box(97,269,352,552,'#271626',6,54);box(113,285,320,455,'#4b2437',4,44)
 actor(267+q*12,465,1.12+(N===20?q*.15:0),'copy',{angle:-.1+.14*q,talk:N===21})
 if(N===19)box(73,240,401,549,grad(235,548,'#130d2199','#080916ec','#110e1dcc'),0,45)
 glow(362,419,205,'#ff663829')
 }
 }
})
layer(53,()=>{
 if([18,19,20,22].includes(N)){let x=N===19||N===20?528:0;e(x,710,127,246,I);e(x,488,105,127,'#100e20');arc(x,456,72,-119,0,'#2b233b',7)}
 if(N===24){e(6,651,81,164,I);e(6,460,90,99,I)}
})
layer(0,()=>{
 for(let i=0;i<32;i++){let x=(i*127+S(t*.9+i)*16)%560,y=(i*91-t*12+980)%978;e(x,y,1+i%2,1+i%2,'#cbedff35')}
 if(N===25&&u>.86)box(-300,-200,1250,1600,I)
})
}
