// One simulated second per update. Actual winners and aggregate seats come from the roll call.
const fs=require('fs'),assert=require('node:assert/strict')
const roster=fs.readFileSync(__dirname+'/../rollcall/rosters.tsv','utf8').trim().split(/\r?\n/).slice(1).map(row=>row.split('\t'))
const districts=[
 ['서울 광진을','서울특별시 광진구 을','오신환','고민정',127.08,37.54,102500,1.2,[14,8,3,-4,6,14],[3,5,8,11,14,18]],
 ['부산 북갑','부산광역시 북구 갑','서병수','전재수',129.01,35.21,79120,1.4,[-32,-20,-11,-5,2,9],[18,23,28,32,35,39]],
 ['충남 공주·부여·청양','충청남도 공주시·부여군·청양군','정진석','박수현',127.04,36.42,112500,1.1,[29,24,14,7,4,19],[42,47,53,58,61,65]],
 ['경기 성남 분당갑','경기도 성남시 분당구 갑','안철수','이광재',127.13,37.39,149200,0,[20,12,6,12,18,26],[55,60,66,72,74,80]],
 ['서울 마포을','서울특별시 마포구 을','함운경','정청래',126.91,37.56,117260,4.4,[-14,-6,2,6,12,16],[74,78,82,87,91,96]],
 ['인천 계양을','인천광역시 계양구 을','원희룡','이재명',126.73,37.55,89354,.7,[-5,3,9,17,23,25],[87.2,91.4,94,96,97.4,100]]
]
const percentage=[0,1.1,2.8,4.7,7.2,10.2,13.4,16.8,20.1,23.7,27.1,30.6,34.7,38.2,42.4,46.1,49.7,52.9,56.8,60.3,63.9,67.1,70.5,73.8,76.9,79.4,82.2,84.3,86.5,88.4,90.1,91.3,92.2,92.9,93.7,96.8,98.4,99.3,99.9,100]
const parties=['PPP','DP','PP','JP','Ind'],labels=['국민의힘','더불어민주당','국민의당','정의당','무소속']
const names={11:'서울',21:'부산',22:'대구',23:'인천',24:'광주',25:'대전',26:'울산',29:'세종',31:'경기',32:'강원',33:'충청북',34:'충청남',35:'전북',36:'전라남',37:'경상북',38:'경상남',39:'제주'}
const order=[22,24,11,37,35,21,32,36,33,26,34,25,38,39,29,31,23]
const announced=[0,0,0,0,1,2,4,6,9,13,17,22,27,33,40,48,55,62,69,73,77,80,83,86,88,90,91,92,93,94,95,96,97,97.5,98,98.5,99,99.4,99.8,100]
function scenario(id){
 const rows=roster.filter(x=>x[0]==id),seats=parties.map(p=>rows.filter(r=>r[1]===p))
 const total=seats.map(x=>x.length),prop=seats.map(x=>x.filter(r=>r[3].includes('비례')).length)
 assert.deepEqual(total,[[199,94,4,3,0],[164,122,8,4,2],[138,146,8,6,2]][id-2])
 assert.equal(prop.reduce((a,b)=>a+b),46)
 const regions={}
 for(let [k,prefix] of Object.entries(names)){
   const counts=seats.map(g=>g.filter(x=>x[3].startsWith(prefix)).length)
   const best=Math.max(...counts); assert(best>0)
   regions[k]=counts.filter(n=>n==best).length>1?'tie':['R','B'][counts.indexOf(best)]
   assert(regions[k])
 }
 const races=districts.map(([label,seat,left,right,lon,lat,size,rest,gaps,pc],i)=>{
   const row=rows.find(x=>x[3]===seat),who=[left,right].indexOf(row[2])
   assert(who>=0);assert.equal(row[1],who?'DP':i===3?'PP':'PPP')
   let last=[0,0]
   const history=gaps.map((gap,j)=>{
     let counted=Math.round(size*pc[j]/100), others=Math.round(counted*rest/100)
     let a=Math.round((counted-others+counted*gap*(who?-1:1)/1000)/2),b=counted-others-a
     assert(a>=last[0]&&b>=last[1])
     let first=a>b?0:1,prev=last[0]-last[1],diff=Math.abs(a-b)
     const flip=prev*(a-b)<0
     const status=pc[j]===100?'당선':pc[j]>=96&&Math.abs(gap)>=15?'확실':pc[j]>=78&&Math.abs(gap)>=10?'유력':Math.abs(gap)<10?'초접전':'접전'
     let item={votes:[a,b],rates:[a,b].map(v=>(v*100/counted).toFixed(1)),first,diff,flip,pc:pc[j].toFixed(1),status,change:diff-Math.abs(prev),added:counted-Math.round(size*(pc[j-1]||0)/100)}
     last=[a,b];return item
   })
   assert.equal(history.at(-1).first,who)
   return {label,seat,cand:[left,right],lon,lat,who,history,leftParty:i===3?2:0}
 })
 const states=percentage.map((pct,sec)=>{
   const live=races[Math.floor(sec/6)], data=live?.history[sec%6]
   const map=Object.fromEntries(order.map((k,i)=>[k,sec>=i*1.5+1?regions[k]:'off']))
   const shares=total.map((n,k)=>[n-prop[k],prop[k]].map(m=>Math.floor(m*announced[sec]/100)))
   const time=(18*60+Math.round(sec*10.25))%1440
   return {sec,pct,live,data,map,shares,clock:[Math.floor(time/60),time%60].map(n=>String(n).padStart(2,'0')).join(':')}
 })
 assert.deepEqual(states.at(-1).shares.map(([a,b])=>a+b),total)
 return {id,rows,total,races,states}
}
module.exports={scenario,labels,parties}
