// Broadcast skin, 1:1 pixels. All counts and vote shares are live GUI text.
const {createCanvas,loadImage}=require('@napi-rs/canvas'),fs=require('fs')
const dir='../../../gfx/interface/TFRKPHN_jtv/'
fs.mkdirSync(dir,{recursive:true})
const names=['정원오','김문수','전재수','박형준','유영하','김부겸','오세훈','서병수','이진숙']
const seats=['서울시장','부산시장','대구시장'],order=[[0,1,6],[2,7,3],[5,4,8]]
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
  order[i].forEach((n,k)=>{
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
 // Label the skyline in the empty centre lane only during the relevant race.
 for(let i=0;i<3;i++){
  const strip=draw(144*9,60)
  for(let f=3*i;f<3*i+3;f++){
   const x=144*f
   strip.rect(x,0,144,23,'#324763');strip.tx('후보 단일화',x+72,17,14,white,'center')
   strip.rect(x,23,144,37,navy);strip.tx('양자 대결',x+72,49,21,gold,'center')
  }
  strip.save('duel'+(i+1))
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
function riders(){
 const data=fs.readFileSync('work/sports.rgba'),bytes=144*288*4
 if(data.length!==bytes*18*36)throw Error('Incomplete rider set')
 order.forEach((group,i)=>group.forEach((n,k)=>{
  for(let win=0;win<=1;win++){
   const sheets=[draw(72*108,348),draw(72*108,348)]
   const {a,c,rect,tx}=draw(144,348),image=c.createImageData(144,288)
   for(let j=0;j<36;j++){
    const off=((n*2+win)*36+j)*bytes
    image.data.set(data.subarray(off,off+bytes));c.putImageData(image,0,0)
    const won=win&&j>=17
    rect(0,288,144,23,colors[k]);tx(parties[k],72,305,14,white,'center')
    rect(0,311,144,37,navy);tx(names[n],won?46:72,337,22,white,'center')
    if(won){rect(91,317,46,25,gold);tx('당선',114,335,16,navy,'center')}
    const f=i*36+j
    for(let z=0;z<2;z++)sheets[z].c.drawImage(a,z*72,0,72,348,f*72,0,72,348)
    if(win&&j===30){
     const p=draw(188,282)
     p.c.drawImage(a,0,0,144,168,0,0,188,220)
     p.tx(names[n],94,278,25,gold,'center')
     p.save('final'+n)
    }
   }
   sheets.forEach((s,z)=>s.save('ride'+n+'_'+win+'_'+z))
  }
 }))
}
desk();landscape().then(()=>{if(!process.argv.includes('--layout'))riders()})
