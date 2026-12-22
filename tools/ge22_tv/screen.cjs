const sharp=require('sharp'),fs=require('fs'),P=require('./prov.json').features
const W=1920,H=1080
const white='#f6fbff',pale='#b9cbe3',muted='#91a8c9',gold='#ffd16d',red='#ff4957',blue='#4d9aff',orange='#ff9143',yellow='#ffdb40'
let a=[],d=[]
const box=(x,y,w,h,c,op=1,r=0)=>a.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" opacity="${op}" rx="${r}"/>`)
const path=(p,c,stroke='none',sw=1,o=1)=>a.push(`<path d="${p}" fill="${c}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" opacity="${o}"/>`)
const line=(x,y,X,Y,c='#48618b',w=1,o=1)=>path('M'+x+' '+y+'L'+X+' '+Y,'none',c,w,o)
const circle=(x,y,r,c,s='none',w=0,o=1)=>a.push(`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${s}" stroke-width="${w}" opacity="${o}"/>`)
function txt(x,y,s,v,c=white,b=700,an='start',ls=-.6,f='Noto Sans CJK KR',extra=''){
 a.push(`<text x="${x}" y="${y}" font-family="${f}" fill="${c}" font-weight="${b}" font-size="${s}" text-anchor="${an}" letter-spacing="${ls}" ${extra}>${v}</text>`)
}
function num(x,y,s,v,c=white,b=800,an='start',ls=-1.7){txt(x,y,s,v,c,b,an,ls,'Inter')}
function grad(n,cs,dir='x'){d.push(`<linearGradient id="${n}" x1="0" x2="${dir==='y'?0:1}" y1="0" y2="${dir==='x'?0:1}">${cs.map((v,i)=>`<stop offset="${i/(cs.length-1)}" stop-color="${v.split(' ')[0]}" stop-opacity="${v.split(' ')[1]||1}"/>`).join('')}</linearGradient>`)}
function glow(n,c){d.push(`<radialGradient id="${n}"><stop stop-color="${c}" stop-opacity=".7"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`)}
function svg(el,w=W,h=H){return Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><defs>${d.join('')}</defs>${el.join('')}</svg>`)}
grad('wall',['#0c2243','#091c39','#05142e'],'xy')
grad('header',['#0a142c','#162c52','#081429'])
grad('sweep',['#99cfff 0','#7fc6ff .44','#98dead 0'])
grad('scarlet',['#fb334b','#be142e'],'y')
grad('water',['#112d53','#102547','#0a1c39'],'y')
grad('R',['#ff5361','#e32743'],'xy')
grad('B',['#4293fa','#175ac9'],'xy')
grad('tie',['#f85063','#a065b3','#318af9'])
grad('gold',['#ffe698','#f5b63b'],'y')
grad('ribbon',['#113669','#123064','#0d2548'])
grad('duel',['#9d213b','#451f3a','#171f3e','#143060','#144caa'])
grad('matchtop',['#283f65','#1a3154'],'y')
grad('blackout',['#04122a 0','#06172b .75'],'y')
glow('ocean','#284e7b');glow('emb','#ff4156');glow('frost','#2bafff')
const url=s=>'url(#'+s+')'
const {scenario,labels}=require('./data.cjs')
const inks=['#ff545f','#58a6ff',orange,yellow,'#c8d5e9']
const pics={}
for(let f of fs.readdirSync(__dirname+'/portraits')) pics[f.slice(0,-4)]=fs.readFileSync(__dirname+'/portraits/'+f).toString('base64')
grad('off',['#486386','#344967'],'xy')
grad('mid',['#a8541b','#532e2e','#171f3e','#143060','#144caa'])
const fmt=v=>v.toLocaleString('en-US')
function render(edition,state){
let {sec,live,data,map,shares,pct,clock}=state
let {total,races,id}=edition
a=[]
box(0,0,W,H,url('wall'))
box(0,109,760,841,url('water'))
box(-140,90,1100,885,url('ocean'),.83)
for(let i=0;i<=15;i++)line(3+i*50,111,3+i*50,950,'#7da4e2',.65,.11)
for(let i=0;i<=16;i++)line(0,138+i*50,760,138+i*50,'#7da4e2',.65,.11)
for(let i=0;i<8;i++)for(let j=0;j<9;j++){let x=3+i*100,y=138+j*100;line(x-3,y,x+3,y,'#87add2',1,.24);line(x,y-3,x,y+3,'#87add2',1,.24)}
line(760,112,760,950,'#547092',1.2,.72)
box(0,0,W,110,url('header'));box(0,108,W,2,'#43668a');box(30,107,1100,3,url('sweep'))
// National broadcast identity
path('M48 45H80L70 56H58V83H88V66L100 53V94H48Z',white)
path('M56 51L77 65L116 18L124 23L79 81Z',gold)
txt(136,80,51,'총선',white,900,'start',-3)
num(238,80,55,'2024',gold,900)
line(405,31,405,82,'#647897',1.5)
txt(442,69,32,'제22대 국회의원 선거',white,700,'start',-1)
txt(900,66,22,'홍낙모드   /   선거 특집',muted,700,'start',1)
box(1217,37,80,36,url('scarlet'),1,3);num(1257,63,19,sec===39?'FINAL':'LIVE',white,800,'middle',1)
txt(1316,66,24,'전국 개표율',pale)
num(1552,71,42,pct.toFixed(1),white,800,'end',-1)
num(1557,69,27,'%',white,700)
line(1612,35,1612,80,'#647897')
num(1642,68,25,clock.slice(0,2)==='00'?'04.11':'04.10',pale,600,'start',0)
num(1748,71,40,clock,white,700,'start',-.5)
function title(x,y,v){box(x,y-28,6,29,gold);txt(x+20,y,31,v,white,700,'start',-1)}
title(44,171,'시도별 지역구 1위')
txt(711,170,20,'전국 254석',pale,600,'end')
const X=n=>Math.round((n-127.8)*134+386),Y=n=>Math.round((38.68-n)*130+198)
let maps=P.map(f=>{
 let polys=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates
 let path=polys.map(poly=>poly.map(r=>{if(r[0][0]<125.33||r[0][0]>130.5)return ''
 let pts=r.map(([x,y])=>[X(x),Y(y)]).filter(([x,y],i,z)=>!i||x!=z[i-1][0]||y!=z[i-1][1])
 return pts.length<3?'':'M'+pts.map(p=>p.join(' ')).join('L')+'Z'}).join('')).join('')
 let k=f.properties.code,t=map[k]
 return {k,t,path}
})
// Extruded relief
function paint(y,depth){
 a.push('<g fill-rule="evenodd" transform="translate(0 '+y+')">')
 for(let r of maps){let c=depth?(r.t=='R'?'#892239':'#143b89'):url(r.t)
 path(r.path,c,depth?'#092141':'#dae7f8',depth?.4:1.12)}
 a.push('</g>')
}
paint(5,true)
paint(0,false)
function label(x,y,v,s=23){txt(x,y,s,v,white,700,'middle',-.7,'Noto Sans CJK KR','stroke="#081831" stroke-width="3" stroke-opacity=".36" paint-order="stroke"')}
function pull(x,y,x2,y2,v,side=1,clr=white){
 if(live && v===live.label.split(' ')[0])return
 let dx=side*15
 path(`M${x} ${y}L${x2-dx} ${y2}H${x2}`,'none','#c1dcf5',1.5)
 circle(x,y,3.8,white,'#3a5476',1.2)
 txt(x2+side*10,y2+8,22,v,clr,700,side==1?'start':'end')
}
label(464,314,'강원',26);if(!live?.label.startsWith('경기'))label(324,390,'경기')
label(540,484,'경북',25);label(434,631,'경남',24)
label(279,611,'전북');label(295,723,'전남')
if(!live?.label.startsWith('충남'))label(230,493,'충남',21);label(383,460,'충북',21)
pull(X(126.98),Y(37.56),218,273,'서울',-1)
pull(X(127.29),Y(36.5),135,541,'세종',-1)
pull(X(127.4),Y(36.33),133,587,'대전',-1)
pull(X(126.84),Y(35.16),111,671,'광주',-1)
pull(X(128.59),Y(35.87),611,562,'대구')
pull(X(129.25),Y(35.57),626,616,'울산')
pull(X(129.05),Y(35.18),626,707,'부산')
pull(X(126.54),Y(33.38),297,888,'제주')
pull(X(126.65),Y(37.46),142,363,'인천',-1)
if(live){
 let x=X(live.lon),y=Y(live.lat)
 circle(x,y,19+sec%3*5,gold,gold,1.5,.28)
 circle(x,y,15,'none',gold,3);circle(x,y,7,gold,'#552314',2)
 const rx=x<320?47:603,ry=y<420?(live.label.startsWith('인천')?376:211):y>600?708:402
 const edge=x<320?rx+113:rx
 path('M'+x+' '+(y+(ry<y?-15:15))+' L'+(edge+(x<320?24:-24))+' '+(ry+22)+' H'+edge,'none',gold,2.5)
 box(rx,ry,113,44,url('gold'),1,3);txt(rx+56,ry+31,24,live.label.split(' ')[0],'#102039',900,'middle')
}
for(let i=0;i<3;i++){
 const y=818+i*38
 circle(497,y,7,[red,blue,'#b397d8'][i]);txt(518,y+7,21,['국민의힘','더불어민주당','동률'][i],pale,600)
 num(701,y+7,23,Object.values(map).filter(v=>v===['R','B','tie'][i]).length,white,700,'end',0)
}
const counts=shares.map(([a,b])=>a+b),sum=counts.reduce((a,b)=>a+b)
title(806,171,sec===39?'정당별 최종 의석':'정당별 확보 의석')
txt(1863,169,23,sec===39?'지역구 254석  +  비례대표 46석':'전체 300석     미확정 '+(300-sum)+'석',pale,600,'end')
const edges=total[4]?[808,1080,1350,1528,1701,1867]:[808,1120,1432,1650,1867]
for(let i=0;i<edges.length-1;i++){
 let x=(edges[i]+edges[i+1])/2
 if(i)line(edges[i],218,edges[i],365,'#40557a',1.4)
 box(edges[i]+12,202,edges[i+1]-edges[i]-24,4,inks[i])
 txt(x,248,i<2?27:25,labels[i],white,700,'middle')
 num(x,338,i<2?94:78,counts[i],inks[i],800,'middle',-3)
 txt(x,375,i<2?21:18,'지역구 '+shares[i][0]+(i===4?'':'   비례 '+shares[i][1]),pale,500,'middle',-.4)
}
const b0=809,b1=1865,bw=b1-b0
box(b0,408,bw,22,'#263d60')
let pos=b0
for(let i=0;i<5;i++){
 const w=bw*counts[i]/300
 if(w>0){box(pos,408,w-1,22,inks[i]);box(pos,408,w-1,3,white,.2);pos+=w}
}
for(let [t,n,off,an] of [['과반',151,-8,'end'],['180석',180,-10,'end'],['개헌선',200,10,'start']]){
 let xx=b0+bw*n/300
 line(xx,400,xx,441,n==200?gold:white,2.2)
 txt(xx+off,466,21,n==180?t:t+' '+n,n==200?gold:pale,700,an)
}
txt(810,465,21,'확정 '+sum+'석',pale,500)
const L=805,T=506,D=1868,B=921,M=(L+D)/2
let news=''
if(live){
 const {cand,label,leftParty}=live, {first,diff,status,rates,votes,flip,change,added}=data
 const leader=cand[first],opp=cand[1-first]
 box(L,T,D-L,B-T,url(leftParty?'mid':'duel'))
 box(L,561,370,356,url('emb'),leftParty?.3:.8);box(D-370,561,370,356,url('frost'),.9)
 a.push('<clipPath id="crop"><rect x="805" y="569" width="1063" height="352"/></clipPath><g clip-path="url(#crop)">')
 for(let i=-2;i<=14;i++){
  let x=785+46*i
  path('M'+x+' 570L'+(x-198)+' 921','none','#ffdfe7',1,.075)
  path('M'+(2*M-x)+' 570L'+(2*M-x+198)+' 921','none','#c0e8ff',1,.08)
 }
 // Fixed still cutouts. Only data, background and the map marker change.
 for(let i=0;i<2;i++){
  const x=i?1596:801
  a.push('<image x="'+x+'" y="583" width="276" height="350" href="data:image/png;base64,'+pics[cand[i]]+'"/>')
 }
 a.push('</g>')
 box(L,T,D-L,64,url('matchtop'));box(L,T,154,64,url('gold'))
 txt(L+77,548,26,flip?'역전':status.includes('접전')?status:'격전지','#172441',800,'middle',1)
 txt(985,550,32,label,white,700)
 txt(1624,548,23,'개표율',pale)
 num(1837,550,32,(sec===0?'0.0':data.pc)+'%',white,700,'end',-.6)
 for(let i=0;i<2;i++){
  let cx=i?1465:1208
  txt(cx,659,23,labels[i?1:leftParty],i?'#a2d1ff':leftParty?'#ffcb91':'#ffc5be',700,'middle')
  txt(cx,714,44,cand[i],white,900,'middle',1.4)
  num(cx-11,788,69,sec===0?'0.0':rates[i],white,850,'middle',-3)
  num(cx+72,784,28,'%',white,700,'start',0)
  txt(cx,826,25,fmt(sec===0?0:votes[i])+'표',pale,700,'middle')
 }
 line(M,651,M,817,'#e5f5ff',1,.22)
 const lead=sec===0?'개표 시작':leader+' '+(status.includes('접전')?'우세':status==='당선'?'당선':'당선 '+status)
 box(M-123,584,246,40,url('gold'),1,3);txt(M,613,24,lead,'#172138',800,'middle')
 if(sec===0){box(1099,844,475,11,'#597193')}else{
 let n=4.75*Number(rates[0]),b=4.75*Number(rates[1])
 box(1099,844,475,11,'#8e96ab');box(1099,844,n,11,inks[leftParty]);box(1574-b,844,b,11,blue)
 }
 txt(M,895,25,sec===0?'투표 종료   /   개표 시작':fmt(diff)+'표 차   /   '+(flip?'선두 교체':sec%6===0?'개표 중':fmt(Math.abs(change))+'표 '+(change>0?'확대':'축소')),white,700,'middle')
 if(!sec)news='제22대 총선 투표 종료 … 전국 254개 지역구 개표 시작'
 else if(flip)news=label+'  '+leader+' 역전 … '+opp+'에 '+fmt(diff)+'표 앞서'
 else if(sec%6===0)news=label+'  '+cand.join(' · ')+' 맞대결 … '+fmt(diff)+'표 차'
 else if(!status.includes('접전'))news=label+'  '+leader+' '+(status==='당선'?'당선':'당선 '+status)+' … '+fmt(diff)+'표 차'
 else if(change<0)news=label+'  '+opp+' 추격 … 격차 '+fmt(diff)+'표로 좁혀'
 else news=label+'  '+fmt(added)+'표 추가 개표 … '+leader+' '+fmt(diff)+'표 앞서'
}else{
 box(L,T,D-L,B-T,'#142d50');box(L,T,D-L,64,url('matchtop'))
 txt(L+28,550,30,'주요 격전지 당선인',gold)
 txt(D-26,548,23,'1·2위 표 차',pale,600,'end')
 races.forEach((r,i)=>{
  let y=570+i*58
  if(i%2)box(L,y,D-L,58,'#102542')
  txt(L+28,y+39,24,r.label,white)
  let k=r.who?1:r.leftParty
  circle(L+466,y+29,8,inks[k])
  txt(L+490,y+38,23,labels[k],pale,600)
  txt(L+697,y+40,28,r.cand[r.who],white)
  txt(D-26,y+39,25,fmt(r.history.at(-1).diff)+'표',gold,700,'end')
 })
 news=['국민의힘 199석 … 단독 개헌선까지 단 한 석','국민의힘 164석 … 전시 총선에서 과반 확보','민주당 146석으로 원내 1당 … 어느 당도 과반 못 미쳐'][id-2]
 if(sec!==39)news='주요 격전지 개표 종료 … 인천 계양을 '+races[5].cand[races[5].who]+' 당선'
}
line(L,506,D,506,'#6482a9',1);line(L,B,D,B,'#43679e')
box(0,950,W,81,'#eaf1fb')
path('M0 950H264L229 1031H0Z','#e72742')
path('M254 950H267L232 1031H219Z','#ff5865')
txt(128,1004,32,sec===39?'최종 결과':'개표 속보',white,900,'middle',1)
txt(286,1005,news.length>37?30:34,news,'#102549',800,'start',-1)
line(1595,969,1595,1013,'#92a6ba',2);txt(1757,1001,24,'홍준표 정부  /  총선','#1b395f',700,'middle')
return svg(a)
}
module.exports={render}
