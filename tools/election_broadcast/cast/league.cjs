// Three alternate camera plates from the mod's existing candidate portraits.
// The other six are cut by masks.cjs. Coordinates are in the 156 x 210 portraits.
const fs=require('fs'),{createCanvas,loadImage,Path2D}=require('@napi-rs/canvas')
const people=[
 ['oh_se_hoon','M25 83 Q14 2 78 3 Q143 0 130 84 Q136 95 119 119 Q107 153 80 155 Q49 153 38 123 Q22 110 25 83Z',78,92,2.23],
 ['seo_byung_soo','M37 68 C34 -7 156 0 124 82 Q114 137 74 142 Q39 135 39 100Z',79,77,2.49],
 ['lee_jin_sook','M3 85 C12 21 38 -4 74 0 Q140 -5 152 92 Q155 156 112 151 Q76 179 43 148 Q-7 150 3 85Z',78,83,2.11]
]
;(async()=>{
 for(const [i,[person,path,x,y,scale]] of people.entries()){
  const raw=fs.readFileSync('work/1.rgba'),a=createCanvas(1774,887),c=a.getContext('2d')
  for(let j=0;j<887;j++)for(let k=1030;k<1720;k++){
   const o=4*(j*1774+k)
   if(j<315 || (j<346 && Math.abs(k-1334)<113))raw[o+3]=0
   if(i!==1 && raw[o+1]>raw[o]+7){
    const l=raw[o+1];raw[o]=l*.96;raw[o+1]=l;raw[o+2]=Math.min(255,l*1.1)
   }
  }
  let d=c.createImageData(1774,887);d.data.set(raw);c.putImageData(d,0,0)
  const im=await loadImage('../../../gfx/leaders/KOR/TFRKPHN_'+person+'.png')
  c.fillStyle='#905b41';c.fillRect(1282,306,103,58)
  c.save();c.translate(1334,247);c.scale(scale,scale);c.translate(-x,-y)
  c.clip(new Path2D(path));c.drawImage(im,0,0);c.restore()
  fs.writeFileSync('work/'+(i+6)+'.rgba',c.getImageData(0,0,1774,887).data)
 }
})()
