export const shots=[{camera:[270,620,1.8,0,-35,-.4],face:'wonder',action:'Reflected moon drifts'},{camera:[270,430,1,0,12,-.1],face:'joy',action:'Reveal pond and sky'}]
export function world({layer,a,t}){
 const {box,e,grad,glow,arc}=a
 layer(-180,()=>{box(-400,-400,1600,2000,grad(0,970,'#101032','#476ba2'));for(let i=0;i<107;i++)e(i*179%780,i*289%865,1.3,1.3,'white');glow(270,236,128,'#f9eea080');e(270,236,61,61,'#ffe389');e(291,213,55,55,'#262953')})
 layer(0,()=>{box(-500,464,1700,900,grad(464,500,'#215380','#10142e'));e(270,651,58,59,'#ffdb80');e(291,674,55,55,'#203758');for(let i=0;i<75;i++)arc(i*79%850-110+Math.sin(t*3+i)*20,473+i*6,51,3,0,'#76c5e8aa',2)})
}
