// Hooked by the option of 7405, after tally. Never write campaign variables.
const fs=require('fs')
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
 '\n        }\n        set_country_flag = '+pre+'seen\n        clr_country_flag = '+pre+'final\n        set_country_flag = '+pre+'open\n    }\n}')
let gfx=['spriteTypes = {'],gui=['guiTypes = {'],sg=['scripted_gui = {'],loc=['\ufeffl_korean:']
const sprites=new Set()
function sprite(key){
 if(!sprites.has(key)){
  sprites.add(key)
  let n=key.startsWith('ride')?108:(key==='sky'||key.startsWith('duel'))?9:1
  let tail=n===1?'':' noOfFrames = '+n+' animation_rate_fps = '+(n/9)+' looping = yes play_on_show = yes pause_on_loop = 0.0'
  gfx.push('    '+(n>1?'frameAnimatedSpriteType':'spriteType')+' = { name = "GFX_'+pre+key+'" texturefile = "'+art+key+'.png"'+tail+' }')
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
  effects.push('            '+id+key+'_click = { '+action+' }')
 }
 function number(key,value,x,y,w,test){
  if(!end)loc.push(' '+pre+key+':0 "'+value+'"')
  element('instantTextBoxType',key,x,y,'text = "'+pre+key+'" font = "hoi_18mbs" format = right maxWidth = '+w+' maxHeight = 25 alwaystransparent = yes',test)
 }
 icon(end?'summary':'sky',0,58)
 cities.forEach((group,j)=>{
  let i=j+1
  if(!end)icon('duel'+i,228,394,not(win(i,'t'))+' OR = { '+out(i)+' '+joined(i)+' }')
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
   else{
    // The centre lane is left clear for a withdrawn independent.
    const lane=[0,2,1][k]
    for(let w=0;w<2;w++){
     let test=w?won:not(won)
     if(p==='t'&&!w)test+=' '+not(out(i))+' '+not(joined(i))
     for(let z=0;z<2;z++)icon('ride'+n+'_'+w+'_'+z,34+lane*194+72*z,106,test)
    }
   }
  })
 })
 parties.forEach((p,k)=>number('total'+p,'§Y[?TFRKPHN_jl_w'+p+'|0]곳§!',233+176*k,475,47))
 button(end?'replay':'skip',686,(end?'clr':'set')+'_country_flag = '+pre+'final')
 button('exit',836,'clr_country_flag = '+pre+'open clr_country_flag = '+pre+'final')
 gui.push('    }')
 sg.push('    '+id+'gui = {','        context_type = player_context','        parent_window_token = top_bar',
  '        window_name = "'+id+'window"','        visible = { original_tag = KOR '+open+' '+(end?final:not(final))+' }',
  '        ai_enabled = { always = no }','        triggers = {',...conditions,'        }','        effects = {',...effects,'        }','    }')
}
for(const [file,lines] of [['interface/TFRKPHN_jtv.gui',gui],['interface/TFRKPHN_jtv.gfx',gfx],
 ['common/scripted_guis/TFRKPHN_jtv.txt',sg]])write(file,lines.concat('}').join('\n'))
write('localisation/korean/TFRKPHN_jtv_l_korean.yml',loc.join('\n'))
