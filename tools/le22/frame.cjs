// node tools/le22/frame.cjs <김용판 사진>  (출처는 PHOTO_SOURCES_HN.md)
// 기존 시도지사 액자의 사진 칸과 명패를 맞춘다. npm install sharp, Noto Sans CJK KR.
const path = require('node:path')
const sharp = require('sharp')
const prefix = path.resolve(__dirname,'../../gfx/interface/TFRKPHN_gov_frames/TFRKPHN_gvf_')
async function frame(photo) {
  const template = prefix+'choo_kyung_ho.png'
  const portrait = await sharp(photo).resize(114,155,{fit:'cover',position:'centre'}).png().toBuffer()
  const plate = await sharp(template).extract({left:20,top:180,width:1,height:21})
    .resize(92,21,{fit:'fill'}).png().toBuffer()
  const title = Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="92" height="21">'+
    '<text y="14" x="46" text-anchor="middle" font-family="Noto Sans CJK KR" '+
    'font-weight="700" font-size="11" fill="#d2c2b9">김용판</text></svg>')
  await sharp(template).composite([
    {input:portrait,left:5,top:21},
    {input:plate,left:16,top:180},
    {input:title,left:16,top:180}
  ]).png().toFile(prefix+'kim_yong_pan.png')
}
frame(process.argv[2]).catch(e=>{console.error(e);process.exitCode=1})
