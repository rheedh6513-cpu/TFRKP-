// Broadcast skin, 1:1 pixels. All counts and vote shares are live GUI text.
const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs')
const {order,bit,dir}=require('./lanes.cjs')
fs.mkdirSync(dir,{recursive:true})
const names=['정원오','김문수','전재수','박형준','유영하','김부겸','오세훈','서병수','이진숙']
const seats=['서울시장','부산시장','대구시장']
const parties=['더불어민주당','우리공화당','무소속'],colors=['#064ab5','#007358','#45516a']
const gold='#ffdc62',white='#ffffff',navy='#091c3d'
function draw(w,h){
 const a=createCanvas(w,h),c=a.getContext('2d')
 function rect(x,y,w,h,q){c.fillStyle=q;c.fillRect(x,y,w,h)}
 function tx(s,x,y,z,q=white,align='left'){
  c.font='bold '+z+'px "Noto Sans CJK KR"';c.fillStyle=q;c.textAlign=align;c.fillText(s,x,y)
 }
 function save(name){fs.writeFileSync(dir+name+'.png',a.toBuffer('image/png'))}
 return {a,c,rect,tx,save}
}
function desk(){
 const {rect,tx,save}=draw(942,518)
 rect(0,0,942,518,navy);rect(0,0,942,4,gold)
 rect(0,4,130,54,'#124ec2');tx('선거특집',65,39,22,white,'center')
 tx('전국동시지방선거',150,39,24);tx('광역단체장',580,37,16,'#c7ddff','right')
 tx('주요 지역 득표율',622,37,18);tx('개표 완료',918,37,16,gold,'right')
 rect(0,58,600,396,'#142f57')
 for(let i=0;i<3;i++){
  let y=58+132*i
  rect(600,y,342,132,'#f2f5fb');rect(600,y,342,33,'#203b62')
  tx(seats[i],620,y+23,18);tx('최종',918,y+22,14,'#c1d6f1','right')
  order.forEach((lane,k)=>{
   const n=lane[i]
   let h=y+33+k*33
   if(k===1)rect(600,h,342,33,'#e7ecf5')
   rect(852,h,90,33,k===1?'#192f51':'#0c2347');rect(618,h+8,4,17,colors[k]);tx(names[n],633,h+23,18,navy)
   tx(parties[k],706,h+22,14,colors[k])
  })
 }
 tx('전국 당선',20,494,18,gold)
 for(let j=0;j<3;j++){
  let x=121+j*176;rect(x,479,4,18,['#4ba8ff','#06cea3','#becada'][j])
  tx(parties[j],x+12,494,16)
 }
 save('desk')
 for(const [key,label,width] of [['skip','건너뛰기',132],['replay','다시 보기',132],['exit','닫기',90]]){
  const p=draw(width,38);p.rect(0,0,width,38,key==='exit'?'#ffffff':'#28568f')
  p.tx(label,width/2,25,16,key==='exit'?navy:white,'center');p.save(key)
 }
 for(const [key,q] of [['win','당선'],['out','사퇴'],['union','단일화']]){
  const p=draw(52,24);p.rect(0,0,52,24,key==='win'?gold:'#d3ddea')
  p.tx(q,26,17,14,navy,'center');p.save(key)
 }
}
async function landscape(){
 const city=await loadImage('../stills/cities.png')
 const {a,c,rect,tx,save}=draw(600*9,396)
 for(let frame=0;frame<9;frame++){
  const v=Math.floor(frame/3)
  c.save();c.translate(frame*600,0)
  c.drawImage(city,124,512*v,776,512,0,0,600,396)
  const g=c.createLinearGradient(0,210,0,396)
  g.addColorStop(0,'#07163100');g.addColorStop(1,'#071631ff');rect(0,210,600,186,g)
  // Cut to framed close-ups as the live camera moves in. Keep the entire
  // landscape visible between panels in a two-candidate race.
  if(frame%3!==0){
   rect(0,0,600,396,'#051837aa')
   for(let lane=0;lane<3;lane++){
    let x=34+194*lane
    rect(x-2,46,148,292,'#d3e2ff')
    c.drawImage(city,45+325*lane,512*v+15,227,454,x,48,144,288)
   }
  }
  rect(0,0,165,45,navy);rect(0,0,4,45,gold)
  tx(seats[v],17,31,22);tx('개표',119,29,16,gold)
  for(let m=0;m<3;m++)rect(485+32*m,21,24,5,m===v?gold:white)
  c.restore()
 }
 save('sky')
 // The centre mask includes the top edge of the live landscape. A withdrawn
 // candidate is covered with that city's original skyline and a status caption.
 for(let mask=1;mask<8;mask++){
  const cover=draw(144*9,356)
  for(let f=0;f<9;f++){
   const x=144*f,hidden=bit(mask,Math.floor(f/3))===1
   cover.c.drawImage(a,600*f+228,40,144,hidden?296:8,x,0,144,hidden?296:8)
   if(hidden){
    cover.rect(x,296,144,23,'#324763');cover.tx('후보 단일화',x+72,313,14,white,'center')
    cover.rect(x,319,144,37,navy);cover.tx('양자 대결',x+72,345,21,gold,'center')
   }
  }
  cover.save('cover'+mask)
 }
 const still=draw(600,396);still.rect(0,0,600,396,'#122c54')
 still.tx('지역별 당선인',300,50,25,white,'center')
 for(let i=0;i<3;i++){
  let x=12+i*194;still.rect(x,77,188,300,navy)
  still.c.drawImage(city,290,512*i,434,512,x,77,188,220)
  still.tx(seats[i],x+94,321,16,'#a3c3f3','center')
 }
 still.save('summary')
}
function captions(){
 const data=fs.readFileSync('work/sports.rgba'),bytes=144*288*4
 if(data.length!==bytes*18*36)throw Error('Incomplete rider set')
 for(const [lane,people] of order.entries()){
  for(let mask=0;mask<8;mask++){
   const {rect,tx,save}=draw(144*18,60)
   for(let f=0;f<18;f++){
    const i=Math.floor(f/6),won=bit(mask,i)&&f%6>=3,x=144*f
    rect(x,0,144,23,colors[lane]);tx(parties[lane],x+72,17,14,white,'center')
    rect(x,23,144,37,navy);tx(names[people[i]],x+(won?46:72),49,22,white,'center')
    if(won){rect(x+91,29,46,25,gold);tx('당선',x+114,47,16,navy,'center')}
   }
   save('name'+lane+'_'+mask)
  }
  for(const n of people){
   const off=((n*2+1)*36+30)*bytes
   const {a,c}=draw(144,348),image=c.createImageData(144,288)
   image.data.set(data.subarray(off,off+bytes));c.putImageData(image,0,0)
   const p=draw(188,282)
   p.c.drawImage(a,0,0,144,168,0,0,188,220)
   p.tx(names[n],94,278,25,gold,'center')
   p.save('final'+n)
  }
 }
}
desk();landscape().then(captions)
