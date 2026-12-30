// Compare every selected lane with the lossless render. The reference includes
// the same city background, since the BC1 frame itself is opaque.
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const {execFileSync}=require('child_process')
const {order,armCity,bit,split,dir}=require('./lanes.cjs')
const fs=require('fs'),assert=require('node:assert/strict')
const W=144,H=288,F=W*H*4
const read=name=>fs.readFileSync(dir+name+'.dds')
function halves(name){
 return [0,1].map(h=>execFileSync('magick',['dds:-','-depth','8','rgba:-'],
  {input:read(name+'_'+h),maxBuffer:6*1024*1024}))
}
function checkPacking(lane,half){
 // Each city's block must be identical wherever that city has the same result.
 const key='face'+lane+'_',lo=read(key+'0_'+half),hi=read(key+'7_'+half)
 for(let m=1;m<7;m++){
  const test=read(key+m+'_'+half)
  for(let i=0;i<3;i++)for(let y=0;y<split/4;y++){
   const ref=bit(m,i)?hi:lo,start=128+(y*3+i)*36*72*2,end=start+36*72*2
   assert(test.subarray(start,end).equals(ref.subarray(start,end)),key+m+' city '+i)
  }
 }
}
async function compare(){
 const sky=await loadImage(dir+'sky.png')
 const data=fs.readFileSync('work/sports.rgba')
 const src=createCanvas(W,H),a=src.getContext('2d'),p=a.createImageData(W,H)
 const b=createCanvas(W,H).getContext('2d')
 let sum=0,min=100,count=0
 for(let lane=0;lane<3;lane++){
  checkPacking(lane,0);checkPacking(lane,1)
  const x=[34,422,228][lane]
  const bodies=[0,1].map(m=>halves('bike'+lane+'_'+m))
  for(let win=0;win<2;win++){
   const faces=halves('face'+lane+'_'+(win?7:0))
   for(let t=0;t<108;t++){
    const city=Math.floor(t/36),n=order[lane][city],offset=((n*2+win)*36+t%36)*F
    const body=bodies[armCity[lane]===city?win:1]
    b.drawImage(sky,600*Math.floor(t/12)+x,48,W,H,0,0,W,H)
    p.data.set(data.subarray(offset,offset+F));a.putImageData(p,0,0);b.drawImage(src,0,0)
    const ref=b.getImageData(0,0,W,H).data
    let mse=0
    for(let y=0;y<H;y++)for(let u=0;u<W;u++){
     const line=y<split?faces:body,s=line[u>=72?1:0]
     const j=((y<split?y:y-split)*7776+t*72+(u%72))*4
     for(let k=0;k<3;k++)mse+=(s[j+k]-ref[(y*W+u)*4+k])**2
    }
    mse/=W*H*3
    min=Math.min(min,10*Math.log10(65025/mse))
    sum+=mse;count++
   }
  }
 }
 const db=10*Math.log10(65025*count/sum)
 console.log(count+' frames, RGB PSNR '+db.toFixed(2)+' dB, minimum '+min.toFixed(2)+' dB')
 assert(count===648&&db>=28&&min>=22,'Check the camera, layer alignment and BC1 output')
}
compare().catch(e=>{console.error(e);process.exitCode=1})
