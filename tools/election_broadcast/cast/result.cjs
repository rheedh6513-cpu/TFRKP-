const fs=require('fs'),{createCanvas,loadImage,Path2D}=require('@napi-rs/canvas')
const {cos,sin,PI,min,max}=Math,τ=PI*2
const races=[
 ['서울시장',[[0,'정원오','38.6'],[1,'김문수','36.8'],[2,'오세훈','24.6']]],
 ['부산시장',[[0,'전재수','34.1'],[2,'박형준','37.4'],[1,'서병수','28.5']]],
 ['대구시장',[[1,'유영하','44.3'],[0,'김부겸','41.2'],[2,'이진숙','14.5']]]]
const cv=createCanvas(1600,800),c=cv.getContext('2d')
const party=['더불어민주당','우리공화당','무소속'],tone=['#034cbb','#00724d','#48526a'],bright=['#539aff','#19d99a','#c1cad8'],ink='#091733',paper='#ffffff',gold='#ffdc54'
const clamp=a=>Math.min(1,Math.max(a,0)),out=a=>1-(1-clamp(a))**3
function rect(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
function text(s,x,y,sz,col,align='center',cond=1,numeric=false,track=-.6){
 c.save();c.translate(x,y);c.scale(cond,1);c.font='700 '+sz+'px "'+(numeric?'Inter':'Noto Sans CJK KR')+'"'
 c.fillStyle=col;c.letterSpacing=track+'px';c.textAlign=align;c.fillText(s,0,0);c.restore()
}
function tint(y1,y2,colors){
 let g=c.createLinearGradient(0,y1,0,y2);colors.forEach((a,i)=>g.addColorStop(i/(colors.length-1),a));rect(0,y1,1000,y2-y1,g)
}
function label(x,y,w,h,k){
 c.save();c.translate(x,y);c.transform(1,0,-.17,1,0,0);rect(-w/2+2,0,w,h,k);c.restore()
}
function panel(v,j=-1){
 let [region,roster]=races[v]
 c.save();c.translate(16,20);c.scale(.955,.955)
 rect(0,0,139,36,ink);rect(0,0,4,36,gold)
 text(region,40,25,19,paper,'center',.91)
 text(j<65?'지방선거':'개표 완료',106,23,13,gold,'center',.97)
 c.globalAlpha=out((j-65)/13)
 const sorted=roster.slice().sort((a,b)=>b[2]-a[2])
 sorted.forEach(([p,n,s],i)=>{
  let y=36+i*26
  rect(0,y,139,26,i%2?'#e6ecf6ee':'#fffffff5')
  rect(0,y,4,26,tone[p]);text(n,15,y+19,17,ink,'left',.98)
  text(s,127,y+20,21,tone[p],'right',1,true,-.8)
 })
 c.restore()
}
function row(x,y,d,win,show){
 let [p,n,val]=d
 c.save();c.translate(x,y)
 let width=[87,77,54][p],nx=-170
 label(nx+width/2+2,-66,width,23,tone[p]);text(party[p],nx+width/2,-49,16,paper,'center',.82)
 text(n,nx-4,-1,42,paper,'left',.99,false,-1.5)
 if(win&&show>0){
  c.save();c.globalAlpha*=show
  let mx=nx+width+28
  label(mx,-66,43,23,gold);text('당선',mx,-49,16,ink);c.restore()
 }
 text(val,133,0,80,win?gold:paper,'right',.90,true,-3.6)
 text('%',137,-1,30,win?gold:paper,'left',.96,true)
 rect(-173,14,346,3,'#ffffff60')
 rect(-173,14,346,3,bright[p])
 c.restore()
}
function strip(){
 rect(0,459,1000,41,'#f4f6fc')
 rect(0,459,227,41,'#0a2047')
 text('시도지사',84,487,21,paper);text('16곳',169,487,21,gold)
 ;[[1,8],[0,6],[2,2]].forEach(([p,num],j)=>{
  let x=268+j*255
  rect(x,470,6,20,tone[p]);text(party[p],x+19,487,21,ink,'left')
  text(num,x+183,488,25,tone[p],'right',1,true)
 })
}
const fd=fs.openSync('work/ride.rgba','r'),buf=Buffer.alloc(1600*800*4),pix=c.createImageData(1600,800)
function readScene(v,j){
 if(fs.readSync(fd,buf,0,buf.length,(151*v+j+6)*buf.length)!==buf.length)throw new Error('Incomplete render')
 pix.data.set(buf)
 c.resetTransform();c.putImageData(pix,0,0);c.setTransform(1.6,0,0,1.6,0,0)
}
function render(v,j){
 const next=(v+1)%3
 if(j>=159){readScene(next,j-165);panel(next)}
 else if(j>144){c.setTransform(1.6,0,0,1.6,0,0);rect(0,0,1000,500,ink)}
 else {
  readScene(v,j);panel(v,j)
  const t=j-65, alpha=out(t/15)
  c.save();c.globalAlpha=alpha;c.translate(0,26*(1-alpha))
  tint(282,460,['#03122a00','#0610252e','#05112898','#020c20de','#020b1af8'])
  let q=races[v][1],diff=Math.round(q[0][2]*10)-Math.round(q[1][2]*10)
  row(239,421,q[0],diff>0,out((t-11)/7))
  row(761,421,q[1],diff<0,out((t-11)/7))
  c.globalAlpha*=out((t-5)/8)
  text('격차',500,379,17,paper);text((Math.abs(diff)/10).toFixed(1)+'%p',500,410,26,gold,'center',.96,true)
  rect(499,422,2,17,'#ffffff77')
  c.restore()
 }
 if(j>=137){
  let left=out((j-137)/8),right=out((j-158)/7)
  c.save();c.beginPath();c.rect(0,0,1000,459);c.clip()
  c.transform(1,0,-.23,1,0,0)
  rect(-1170+1168*left+1168*right,0,1192,460,gold)
  rect(-1194+1168*left+1168*right+24*Number(j>=159),0,1188,460,ink)
  c.restore()
  c.save();c.globalAlpha=out((j-141)/5)*(1-out((j-158)/4))
  text('전국동시지방선거',500,193,22,gold);text(races[next][0],500,276,74,paper,'center',1,false,-3)
  c.restore()
 }
 strip()
}
;(async()=>{
 const test=process.argv.includes('preview')
 for(let v=0;v<3;v++){
  if(test){
   for(let j of [7,104]){render(v,j);fs.writeFileSync('../preview/'+(j===7?'wide':'')+v+'.png',cv.toBuffer('image/png'))}
  }else for(let j=0;j<165;j++){
    render(v,j)
    if(!process.stdout.write(Buffer.from(cv.data())))await new Promise(r=>process.stdout.once('drain',r))
  }
 }
})()
