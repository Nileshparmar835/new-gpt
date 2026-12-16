const plans=[
[245,441,1.07,25,-32,.4,'Garlanded portrait and a dying lamp'],
[159,493,.97,101,-7,.56,'Approach the shut cupboard'],
[230,596,1.18,-28,51,.21,'A boy plays with a spinning top'],
[270,515,.95,-9,14,.2,'Mother guides him into hiding'],
[310,439,1.33,43,-55,.33,'Her hand signals silence'],
[270,485,1.22,0,0,.36,'Closing doors frame the count'],
[273,440,1.13,-8,-17,.27,'A red scarf through the gap'],
[256,425,1.4,10,-26,.48,'A face turns towards the sound'],
[270,461,2.07,1,-15,.85,'Eyes in the dark'],
[252,509,.92,25,33,.12,'Blue police light washes over the rescue'],
[271,431,1.24,27,-21,.22,'A scarf disappears through the doorway'],
[270,503,.93,-28,-53,.28,'Monsoon night at the old house'],
[225,496,1.08,57,-31,.23,'He hears a knock behind him'],
[270,485,1.44,0,8,1.18,'A lock rattles'],
[270,499,2.22,0,0,.36,'His hand shakes at the latch'],
[270,534,1.24,0,18,.09,'Two leaves of the cupboard swing apart'],
[270,579,1.23,0,-21,.44,'The child is still there'],
[270,450,1.49,0,-4,.22,'Match the hair and eyebrow mark'],
[269,555,1.76,-6,0,.24,'A tear runs down his cheek'],
[269,547,1.6,10,7,.42,'He pleads with someone behind Rohan'],
[237,449,1.28,-36,-36,.23,'Rohan turns'],
[263,447,1.06,82,-48,.45,'Mother emerges in the blue light'],
[171,485,1,120,-45,.22,'Drift from his shoulder into the mirror'],
[295,434,1.21,0,-31,.56,'The scar and scarf return']]
export const shots=plans.map((v,i)=>({camera:v.slice(0,6),action:v[6],face:['dread','shock','memory','alarm'][i%4]}))
export function world({a,c,t,b,amp,u,q,layer}){
const {box,e,p,line,arc,at,grad,label,glow}=a,N=b.n,S=Math.sin,C=Math.cos,I='#0a0916',W='#fce9cb',A='#ffaf56',B='#96edff',red='#b82f36',warm=N>=3&&N<=8,flash=(t%5.1<.12||t%5.1>.21&&t%5.1<.26)
let seed=789,r=()=>((seed=seed*16807%2147483647)/2147483647)
function rain(x,y,w,h){
 for(let i=0;i<125;i++){let j=x+((i*149+t*100)%w),k=y+(i*113+t*630)%h;line([j,k,j+4,k+18],'#b1e4ff60',1)}
}
function room(){
 box(-1200,-900,3000,2600,grad(0,860,...(warm?['#462639','#b36c49','#653632']:['#0c1027','#32506a','#152032'])))
 for(let j=-8;j<17;j++){let x=j*56;box(x,-400,3,1200,'#090c2025');for(let i=0;i<12;i++){let y=i*72;p([x+24,y,x+33,y+18,x+24,y+38,x+15,y+18],'#130e2120')}}
 for(let i=0;i<90;i++){let x=r()*900-170,y=r()*720;line([x,y,x+6,y+7,x-2,y+22,x+8,y+34],'#130c222c',1)}
 box(-800,753,2200,740,grad(753,370,'#0c0b19',warm?'#a05839':'#384158'))
 for(let i=-16;i<17;i++)line([270+i*48,753,270+i*167,1160],'#080914',3)
 for(let y of [760,780,821,906,1057])line([-800,y,1300,y],I,2)
 box(-800,733,2100,23,'#2e1c2a',4)
 for(let x of [-118,461]){
 box(x,180,206,402,'#261928',6);box(x+10,190,186,380,grad(190,380,flash?'#f6fffa':'#18335b','#68a8b7','#253f61'))
 rain(x+10,194,176,345)
 for(let j=1;j<5;j++)box(x+10,190+j*72,186,7,I)
 box(x+94,190,12,384,I);box(x-14,574,232,22,'#3a2534',4)
 for(let j=0;j<5;j++){let k=x+j*33;p([k,155,k+66,155,k+30+S(t)*6,234-j*8,k+12,245-j*8],'#481b38',2)}
 }
 p([480,214,620,260,175,920,-140,920],'#8deeff11')
 glow(475,320,330,warm?'#ff8a3255':'#60e7ff44')
}
function star(x,y,z){line([x-z,y,x+z,y],W,1);line([x,y-z,x,y+z],W,1)}
function person(kind,x,y,z,opt={}){
 let kid=kind==='kid',mom=kind==='mom',bad=kind==='bad',cop=kind==='cop',ghost=opt.ghost,skin=ghost?'#abd9d6':bad?'#995f4b':kid?'#de905a':'#c27a4f',cloth=mom?'#ac3033':kid?'#e9a335':bad?'#262335':cop?'#be925c':'#267888',look=opt.look||0
 let breath=S(t*(kid?5:3))*2.4,step=opt.walk?S(t*10)*21:0
 at(x,y,z,opt.tilt||0,()=>{
 e(0,316,121,14,'#04051087')
 if(mom)e(0,10,106,143,I)
 for(let d of [-1,1]){let k=opt.sit?d*76:d*(30+step),l=opt.sit?192:302-Math.max(0,d*step);line([d*24,171,k,l],I,32);e(k+d*6,l,25,13,I)}
 at(0,breath,1,0,()=>{
 for(let d of [-1,1]){
 let active=opt.reach===d,xx=active?d*133:d*(74+step),yy=active?80+S(t*5)*6:185
 line([d*51,94,d*84,143,xx,yy],I,29);line([d*51,94,d*84,143,xx,yy],cloth,20);e(xx,yy,14,17,skin,3)
 }
 box(-68,56,136,155,grad(56,155,cloth,cloth,'#271e31'),5,35)
 if(mom){p([-73,200,48,62,75,88,32,162,98,313,-89,313],'#851f36',4);line([-69,208,52,69],A,8);line([-80,298,88,298],A,5);for(let j=0;j<5;j++)e(-41+j*20,271,4,4,A)}
 else if(kid){for(let j=0;j<3;j++)box(-66,116+j*29,132,9,'#8f381f');p([0,118,8,136,28,136,12,149,18,167,0,156,-18,167,-12,149,-28,136,-8,136],W,2)}
 else{for(let i=-2;i<3;i++)box(i*24,86,3,113,'#00072040');for(let j=0;j<3;j++)e(0,130+26*j,3,3,W);p([-46,66,-17,120,0,93,18,120,46,66],cloth,3)}
 if(opt.sit){for(let d of [-1,1]){e(d*42,158,44,54,'#343655',4);e(d*42,196,35,23,I,4);e(d*61,129,13,16,skin,3)}}
 at(0,0,1,(opt.angle||0)+.028*S(t*3),()=>{
 if(opt.back){e(0,0,96,107,I);p([-89,-33,-111,-86,-74,-76,-79,-118,-31,-104,9,-130,66,-100,103,-96,89,-45],I);arc(0,-62,70,-51,-9,'#1c3043',13);return}
 for(let d of [-1,1]){e(90*d,9,15,23,skin,4);if(mom)e(96*d,33,8,13,A,3)}
 e(0,-2,96,104,skin,5)
 c.save();c.clip();e(43,14,112,105,'#3a0f2b50');e(-20,-22,91,104,skin)
 p([-99,-43,-5,-18,47,-35,109,23,116,-113,-92,-115],'#15102766')
 if(!warm)box(-110,-115,225,230,grad(-96,194,'#10203980','#12243b1f','#281a395e'))
 c.restore()
 if(mom){p([-97,2,-106,-69,-74,-114,-9,-127,64,-113,100,-74,98,5,68,-34,0,-77,-39,-46,-84,-32],I);e(0,-45,7,7,'#ea242e');line([0,-80,0,-105],'#ae282a',5)}
 else if(cop){box(-105,-108,210,55,'#ad7540',4,16);e(0,-56,108,17,I);e(0,-86,13,14,A)}
 else if(bad){p([-94,0,-119,-92,-62,-138,51,-135,116,-81,98,9,76,-48,-71,-54],I);arc(0,-85,81,-45,3,'#36405a',7)}
 else{p([-91,4,-103,-66,-119,-92,-74,-82,-79,-118,-51,-106,2,-135,-4,-110,69,-126,56,-110,105,-94,85,-79,108,-71,96,0,73,-42,26,-43,49,-67,-31,-36,-19,-59,-71,-38],I);line([-79,-74,-47,-88,-54,-76,-12,-95],'#29374a',6);e(-56,33,4,4,I)}
 for(let d of [-1,1]){
 let xx=d*37+look*7,yy=2,blink=(t+z)%3.79<.1&&!ghost&&!bad
 arc(xx,20,23,17,0,'#511d364a',6)
 if(blink)arc(xx,0,22,12,0,I,5)
 else{e(xx,yy,25,bad?13:kid?29:23,ghost?'#c4ffff':W,4);if(!ghost){e(xx+look*8,yy+2,11,bad?11:15,I);e(xx+look*8-4,yy-4,3,4,'white')}else glow(xx,yy,32,'#eaffffaa')}
 line([xx-23,-30+(bad?d:opt.happy?0:-d)*10,xx+18,-32+(bad?-d:opt.happy?0:d)*10],I,7)
 if(opt.cry){let cy=29+((t*.65+d*.12)%1)*51;line([xx,26,xx,cy],'#87dfffab',3);e(xx,cy,4,7,'#91e6ff');e(xx-1,cy-2,1,2,'white')}
 }
 if(bad){line([61,-46,37,2,26,39],'#59142a',6);for(let j=0;j<3;j++)line([44-j*6,-28+j*14,61-j*6,-20+j*14],I,3);arc(5,45,35,34,-11,I,7);p([-26,43,-7,76,11,87,33,61,23,89,-4,101],I)}
 else if(opt.talk&&amp>.12||opt.gasp){let h=opt.talk?4+amp*19:14;e(0,53,15,h,I);e(0,53+h*.53,8,h*.23,'#ed7676')}
 else arc(0,56,17,opt.happy?14:-12,1,I,4)
 if(cop)e(0,39,37,9,I)
 if(bad){p([-89,75,0,94,84,69,74,118,32,125,63,214,16,204,-8,132,-79,113],red,4);line([-77,96,2,116,78,91],'#fc7754',6)}
 if(opt.shush){line([36,152,7,84,5,38],I,21);line([36,152,7,84,5,38],skin,14);e(9,91,16,21,skin,3)}
 })
 })
 })
}
function wardrobe(open=0,kid=0){
 e(270,813,242,32,'#040715bb')
 box(65,157,410,657,grad(150,660,'#794437','#35202b','#1f1423'),8,10)
 box(86,182,368,599,'#0a0b18',5)
 for(let i=0;i<11;i++)box(92+i*32,200,3,563,'#3f22334a')
 box(94,227,352,8,'#8a4a39',2)
 for(let j=0;j<4;j++){let xx=[114,147,396,423][j];p([xx,228,xx-17,271,xx-16,526,xx+16,541,xx+22,271],['#372136','#23182e','#26283f','#442237'][j],3)}
 box(77,752,386,22,'#623330',3)
 if(kid)person('kid',270,558,.89,{sit:true,gasp:N===17,cry:N>=19,talk:N===20,look:N===20?-1:0,angle:.055*S(t*2)})
 for(let d of [-1,1]){
 let w=182*C(open*1.91),h=65*open
 c.save();c.translate(270+d*183,183);c.transform(-d*w/182,-h/182,0,1,0,0)
 box(0,0,181,591+2*h,grad(0,640,'#82412f','#4a2830','#261629'),5,5)
 for(let i=0;i<28;i++){let x=r()*170+6,y=r()*560;line([x,y,x+2,y+54,x-2,y+89],'#130f1e47',1.3)}
 for(let y of [21,343]){box(17,y,142,y===21?266:222,'#361e29',4,4);box(24,y+7,128,y===21?252:208,'#673533',2,4);box(34,y+16,108,y===21?231:185,null,3,2,'#9e5740')}
 line([90,73,123,159,90,235,56,159,90,73],'#341625',5);e(90,159,10,18,'#b4704b',3)
 box(137,282,28,62,'#956045',4,8);e(151,310,10,17,'#da9655',3);e(149,304,3,5,W)
 c.restore()
 }
 box(51,145,438,37,'#572f31',6,6);box(40,138,458,17,'#a45a39',4,4)
 if(open<.04||N===15){at(270,N===15?500+Math.max(0,u-.83)*780:500,1,N===14?.25*S(38*t):.03*S(4*t),()=>{arc(0,-2,13,-61,0,'#bfa676',8);box(-24,-6,48,48,'#cc904c',4,9);e(0,13,6,7,I);p([0,12,-6,30,6,30],I)})}
}
function mirror(){
 box(73,93,444,721,'#1a111e',9,80);box(85,105,420,697,'#80523c',5,70);box(98,117,394,673,'#bf8553',4,63)
 box(110,131,370,645,grad(121,655,'#101322','#46637e','#171727'),5,55)
 c.save();c.clip()
 for(let j=0;j<6;j++)box(115+j*74,133,4,610,'#11152b55')
 let k=N===23?0:Math.min(1,u*3)
 person(k>.32?'bad':'man',295,417,1.14,{gasp:true,angle:-.04+S(t*2)*.032})
 if(N===24&&u<.17)box(70,100,450,700,'#efffff'+Math.round(230*(1-u/.17)).toString(16).padStart(2,'0'))
 for(let j of [0,31,126])p([122+j,121,153+j,121,48+j,775,15+j,775],'#b0e7ff18')
 if(N===24&&u>.43)for(let j=0;j<9;j++){let x=450,y=324;for(let i=0;i<6;i++){let xx=x+C(j*2.2)*45+S(j+i)*15,yy=y+S(j*2.2)*47+15*C(i);line([x,y,xx,yy],'#c6eafd99',1.4);x=xx;y=yy}}
 c.restore()
}
if(N===12){
 layer(-150,()=>{
 box(-620,-610,1800,2200,grad(0,910,'#080d24',flash?'#f7ffff':'#395a75','#14192e'));glow(387,169,165,'#addfff99');e(387,169,55,55,'#c0e1dd')
 for(let j=0;j<14;j++)e(j*90-300,228+33*S(j+t*.3),98,29,'#24304cce')
 for(let d of [-1,1])for(let i=0;i<14;i++){let x=270+d*(243+r()*141);line([x,940,x+18,330],I,17);e(x+18,282+r()*302,75,129,'#091323')}
 box(-430,735,1400,700,'#0e1727')
 })
 layer(0,()=>{
 box(57,344,426,409,grad(344,410,'#505863','#252339'),5)
 p([12,360,273,197,524,360],I,6);p([47,349,270,216,487,349],'#483142',3)
 for(let j=0;j<8;j++)line([270,222,52+j*61,349],'#21172a',3)
 for(let y of [360,556,746])box(32,y,474,19,'#19172c',4)
 for(let x of [89,221,351])for(let y of [411,605]){box(x,y,92,113,x===351&&y===411?'#ffb762':'#101325',6);line([x+46,y,x+46,y+113],I,6);line([x,y+55,x+92,y+55],I,5)}
 glow(395,461,127,'#ff924b92');box(201,581,130,171,I,6)
 p([211,758,322,758,530,1100,9,1100],'#30435d')
 })
 layer(62,()=>{person('man',165+q*74,733-57*q,.71-.21*q,{back:true,walk:true});rain(-150,-32,850,1055)})
 return
}
layer(-195,room)
layer(0,()=>{
 if(N===1){
 box(106,180,320,446,'#321b24',8,6);box(120,193,292,417,'#dda255',4);box(131,204,270,395,'#4e4950',4)
 c.save();c.clip();person('mom',266,376,.98,{happy:true});box(120,200,302,420,'#c7c4b834');c.restore()
 for(let i=-22;i<=22;i++){let x=266+6.8*i,y=578-345*(i/22)**2;e(x,y,12,14,i%4?'#ec862a':'#ffcd55',2);e(x-3,y-2,4,4,'#ffbf58')}
 box(0,651,536,230,'#3a1c26',5);e(268,681,79,11,I);e(264,664,55,18,'#ad542b',4);e(264,655,51,9,'#ffb647');glow(262,623,170+S(t*9)*14,'#ff8b36a0');p([251,648,266+S(t*10)*7,592,276,645,266,657],'#ffdf61');e(264,643,6,12,W)
 }
 if(N===2||N===13||N===14||N===15)wardrobe(N===15?.045:0)
 if(N===3){
 person('kid',184,565,.81,{happy:true,look:1,sit:true,angle:.14})
 at(327,736,1,.15*S(t*8),()=>{p([-37,-18,37,-18,0,32],'#d54036',4);e(0,-19,37,12,'#ffb454',3);line([0,-16,0,-32],I,6);line([-21,-4,19,-4],W,5);e(21*S(t*22),-18,4,4,W)})
 }
 if(N===4){wardrobe(1);person('kid',113+148*q,549-49*q,.85,{walk:true,look:1,gasp:true});person('mom',371+q*22,422,1.05,{reach:-1,look:-1,angle:-.15})}
 if(N===5){person('mom',350,411,1.18,{shush:true,look:-1,talk:true,angle:-.08});person('kid',108,618,.82,{back:true})}
 if(N===6||N===7||N===8){person('mom',N===6?270:125,414,1.01,{talk:N===6||N===8,look:1});if(N>6)person('bad',N===7?429-153*q:275,413,1.13,{walk:N===7,angle:-.13,look:-1})}
 if(N===9){box(-120,0,810,960,'#120f1d');person('kid',270,456,1.07,{gasp:true,cry:true});box(-110,0,810,960,'#070a21a6');p([133,364,350,395,437,521,137,493],'#ffc1712b')}
 if(N===10){wardrobe(.9);person('kid',267-q*44,559,.84,{cry:true,walk:true});person('cop',421,439,1.04,{reach:-1,look:-1});glow(75,365,410,S(t*10)>0?'#154affac':'#ff244a8a')}
 if(N===11){box(99,147,344,621,I,6);box(119,167,303,572,grad(170,582,'#18233d','#799eb1'));rain(126,167,277,540);person('bad',269+53*q,413,.94-.33*q,{back:true,walk:true});p([239+50*q,460,376+S(t*5)*32,570,364,617,259+50*q,490],red,2);box(106,152,55+q*258,593,'#392336',6)}
 if(N===13)person('man',135,463,1.06,{look:1,angle:-.08+.15*q,gasp:u>.45})
 if(N===15)at(413-125*q+3*S(t*53),638-134*q+Math.max(0,u-.83)*780+3*C(t*45),1,-.74,()=>{box(-23,18,49,301,'#1e696f',4,12);box(-24,-29,48,67,'#c78052',4,18);for(let i=0;i<4;i++)box(-23+12*i,-51-7*S(i),13,43,'#cf8555',2,6);box(-37,-16,16,38,'#cb794b',3,8)})
 if(N===16||N===17||N===19||N===20)wardrobe(N===16?.045+.91*q:.955,true)
 if(N===18){person(u<.48?'man':'kid',270,446,1.04,{look:0,gasp:true});if(Math.abs(u-.48)<.06)box(-90,0,720,1020,'#efffff77')}
 if(N===21||N===22){
 if(N===22){c.save();c.globalAlpha=Math.min(1,.3+u*3);glow(363,414,245,'#84faff8c');person('mom',349,413+S(t*2)*8,1.04,{ghost:true,talk:true,angle:-.08});c.restore()}
 person('man',N===21?226-65*q:128,462,1.15,{back:N===22,look:u>.23?1:-1,gasp:true,angle:q*.14})}
 if(N>=23)mirror()
})
layer(54,()=>{
 if(N===6||N===7||N===8){
 let gap=N===6?250-161*q:N===7?89:89*(1-Math.min(1,Math.max(0,(u-.32)*6)))
 for(let d of [-1,1]){let x=270+d*gap;box(d<0?x-800:x,-270,800,1600,'#180f1b',4);box(x-6,-270,12,1600,'#7a3931');for(let i=1;i<16;i++)line([x+d*i*20,0,x+d*i*20,1100],'#47203055',3)}
 }
 if(N>=23)person('man',N===23?126-q*113:13,559,1.33,{back:true})
})
layer(0,()=>{
 for(let i=0;i<59;i++){let x=i*197%740-91+S(t*.85+i)*17,y=890-((i*119+t*11)%902);e(x,y,.7+i%3*.55,.7+i%3*.55,warm?'#ffe1a488':'#aaeaff55')}
 if(warm)glow(7,403,478,'#ff90243e')
 if(N===24&&u>.86)box(-800,-700,2200,2500,'#070816')
})
}
