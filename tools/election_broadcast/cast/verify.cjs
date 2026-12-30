// Rebuild the layers from the shipped .gui/.gfx, including their visibility rules.
// This is an offline consistency check, not a substitute for running HOI4.
const fs=require('fs'),assert=require('node:assert/strict'),{createCanvas,loadImage}=require('@napi-rs/canvas')
const file=p=>fs.readFileSync('../../../'+p,'utf8'),stem='TFRKPHN_jtv'
const gui=file('interface/'+stem+'.gui'),gfx=file('interface/'+stem+'.gfx')
const sg=file('common/scripted_guis/'+stem+'.txt')
const loc=file('localisation/korean/'+stem+'_l_korean.yml')
const tex={},rules={},widgets=[],W=942,H=518
for(const m of gfx.matchAll(/name = "(\w+)" texturefile = "(.*?)"([^}]*)/g)){
 const buf=fs.readFileSync('../../../'+m[2]),w=buf.readUInt32BE(16),h=buf.readUInt32BE(20)
 const count=Number(m[3].match(/noOfFrames = (\d+)/)?.[1]||1)
 assert(w<=8192 && w%count===0 && h<=8192)
 if(count>1)assert(m[3].includes('animation_rate_fps = '+count/9+' looping = yes play_on_show = yes'))
 tex[m[1]]={buf,w:w/count,h,count}
}
for(const m of sg.matchAll(/(\w+)_visible = \{ (.+) \}$/gm)){
 const clause=m[2].split(' OR = ')[0]
 const any=m[2].split(' OR = ')[1]?.match(/TFRKPHN_\w+/g)
 const parts=[...clause.matchAll(/(NOT = \{ )?has_country_flag = (\w+)(?: \})?/g)]
 assert.equal(parts.map(x=>x[0]).join(' '),clause)
 rules[m[1]]=flags=>(!any||any.some(f=>flags.has(f)))&&parts.every(x=>flags.has(x[2])!==!!x[1])
}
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
let tests=0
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
    if(mode==='race')assert.equal(has('duel'+(i+1)),!!drop)
    assert.equal(has('out'+n),drop==='dun')
    assert.equal(has('union'+n),drop==='uni_ok')
   }
   if(mode==='result')assert.equal(has('final'+n),won)
   else for(let z=0;z<2;z++)for(let w=0;w<2;w++)
    assert.equal(has('ride'+n+'_'+w+'_'+z),!(k===2&&drop)&&w===Number(won))
  }))
 }
 tests++
}
assert.equal((sg.match(/_click = /g)||[]).length,4)
assert(!/(?:add_|set_variable|country_event|_apply =|_tally =)/.test(sg))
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
    if(!t.img)t.img=await loadImage(t.buf)
    c.drawImage(t.img,w*f,0,w,t.h,x,y,w,t.h)
   }
  }
  fs.writeFileSync('work/test'+j+'.png',a.toBuffer('image/png'))
 }
}
if(process.argv.includes('--preview'))preview()
