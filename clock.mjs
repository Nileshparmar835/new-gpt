export const shots=[{camera:[275,510,1.65,0,3,.11],face:'alert',action:'Clock rings'},{camera:[265,490,1.02,61,0,0],face:'joy',action:'Wheel rolls'}]
export function world({a,layer,t,b,u}){
 let {e,box,line,at,grad}=a
 layer(-140,()=>{box(-500,-500,1800,2100,grad(0,980,'#fff7cb','#e8a47b'));for(let j=-4;j<14;j++)box(j*60,0,9,900,'#efb990')})
 layer(0,()=>{box(-300,668,1300,700,'#8c4941');at(b.n==1?270:270+u*216,520,1,.08*Math.sin(t*33),()=>{for(let i of [-1,1]){e(i*73,-105,51,34,'#ed4a41',6);e(i*65,118,28,28,'#241631');e(i*65+14*Math.cos(8*t),118+14*Math.sin(8*t),6,6,'white')}e(0,0,121,121,'#d43737',6);e(0,0,104,104,'#fffddd',4);for(let i=0;i<12;i++)e(Math.cos(i*.524)*90,Math.sin(i*.524)*90,5,5,'black');line([-47,-32,0,0,Math.sin(t*5)*79,-Math.cos(t*5)*79],'#342037',7)})})
}
