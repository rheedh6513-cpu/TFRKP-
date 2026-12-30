// Hooked by the option of 7405, after tally. Never write campaign variables.
const fs=require('fs'),{armCity,bit,split}=require('./lanes.cjs')
const pre='TFRKPHN_jtv_',art='gfx/interface/TFRKPHN_jtv/'
function write(path,data){
 fs.mkdirSync('../../../'+path.slice(0,path.lastIndexOf('/')),{recursive:true})
 fs.writeFileSync('../../../'+path,data+'\n')
}
const flag=x=>'has_country_flag = '+x
const not=x=>'NOT = { '+x+' }'
const open=flag(pre+'open'),final=flag(pre+'final'),seen=flag(pre+'seen')
const cities=[[0,1,6],[2,7,3],[5,4,8]],parties=['o','g','t']
const win=(i,p)=>flag('TFRKPHN_jl_w'+i+'_'+p)
const out=i=>flag('TFRKPHN_jl_dun'+i)
const joined=i=>flag('TFRKPHN_jl_uni_ok'+i)
const guards=cities.map((_,j)=>'OR = { '+parties.map(p=>win(j+1,p)).join(' ')+' }')
write('common/scripted_effects/TFRKPHN_jtv.txt',pre+'start = {\n    if = {\n        limit = {\n'+
 ['original_tag = KOR','is_ai = no',flag('TFRKPHN_l6_jo'),flag('TFRKPHN_jl_res_sent'),not(seen),...guards].map(x=>'            '+x).join('\n')+
 '\n        }\n        set_country_flag = '+pre+'seen\n        clr_country_flag = '+pre+'final\n        set_country_flag = '+pre+'open\n        set_variable = { '+pre+'screen = 1 }\n    }\n}')
let gfx=['spriteTypes = {'],gui=['guiTypes = {'],sg=['scripted_gui = {'],loc=['\ufeffl_korean:']
const sprites=new Set()
function sprite(key){
 if(!sprites.has(key)){
  sprites.add(key)
  const dds=/^(face|bike)/.test(key)
  const n=dds?108:key.startsWith('name')?18:(key==='sky'||key.startsWith('cover'))?9:1
  let tail=n===1?'':' noOfFrames = '+n+' animation_rate_fps = '+(n/9)+' looping = yes play_on_show = yes pause_on_loop = 0.0'
  gfx.push('    '+(n>1?'frameAnimatedSpriteType':'spriteType')+' = { name = "GFX_'+pre+key+'" texturefile = "'+art+key+(dds?'.dds':'.png')+'"'+tail+' }')
 }
 return 'GFX_'+pre+key
}
for(const end of [false,true]){
 const id=pre+(end?'result':'race')+'_'
 const effects=[],conditions=[]
 gui.push('    containerWindowType = {','        name = "'+id+'window"','        orientation = center_up',
  '        position = { x = -471 y = 88 }','        size = { width = 942 height = 518 }',
  '        moveable = yes','        background = { name = "background" spriteType = "'+sprite('desk')+'" }')
 function element(type,key,x,y,attrs,test){
  gui.push('        '+type+' = { name = "'+id+key+'" position = { x = '+x+' y = '+y+' } '+attrs+' }')
  if(test)conditions.push('            '+id+key+'_visible = { '+test+' }')
 }
 function icon(key,x,y,test,tag=key){
  element('iconType',tag,x,y,'spriteType = "'+sprite(key)+'" alwaystransparent = yes',test)
 }
 function button(key,x,action){
  element('buttonType',key,x,468,'spriteType = "'+sprite(key)+'" clicksound = click_default')
  const screen=key==='exit'?0:key==='skip'?2:1
  effects.push('            '+id+key+'_click = { '+action+' set_variable = { '+pre+'screen = '+screen+' } }')
 }
 function number(key,value,x,y,w,test){
  if(!end)loc.push(' '+pre+key+':0 "'+value+'"')
  element('instantTextBoxType',key,x,y,'text = "'+pre+key+'" font = "hoi_18mbs" format = right maxWidth = '+w+' maxHeight = 25 alwaystransparent = yes',test)
 }
 icon(end?'summary':'sky',0,58)
 if(!end){
  // The three bits refer to Seoul, Busan and Daegu in that order.
  function pattern(mask,condition){
   return cities.map((_,j)=>bit(mask,j)?condition(j+1):not(condition(j+1))).join(' ')
  }
  parties.forEach((p,lane)=>{
   const x=[34,422,228][lane]
   for(let m=0;m<8;m++){
    const match=pattern(m,i=>win(i,p))
    for(let h=0;h<2;h++)icon('face'+lane+'_'+m+'_'+h,x+72*h,106,match)
    icon('name'+lane+'_'+m,x,394,match)
   }
   const raised=win(1+armCity[lane],p)
   for(let pose=0;pose<2;pose++)for(let h=0;h<2;h++)
    icon('bike'+lane+'_'+pose+'_'+h,x+72*h,106+split,pose?raised:not(raised))
  })
  for(let mask=1;mask<8;mask++)
   icon('cover'+mask,228,98,pattern(mask,i=>'AND = { '+not(win(i,'t'))+' OR = { '+out(i)+' '+joined(i)+' } }'))
 }
 cities.forEach((group,j)=>{
  let i=j+1
  group.forEach((n,k)=>{
   const p=parties[k],won=win(i,p),y=91+132*j+33*k
   const share=['jl_o','l6_v','jl_t'][k]+i
   icon('win',792,y+4,won,'win'+n)
   if(p==='t'){
    icon('out',861,y+4,out(i),'out'+n)
    icon('union',792,y+4,joined(i)+' '+not(won)+' '+not(out(i)),'union'+n)
   }
   number('share'+n,'§W[?TFRKPHN_'+share+'|1]%§!',845,y+6,75,p==='t'?not(out(i)):null)
   if(end)icon('final'+n,12+j*194,135,won)
  })
 })
 parties.forEach((p,k)=>number('total'+p,'§Y[?TFRKPHN_jl_w'+p+'|0]곳§!',233+176*k,475,47))
 button(end?'replay':'skip',686,(end?'clr':'set')+'_country_flag = '+pre+'final')
 button('exit',836,'clr_country_flag = '+pre+'open clr_country_flag = '+pre+'final')
 gui.push('    }')
 sg.push('    '+id+'gui = {','        context_type = player_context','        parent_window_token = top_bar',
  '        window_name = "'+id+'window"','        visible = { original_tag = KOR '+open+' '+(end?final:not(final))+' }',
  '        ai_enabled = { always = no }','        dirty = '+pre+'screen','        triggers = {',...conditions,'        }','        effects = {',...effects,'        }','    }')
}
for(const [file,lines] of [['interface/TFRKPHN_jtv.gui',gui],['interface/TFRKPHN_jtv.gfx',gfx],
 ['common/scripted_guis/TFRKPHN_jtv.txt',sg]])write(file,lines.concat('}').join('\n'))
write('localisation/korean/TFRKPHN_jtv_l_korean.yml',loc.join('\n'))
