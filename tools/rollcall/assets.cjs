// npm install sharp; Noto Sans CJK KR. Each strip contains five slots x five
// rosters x four states, with 1-based frames for the scripted GUI.
const fs = require('node:fs'), path = require('node:path'), sharp = require('sharp')
const dest = path.resolve(__dirname, '../../gfx/interface/TFRKPHN_rollcall')
fs.mkdirSync(dest,{ recursive:true })
const names = fs.readFileSync(path.join(__dirname,'rosters.tsv'),'utf8').trim().split(/\r?\n/).slice(1).map(r => r.split('\t')[2])
const palette = ['#58ef89','#ff5d65','#ffdd61','#a4afc1']
function png(file,w,h,body){
  const src = '<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+body+'</svg>'
  return sharp(Buffer.from(src)).png().toFile(path.join(dest,file+'.png'))
}
const rect=(x,y,w,h,c,s='none')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" stroke="${s}"/>`
const text=(x,y,size,c,msg,anchor='middle')=>`<text x="${x}" y="${y}" font-size="${size}" font-weight="700" font-family="Noto Sans CJK KR" text-anchor="${anchor}" fill="${c}">${msg}</text>`
const gold='#dbbd7e'
const steel='<defs><linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#343d4a"/><stop offset="1" stop-color="#171c24"/></linearGradient></defs>'
async function generate(){
  let b=steel+rect(.5,.5,1159,585,'#171b21','#948362')+rect(4,4,1152,578,'#080c11','#080b0e')
  b+=rect(6,6,1148,39,'url(#steel)','#716344')+rect(6,531,1148,49,'url(#steel)','#716344')
  b+='<g transform="translate(26 13)" fill="'+gold+'"><path d="M0 9H34V11H0ZM0 24H34V26H0ZM4 7Q7 0 17 0Q27 0 30 7Z"/>'
  for(let x=2;x<34;x+=4)b+=rect(x,12,2,11,gold)
  b+='</g>'+text(76,33,20,gold,'국회 본회의','start')+rect(197,14,1,23,'#5f646b')+text(1131,31,14,'#b7becb','홍낙모드','end')
  for(let i=0;i<5;i++)b+=rect(15+226*i,94,226,40,'#131d2a','#726448')
  b+=rect(579,135,1,395,'#66593e')+rect(173,543,1,25,'#56606c')+rect(553,543,1,25,'#56606c')
  for(let i=1;i<15;i+=2)b+=rect(12,144+25*i,1136,25,'#ffffff06')
  await png('board',1160,586,b)
  await png('close',96,32,steel+rect(.5,.5,95,31,'url(#steel)','#aa955f')+text(48,22,16,gold,'닫기'))
  let btn=steel+rect(.5,.5,489,39,'url(#steel)','#a38a56')+rect(4,4,482,32,'none','#51575d')
  for(const [i,c] of palette.slice(0,3).entries())btn+=`<circle cx="${27+i*14}" cy="20" r="4" fill="${c}"/>`
  await png('switch',490,40,btn+text(245,26,17,gold,'본회의 표결 전광판')+text(459,26,20,gold,'›'))
  for(let strip=0;strip<60;strip++){
    let row=''
    for(let n=0;n<5;n++)for(let j=0;j<5;j++)for(let v=0;v<4;v++){
      const name=names[300*n+strip*5+j], x=(20*n+j*4+v)*56
      const size=name.length<4?15:/[¹²³]$/.test(name)?13.5:12
      if(v!==3)row+=`<circle cx="${x+4}" cy="11.7" r="3.35" fill="${palette[v]}"/>`
      row+=text(x+9,17,size,palette[v],name,'start')
    }
    await png('strip'+strip,5600,24,row)
  }
}
generate().catch(e=>{console.error(e);process.exitCode=1})
