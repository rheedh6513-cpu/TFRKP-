// Pack one complete nine-second track per lane. All offsets are on BC1 blocks.
const fs=require('fs'),{execFileSync}=require('child_process')
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const dir='../../../gfx/interface/TFRKPHN_jtv/'
const order=[[0,2,5],[1,7,4],[6,3,8]] // opposition, government, independent
const armCity=[0,2,1] // only these three riders lift a hand
const split=164,frames=36,width=144,height=288
const bit=(m,i)=>(m>>i)&1
module.exports={order,armCity,bit,split,dir}
function compress(raw){
 const d=execFileSync('magick',['-size','5184x288','-depth','8','rgba:-','-alpha','off',
   '-define','dds:compression=dxt1','-define','dds:cluster-fit=true','-define','dds:mipmaps=0','dds:-'],
   {input:raw,maxBuffer:2000000,env:{...process.env,MAGICK_THREAD_LIMIT:'2'}})
 if(d.toString('ascii',84,88)!=='DXT1'||d.length!==128+5184*288/2)throw Error('Expected a single BC1 surface')
 return d
}
// Concatenate three compressed 36-frame regions without an additional encode.
// Width is limited to 7776 by splitting sprites along their vertical centre.
function atlas(name,plates,y,h,half){
 const w=72*108,d=Buffer.alloc(128+w*h/2)
 plates[0].copy(d,0,0,128)
 d.writeUInt32LE(h,12);d.writeUInt32LE(w,16);d.writeUInt32LE(d.length-128,20)
 for(let row=0;row<h/4;row++)for(let i=0;i<108;i++){
  const src=128+((row+y/4)*5184+(i%36)*144+half*72)*2
  plates[Math.floor(i/36)].copy(d,128+(row*w+i*72)*2,src,src+144)
 }
 fs.writeFileSync(dir+name+'_'+half+'.dds',d)
}
async function pack(){
 const data=fs.readFileSync('work/sports.rgba'),bytes=width*height*4
 if(data.length!==bytes*18*frames)throw Error('Incomplete rider set')
 const sky=await loadImage(dir+'sky.png')
 for(let lane=0;lane<3;lane++){
  const rows=[],x=[34,422,228][lane]
  for(const [city,n] of order[lane].entries()){
   rows.push([])
   const source=createCanvas(width,height),s=source.getContext('2d'),im=s.createImageData(width,height)
   const strip=createCanvas(width*frames,height),c=strip.getContext('2d')
   for(let win=0;win<2;win++){
    for(let j=0;j<frames;j++){
     const off=((n*2+win)*frames+j)*bytes
     im.data.set(data.subarray(off,off+bytes))
     // Match the shoulder at the seam to the shared torso. Keep the camera,
     // eye line, head tilt and hand gestures of the original render.
     if(!win && city!==armCity[lane]){
      for(let y=split-16;y<split;y++){
       const a=(y-split+17)/16
       for(let p=y*576;p<(y+1)*576;p++)
        im.data[p]=Math.round(im.data[p]*(1-a)+data[off+frames*bytes+p]*a)
      }
     }
     s.putImageData(im,0,0)
     c.drawImage(sky,(city*3+Math.floor(j/12))*600+x,48,width,height,j*width,0,width,height)
     c.drawImage(source,j*width,0)
    }
    rows[city].push(compress(c.getImageData(0,0,width*frames,height).data))
   }
  }
  for(let half=0;half<2;half++){
   for(let mask=0;mask<8;mask++)atlas('face'+lane+'_'+mask,
    rows.map((r,i)=>r[bit(mask,i)]),0,split,half)
   for(let pose=0;pose<2;pose++)atlas('bike'+lane+'_'+pose,
    rows.map((r,i)=>r[i===armCity[lane]?pose:1]),split,height-split,half)
  }
 }
}
if(require.main===module)pack().catch(e=>{console.error(e);process.exitCode=1})
