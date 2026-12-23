// Reassemble game assets to check the final texture against the full result and render an optional preview.
const fs=require('fs'),sharp=require('sharp'),path=require('path'),assert=require('node:assert/strict')
const {once}=require('events'),{spawn}=require('child_process'),{scenario}=require('./data.cjs')
const root=path.resolve(__dirname,'../..')
const dir=root+'/gfx/interface/TFRKPHN_ge22_tv/'
const base='TFRKPHN_ge22_tv'
const gui=fs.readFileSync(root+'/interface/'+base+'.gui','utf8'),gfx=fs.readFileSync(root+'/interface/'+base+'.gfx','utf8')
const scripts=fs.readFileSync(root+'/common/scripted_guis/'+base+'.txt','utf8')
const w=1088,h=612,body=584
const dst=process.argv[2]
const file=k=>sharp(dir+k+'.png').removeAlpha()
async function decode(key,count,width,height,n){
 const list=[]
 for(let i=0;i<count;i++){
   let name=key+'_'+i
   const tex=await file(name).raw().toBuffer({resolveWithObject:true})
   assert.equal(tex.info.width,width*n)
   assert.equal(tex.info.height,height)
   assert.equal(tex.info.channels,3)
   assert(tex.info.width<=8192)
   assert(gfx.includes(name+'.png" noOfFrames = '+n+' animation_rate_fps = '+(n/40)+' looping = no play_on_show = yes'))
   assert(gui.includes(name+'" position = { x = '+width*i+' y = '+(height===body?0:body)+' }'))
   list.push(tex.data)
 }
 return function(frame,b){
   for(let i=0;i<count;i++){
     for(let y=0;y<height;y++){
       const offset=(y*n+frame)*width*3
       list[i].copy(b,((y+(height===body?0:body))*w+i*width)*3,offset,offset+width*3)
     }
   }
 }
}
function pack(frame){return sharp(frame,{raw:{width:w,height:h,channels:3}})}
async function check(){
 const ticker=await decode('crawl',64,17,28,320)
 for(let id of [2,3,4]){
   const scen=scenario(id)
   const gyeyang=scen.races.find(r=>r.seat==='인천광역시 계양구 을')
   assert.equal(gyeyang.cand[gyeyang.who],'이재명')
   assert.equal(gyeyang.history.at(-1).first,gyeyang.who)
   assert.equal(gyeyang.history.at(-1).status,'당선')
   for(let mode of ['play','final']){
     let name=base+'_'+id+'_'+mode
     assert(gui.includes('name = "'+name+'_window"'))
     for(let k of ['exit',mode==='play'?'skip':'replay'])assert(gui.includes(name+'_'+k+'"')&&scripts.includes(name+'_'+k+'_click ='))
   }
   const update=await decode('show'+id,8,136,body,40)
   const buf=Buffer.alloc(w*h*3)
   for(let s of scen.states){
     update(s.sec,buf);ticker(8*s.sec,buf)
     if(dst&&[0,4,9,16,20,27,34,39].includes(s.sec))await pack(buf).png().toFile(dst+'/'+id+'-'+s.sec+'.png')
   }
   const final=await file('result'+id).raw().toBuffer()
   assert(buf.subarray(0,w*body*3).equals(final.subarray(0,w*body*3)))
   console.log('checked',id,scen.total,scen.races.map(r=>r.cand[r.who]))
   if(dst&&id===2){
     const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','rawvideo','-s',w+'x'+h,'-r','8','-pixel_format','rgb24','-i','-','-c:v','libx264','-threads','3','-preset','fast','-crf','14','-vf','fps=24,format=yuv420p','-movflags','+faststart',dst+'/HongNak_GE22_Live.mp4'],{stdio:['pipe','inherit','inherit']})
     const exit=once(ff,'exit')
     for(let n=0;n<320;n++){
       if(n%8===0)update(n/8,buf)
       ticker(n,buf)
       if(!ff.stdin.write(Buffer.from(buf)))await once(ff.stdin,'drain')
     }
     ff.stdin.end()
     assert.equal((await exit)[0],0)
   }
 }
}
check().catch(e=>{console.error(e);process.exitCode=1})
