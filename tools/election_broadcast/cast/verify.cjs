// Rebuild the layers from the shipped .gui/.gfx, including their visibility rules.
// This is an offline consistency check, not a substitute for running HOI4.
const fs=require('fs'),assert=require('node:assert/strict'),{createCanvas,loadImage}=require('@napi-rs/canvas')
const file=p=>fs.readFileSync('../../../'+p,'utf8'),stem='TFRKPHN_jtv'
const gui=file('interface/'+stem+'.gui'),gfx=file('interface/'+stem+'.gfx')
const sg=file('common/scripted_guis/'+stem+'.txt')
const loc=file('localisation/korean/'+stem+'_l_korean.yml')
const tex={},rules={},widgets=[],W=942,H=518
const {order,armCity,bit,split,dir}=require('./lanes.cjs')
const {execFileSync}=require('child_process')
for(const m of gfx.matchAll(/name = "(\w+)" texturefile = "(.*?)"([^}]*)/g)){
 const buf=fs.readFileSync('../../../'+m[2]),dds=m[2].endsWith('.dds')
 const w=dds?buf.readUInt32LE(16):buf.readUInt32BE(16),h=dds?buf.readUInt32LE(12):buf.readUInt32BE(20)
 const count=Number(m[3].match(/noOfFrames = (\d+)/)?.[1]||1)
 assert(w<=8192 && w%count===0 && h<=8192)
 if(dds){
  assert.equal(buf.toString('ascii',0,4),'DDS ')
  assert.equal(buf.toString('ascii',84,88),'DXT1')
  assert.equal(buf.readUInt32LE(28),1)
  assert.equal(buf.length,128+w*h/2)
  assert.equal(count,108)
  assert.equal(w/count,72)
  assert.equal(h,m[1].includes('_face')?split:288-split)
 }
 if(count>1)assert(m[3].includes('animation_rate_fps = '+count/9+' looping = yes play_on_show = yes'))
 tex[m[1]]={buf,w:w/count,h,count,dds,bytes:dds?w*h/2:w*h*4}
}
function expression(src){
 const tokens=src.split(/\s+/)
 function group(op){
  let tests=[]
  while(tokens.length && tokens[0]!=='}'){
   const key=tokens.shift()
   assert.equal(tokens.shift(),'=')
   const value=tokens.shift()
   if(value==='{'){
    assert(['NOT','AND','OR'].includes(key))
    tests.push(group(key));assert.equal(tokens.shift(),'}')
   }else{
    assert.equal(key,'has_country_flag')
    tests.push(flags=>flags.has(value))
   }
  }
  assert(tests.length)
  if(op==='OR')return f=>tests.some(t=>t(f))
  if(op==='NOT'){assert.equal(tests.length,1);return f=>!tests[0](f)}
  return f=>tests.every(t=>t(f))
 }
 const result=group('AND')
 assert(!tokens.length)
 return result
}
for(const m of sg.matchAll(/(\w+)_visible = \{ (.+) \}$/gm))rules[m[1]]=expression(m[2])
for(const m of gui.matchAll(/(iconType|buttonType|instantTextBoxType) = \{ name = "(\w+)" position = \{ x = (\d+) y = (\d+) \} (.*)/g)){
 const [_,type,id,xs,ys,attrs]=m,x=+xs,y=+ys
 const sprite=attrs.match(/spriteType = "(\w+)"/)?.[1]
 const key=attrs.match(/text = "(\w+)"/)?.[1]
 const value=key&&loc.split('\n').find(s=>s.startsWith(' '+key+':0 '))?.match(/\[\?(\w+)\|(\d)\]([%곳])/)
 if(key)assert(value,key)
 else assert(tex[sprite],sprite)
 if(type==='buttonType')assert(sg.includes(id+'_click = {'))
 const w=key?+attrs.match(/maxWidth = (\d+)/)[1]:tex[sprite].w
 assert(x+w<=W&&y+(key?25:tex[sprite].h)<=H,id)
 widgets.push({id,sprite,x,y,w,value})
}
for(const name of Object.keys(rules))assert(widgets.some(e=>e.id===name))
function select(mode,flags){
 return widgets.filter(e=>e.id.startsWith(stem+'_'+mode+'_')&&(!rules[e.id]||rules[e.id](flags)))
}
const ids=[[0,1,6],[2,7,3],[5,4,8]]
function setup(config){
 const flags=new Set()
 config.forEach(([party,drop],i)=>{
  flags.add('TFRKPHN_jl_w'+(i+1)+'_'+party)
  if(drop)flags.add('TFRKPHN_jl_'+drop+(i+1))
 })
 return flags
}
const variants=[['o'],['g'],['t'],['o','dun'],['g','dun'],['o','uni_ok'],['g','uni_ok']]
const memory=list=>[...new Set(['GFX_TFRKPHN_jtv_desk',...list.map(e=>e.sprite).filter(Boolean)])]
 .reduce((sum,k)=>sum+tex[k].bytes,0)
let tests=0,peak=0,summary=0
for(const a of variants)for(const b of variants)for(const d of variants){
 const config=[a,b,d],flags=setup(config)
 for(const mode of ['race','result']){
  const list=select(mode,flags),has=x=>list.some(e=>e.id===stem+'_'+mode+'_'+x)
  assert.equal(list.filter(e=>e.sprite?.endsWith('_win')).length,3)
  config.forEach(([winner,drop],i)=>ids[i].forEach((n,k)=>{
   const won='ogt'[k]===winner
   assert.equal(has('win'+n),won)
   assert.equal(has('share'+n),!(k===2&&drop==='dun'))
   if(k===2){
    assert.equal(has('out'+n),drop==='dun')
    assert.equal(has('union'+n),drop==='uni_ok')
   }
   if(mode==='result')assert.equal(has('final'+n),won)
  }))
  if(mode==='result'){
   summary=Math.max(summary,memory(list))
   assert(!list.some(e=>e.sprite&&tex[e.sprite].count>1))
   continue
  }
  peak=Math.max(peak,memory(list))
  const cover=config.reduce((mask,[,drop],i)=>mask+(drop?1<<i:0),0)
  for(let m=1;m<=7;m++)assert.equal(has('cover'+m),m===cover)
  for(let lane=0;lane<3;lane++){
   assert.deepEqual(order[lane],ids.map(row=>row[lane]))
   const mask=config.reduce((mask,[win],i)=>mask+(win==='ogt'[lane]?1<<i:0),0)
   for(let m=0;m<8;m++){
    assert.equal(has('name'+lane+'_'+m),m===mask)
    for(let h=0;h<2;h++)assert.equal(has('face'+lane+'_'+m+'_'+h),m===mask)
   }
   for(let h=0;h<2;h++)for(let p=0;p<2;p++)
    assert.equal(has('bike'+lane+'_'+p+'_'+h),p===bit(mask,armCity[lane]))
  }
 }
 tests++
}
// Evaluate the click actions in order, including both paths to close.
function click(key,flags){
 const line=sg.split('\n').find(s=>s.includes(stem+'_'+key+'_click ='))
 assert(line)
 for(const [,op,name] of line.matchAll(/(set|clr)_country_flag = (\w+)/g))
  if(op==='set')flags.add(name);else flags.delete(name)
}
const state=new Set([stem+'_open'])
const gates=[...sg.matchAll(/visible = \{ original_tag = KOR (.+) \}/g)].map(m=>expression(m[1]))
for(const [action,race,end] of [['',true,false],['race_skip',false,true],['result_replay',true,false],
 ['race_skip',false,true],['result_exit',false,false],['race_exit',false,false]]){
 if(action==='race_exit')state.add(stem+'_open')
 if(action){
  click(action,state)
  const line=sg.split('\n').find(s=>s.includes(stem+'_'+action+'_click ='))
  assert(line.includes('set_variable = { TFRKPHN_jtv_screen = '+(race?1:end?2:0)+' }'))
 }
 assert.deepEqual(gates.map(g=>g(state)),[race,end])
}
const all=Object.values(tex).reduce((total,t)=>total+t.bytes,0)
console.log('Base textures MiB (all / visible race / summary)',...[all,peak,summary].map(x=>(x/1048576).toFixed(2)))
assert(all<100*1048576 && peak<32*1048576)
assert.equal(Object.keys(tex).length,fs.readdirSync(dir).filter(x=>/\.(png|dds)$/.test(x)).length)
assert.equal((sg.match(/_click = /g)||[]).length,4)
assert.equal((sg.match(/dirty = TFRKPHN_jtv_screen/g)||[]).length,2)
assert(file('common/scripted_effects/'+stem+'.txt').includes('set_variable = { TFRKPHN_jtv_screen = 1 }'))
assert(!/(?:add_|set_variable|country_event|_apply =|_tally =)/.test(sg.replace(/set_variable = \{ TFRKPHN_jtv_screen = [012] \}/g,'')))
console.log(tests+' result/withdrawal combinations, '+Object.keys(tex).length+' sprites, '+widgets.length+' controls checked')
async function preview(){
 fs.mkdirSync('work',{recursive:true})
 const values={TFRKPHN_jl_wo:6,TFRKPHN_jl_wg:8,TFRKPHN_jl_wt:2}
 const inputs=[[38.6,36.8,24.6],[34.1,28.5,37.4],[47.4,52.6,0]]
 inputs.forEach((row,i)=>row.forEach((v,k)=>{values['TFRKPHN_'+['jl_o','l6_v','jl_t'][k]+(i+1)]=v}))
 const flags=setup([['o'],['t'],['g','dun']])
 for(const j of [5,31,66,104,108]){
  const a=createCanvas(W,H),c=a.getContext('2d')
  c.drawImage(await loadImage(tex.GFX_TFRKPHN_jtv_desk.buf),0,0)
  for(const {x,y,w,sprite,value} of select(j===108?'result':'race',flags)){
   if(value){
    assert(Number.isFinite(values[value[1]]))
    c.font='bold 18px "Noto Sans CJK KR"';c.textAlign='right'
    c.fillStyle=value[3]==='곳'?'#ffdc62':'#fff'
    c.fillText(values[value[1]].toFixed(+value[2])+value[3],x+w,y+18)
   }else{
    const t=tex[sprite],f=Math.floor(j*t.count/108)%t.count
    if(!t.img)t.img=await loadImage(t.dds?execFileSync('magick',['dds:-','png:-'],{input:t.buf,maxBuffer:8*1024*1024}):t.buf)
    c.drawImage(t.img,w*f,0,w,t.h,x,y,w,t.h)
   }
  }
  fs.writeFileSync('work/test'+j+'.png',a.toBuffer('image/png'))
 }
}
if(process.argv.includes('--preview'))preview()
