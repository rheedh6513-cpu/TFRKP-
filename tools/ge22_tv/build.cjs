// Build PNG sprite strips. The player sees a 40 s broadcast on a real-time UI clock.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),assert=require('node:assert/strict')
const {scenario}=require('./data.cjs'), {render}=require('./screen.cjs')
const out=path.resolve(__dirname,'../../gfx/interface/TFRKPHN_ge22_tv')
fs.mkdirSync(out,{recursive:true})
sharp.cache(false)
sharp.concurrency(2)
const W=1088,H=584
const rgb=(b,w,h)=>sharp(b,{raw:{width:w,height:h,channels:3}})
function svg(w,h,s){return Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">${s}</svg>`)}
function label(x,y,s,c,v,an='start'){return `<text x="${x}" y="${y}" font-family="Noto Sans CJK KR" font-weight="700" font-size="${s}" fill="${c}" text-anchor="${an}">${v}</text>`}
async function strips(id,frames,width,h){
 const n=frames.length, span=width*3
 assert.equal(W%width,0);assert(width*n<=8192)
 for(let i=0;i<W/width;i++){
   let result=Buffer.alloc(span*n*h)
   frames.forEach((frame,j)=>{
     assert.equal(frame.length,W*h*3)
     for(let r=0;r<h;r++){
       let start=r*W*3+i*span
       frame.copy(result,(r*n+j)*span,start,start+span)
     }
   })
   await rgb(result,width*n,h).png({compressionLevel:7,adaptiveFiltering:false}).toFile(path.join(out,id+'_'+i+'.png'))
 }
}
const crawl=[
 ['서울 동작을','나경원','류삼영'],['강원 원주갑','박정하','원창묵'],['경남 양산을','김태호','김두관'],
 ['전북 전주을','이성윤','정운천','강성희'],['울산 남을','김기현','박성진'],['대전 유성을','황정아','이상민','김찬훈'],
 ['경남 창원 성산','여영국','허성무','강기윤'],['제주 제주을','김한규','김승욱','강순아']
]
async function ticker(){
 const y=20,w=368
 let items=''
 for(let i=0;i<12;i++){
  let x=i*w,row=crawl[i%8]
  items+=label(x+15,y,16,'#ffd571',row[0])+label(x+129,y,16,'#f3f7ff',row.slice(1).join('  ·  '))+`<path d="M${x+w} 6v16" stroke="#556889"/>`
 }
 const length=w*12
 const src=await sharp(svg(length,28,'<rect width="100%" height="100%" fill="#091831"/>'+items)).removeAlpha().raw().toBuffer()
 const frames=[]
 for(let t=0;t<320;t++){
   const buf=Buffer.alloc(W*28*3)
   for(let r=0;r<28;r++){
     const start=(r*length+t*9)*3
     src.copy(buf,r*W*3,start,start+W*3)
   }
   frames.push(buf)
 }
 await strips('crawl',frames,17,28)
}
async function buttons(){
 for(let [k,w,v,c,fc] of [['skip',140,'건너뛰기  〉','#ffce6c','#13223c'],['exit',87,'닫기','#203858','#f4f7fa'],['replay',140,'다시 보기','#314e73','#fff0ba']]){
   await sharp(svg(w,32,`<rect width="${w}" height="32" rx="2" fill="${c}"/>`+label(w/2,22,16,fc,v,'middle'))).png().toFile(path.join(out,k+'.png'))
 }
 await sharp(svg(W,42,'<rect width="1088" height="42" fill="#101f38"/><rect width="1088" height="1" fill="#6f89a3"/>'+label(17,27,16,'#c3d2ea','홍낙모드    /    제22대 총선 개표방송'))).png().toFile(path.join(out,'footer.png'))
}
async function pack(id){
 const edition=scenario(id),frames=[]
 for(let state of edition.states){
   const image=await sharp(render(edition,state)).resize(W,612).removeAlpha().raw().toBuffer()
   frames.push(image.subarray(0,W*H*3))
 }
 await strips('show'+id,frames,136,H)
 const finalLine=svg(W,28,'<rect width="100%" height="100%" fill="#091831"/>'+label(544,20,16,'#ffdb8c','지역구 254석  +  비례대표 46석     /     개표 완료','middle'))
 await rgb(frames.at(-1),W,H).extend({bottom:28,background:'#091831'}).composite([{input:finalLine,left:0,top:H}]).png().toFile(path.join(out,'result'+id+'.png'))
 console.log('compiled',id,edition.total)
}
;(async()=>{
 if(process.argv.length>2)for(let n of process.argv.slice(2))await pack(+n)
 else {await buttons();await ticker();for(let i of [2,3,4])await pack(i)}
})().catch(e=>{console.error(e);process.exitCode=1})
