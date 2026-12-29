// CP Clara-Vale V2: fasad klinik malam-subuh gaya borough (teknik/feel preview,
// tanpa bus/sign/karakter echo). Eksterior: fasad berlapis jendela amber besar,
// awning, lampu, tanah terang kontras, sign klinik teks terbaca + salib hijau.
// Interior (room): dinding kayu hangat merah/coklat, jendela amber, jam, lampu.
import * as T from 'three';
const material=(color:string)=>new T.MeshStandardMaterial({color,roughness:.76});
function artwork(w:number,h:number,paint:(g:CanvasRenderingContext2D)=>void){
 const c=document.createElement('canvas');c.width=w;c.height=h;paint(c.getContext('2d')!);
 const m=new T.CanvasTexture(c);m.colorSpace=T.SRGBColorSpace;m.anisotropy=4;return m;
}
export function clinicBorough(scene:T.Scene,p:any){
 const wood='#552722',brass='#d18e39',mint='#164645',cream='#ffe3aa',ground='#e5edfa',ink='#162035';
 const root=new T.Group();scene.add(root);
 const box=(x:number,y:number,z:number,w:number,h:number,d:number,color:string|T.Material)=>{
 const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof color==='string'?material(color):color);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;root.add(m);return m};
 function panel(x:number,y:number,z:number,w:number,h:number,map:T.Texture){
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map}));m.position.set(x,y,z);root.add(m);return m}
 const glow=(color:string)=>new T.MeshBasicMaterial({color});
 const wall=(x:number,y:number,z:number,w:number,h:number,c:string,planks=false)=>{
 const map=artwork(512,512,g=>{g.fillStyle=c;g.fillRect(0,0,512,512);
 for(let i=0;i<16;i++)for(let j=-1;j<5;j++){
 const a=(j*128+(i%2)*64),b=i*32;
 g.fillStyle='rgba(12,6,20,.28)';g.fillRect(a,b,128,32);
 g.fillStyle=c;g.fillRect(a+1,b+1,planks?130:125,29);
 g.fillStyle='rgba(255,214,164,'+(.095*(1+Math.sin(i*13+j*41)))+')';g.fillRect(a+2,b+2,124,28);
 g.fillStyle='#ffebc222';g.fillRect(a+2,b+2,123,2)}
 for(let i=0;i<22000;i++){g.fillStyle=i%2?'#ffffff18':'#00000018';g.fillRect((i*913.47)%512,(i*i*.169)%512,planks?7:2,1)}});
 map.wrapS=map.wrapT=T.RepeatWrapping;map.repeat.set(w/10,h/9);box(x,y,z,w,h,.5,new T.MeshStandardMaterial({map}))};
 const label=(s:string)=>artwork(768,150,g=>{g.fillStyle='#112d31';g.fillRect(0,0,768,150);g.strokeStyle='#e2ad55';g.lineWidth=6;g.strokeRect(6,6,756,138);g.fillStyle='#ffe6a4';g.textAlign='center';g.font='bold 75px Georgia';g.fillText(s,384,103,710)});
 const lamp=(x:number,y:number,z:number)=>{
 box(x,y,z,.62,1,.53,glow('#ffdda0'));for(const j of [-1,1]){box(x,y+j*.57,z,.89,.17,.8,ink);box(x+j*.31,y,z+.29,.082,1.2,.1,ink)}
 const l=new T.PointLight(0xff9b39,13,6);l.position.set(x,y,z+.81);root.add(l)};
 const clock=(x:number,y:number,z:number)=>{
 const map=artwork(512,512,g=>{g.fillStyle='#124538';g.fillRect(0,0,512,512);g.fillStyle='#ffe9b7';g.beginPath();g.arc(256,256,225,0,7);g.fill();g.strokeStyle='#b58033';g.lineWidth=20;g.stroke();
 g.fillStyle='#29201d';g.font='bold 52px Georgia';g.textAlign='center';for(let i=1;i<=12;i++)g.fillText(String(i),256+165*Math.sin(i*Math.PI/6),274-165*Math.cos(i*Math.PI/6));
 // jarum jam 05.00: pendek ke 5, panjang ke 12
 g.strokeStyle='#29201d';g.lineWidth=20;g.beginPath();g.moveTo(256,256);g.lineTo(256+118*Math.sin(5*Math.PI/6),256-118*Math.cos(5*Math.PI/6));g.stroke();
 g.lineWidth=13;g.beginPath();g.moveTo(256,256);g.lineTo(256,256-168);g.stroke();
 g.fillStyle='#b32924';g.beginPath();g.arc(256,256,17,0,7);g.fill()});
 box(x,y,z,2.9,3,.4,mint);panel(x,y,z+.25,2.87,2.87,map)};
 const win=(x:number,y:number,z:number,light:string)=>{
 box(x,y,z,3.9,4.65,.3,wood);box(x,y,z+.2,3.5,4.15,.16,glow(light));for(let j=-1;j<=1;j++)box(x+j*1.1,y,z+.28,.112,4.3,.17,mint);
 for(const j of [-1,1]){box(x,y+j*.79,z+.33,3.69,.14,.16,mint);box(x,y+j*2.26,z+.34,4.3,.22,.55,cream)}};
 const cross=(x:number,y:number,z:number,s=1)=>{
 box(x,y,z,2.2*s,2.2*s,.18,glow('#fff6e0'));
 box(x,y,z+.14,.52*s,1.55*s,.1,glow('#1d9e6c'));box(x,y,z+.14,1.55*s,.52*s,.1,glow('#1d9e6c'))};
 if(p.room){
 wall(0,6,-5,38,14,'#925139',true);
 box(0,-.23,2,50,.44,40,'#714435');
 for(let i=-8;i<=8;i++)box(0,.003,1.5*i,42,.009,.018,wood);
 box(0,.02,0,15,.02,7,'#86373f');for(const j of [-1,1])box(0,.038,j*3,15,.02,.085,brass);
 for(const y of [.4,2.2,8.6])box(0,y,-4.6,37,.23,.52,wood);
 win(-3.9,5,-4.35,'#f9af5c');clock(1,6,-4.24);lamp(3.4,5.9,-4);cross(5.6,6.4,-4.5,.8);
 for(const x of [-6.1,-1.69])for(let j=0;j<4;j++)box(x+j*.17,4.93,-3.72+.03*(j%2),.17,5.8,.3,j%2?'#903335':'#ac4846');
 box(.5,1.31,-3.81,5,2.58,1.25,wood);
 for(let j=0;j<3;j++){box(.5,1+j*.64,-3.14,4.65,.54,.12,'#a5603b');for(const x of [-.75,1.75])box(x,1+j*.64,-3,.17,.14,.16,brass)}
 for(let j=0;j<5;j++)box(-.74+j*.28,3,-3.7,.25,.8+.2*Math.sin(j),.48,[mint,brass,'#95282a'][j%3]);
 }else{
 box(0,-.21,0,100,.4,70,ground);
 // trotoar/jalan depan klinik: strip basah gelap + kerb terang (depth foreground)
 box(0,.02,3.4,60,.05,3.2,'#8d94a6');
 for(let i=-9;i<=9;i++)box(i*2.2,.055,3.4,2.0,.04,.16,'#c7cede');
 const labels=['LOKER OBAT','RUANG PERIKSA','KLINIK','BUKA 05.00','SERAH TERIMA'];
 for(let i=-2;i<=2;i++){
 const x=i*11;wall(x,8,-10,10.96,17,['#95462f','#65343c','#783629','#2b5955','#814139'][i+2]);
 for(const j of [-1,1]){win(x+j*2.51,11.1,-9.56,'#f9af5c');win(x+j*2.52,3.34,-9.52,'#ffcf7d')}
 box(x,7.82,-9,11,.41,2.4,ground);box(x,7.32,-9.23,11,.59,1.53,mint);
 panel(x,6.14,-8.8,7.21,1.25,label(labels[i+2]));
 for(let j=-5;j<=5;j++)box(x+j*.91,5.22,-8.55,.91,.36,2,j%2?'#a02d33':cream).rotation.x=.24;
 for(const j of [-1,1])box(x+j*5,4,-9,.4,8,.75,wood);
 }
 cross(0,8.9,-8.7,1.05);
 for(const x of [-7,7]){box(x,3.6,-3,.28,7.3,.28,ink);lamp(x,7.6,-3)}
 for(let i=0;i<18;i++)box((i-9)*2,.06,-2.9,1.98,.13,.8,'#99a0ad');
 const rim=new T.DirectionalLight(0x9bc1ff,2.15);rim.position.set(2,4,-6);scene.add(rim);
 }
 return [];
}
