// UVs in the two camera plates and the six 512 px cells of the expression sheet.
// Registration anchors are the centres of the lenses (or pupils) and the mouth.
struct Face {
 float lx,ly,rx,ry,mx,my, Lx,Ly,Rx,Ry,Mx,My;
 float cue,duration;
 bool won;
};
const Face faces[]={
 {408,242,489,225,462,316, 211,238,320,232,268,339, 2.59,.62,true},
 {1293,264,1378,266,1333,341, 217,265,322,265,270,361, 2.72,.64,false},
 {511,293,580,266,554,351, 296,267,380,237,339,342, 2.76,.63,false},
 {1340,263,1421,265,1384,356, 213,215,321,215,267,320, 2.62,.54,true},
 {436,262,511,269,473,351, 225,225,322,232,269,346, 2.66,.65,true},
 {1271,299,1362,294,1323,365, 205,275,317,273,264,360, 2.73,.7,false}
};
P atlas[1536][1024],base[2][U][T];
float reaction(int id,float t){return sm((t-faces[id].cue)/faces[id].duration);}
V lookup(P* q,int w,float u,float v){
 int i=int(u),j=int(v);q+=i+j*w;
 return mix(mix(q[0].val(),q[1].val(),u-i),mix(q[w].val(),q[w+1].val(),u-i),v-j);
}
void emote(int id,float t){
 const Face& f=faces[id];int k=id%2;
 float t0=reaction(id,t),a=sm((t-f.cue+.03f)/(f.duration*.75f));
 float b=sm((t-f.cue-.016f)/f.duration);
 float X=.5f*(f.lx+f.rx),Y=.5f*(f.ly+f.ry),U0=.5f*(f.Lx+f.Rx),V0=.5f*(f.Ly+f.Ry);
 float vx=f.rx-f.lx,vy=f.ry-f.ly,ux=f.Rx-f.Lx,uy=f.Ry-f.Ly;
 float scale=(vx*ux+vy*uy)/(vx*vx+vy*vy),skew=(vx*uy-vy*ux)/(vx*vx+vy*vy);
 float shiftX=f.Mx-(U0+scale*(f.mx-X)-skew*(f.my-Y));
 float shiftY=f.My-(V0+skew*(f.mx-X)+scale*(f.my-Y));
 for(int y=Y-92;y<Y+163;y++)for(int x=X-156;x<X+156;x++){
  float dx=x-X,dy=y-Y,w=sm((dy-19)/(f.my-Y-24));
  float u=U0+scale*dx-skew*dy+w*shiftX;
  float v=V0+skew*dx+scale*dy+w*shiftY;
  if(u<1||v<1||u>=510||v>=510)continue;
  float ex=(u-U0)/130,ey=(v-V0+6)/82,rx=(u-f.Mx)/105,ry=(v-f.My)/72;
  float eyes=sm((1-ex*ex-ey*ey)*2.3f),lips=sm((1-rx*rx-ry*ry)*1.9f);
  float outer=sm((1-(dx*.0086f)*(dx*.0086f)-((dy-22)*.007f)*((dy-22)*.007f))*3);
  float weight=0;
  if(f.won){
   weight=max(eyes*(1-a)*.84f,lips*(1-sm((b-.14f)/.71f)));
   // Closed lips spread at the corners first, before the jaw opens.
   u-=rx*12*b*lips;v+=b*lips*(16*rx*rx-2);
  }else{
   float wait=id==1?0.f:1.f;
   weight=max(eyes*sm((a-.1f)/.72f),lips*(wait+(1-wait)*b));
   v+=lips*(1-b)*31*rx*rx;
  }
  if(u<1||v<1||u>510||v>510)continue;
  V sample=lookup(&atlas[512*(id/2)][512*k],1024,u,v);
  P src=base[k][y][x];if(!src.a)continue;
  V old=src.val();
  if(f.won&&lips>.02f&&b<1){
   float jaw=sm((b-.3f)/.7f);
   float opening=1.f+.49f*(1-jaw)*lips;
   old=lookup(&base[k][0][0],T,f.mx+(x-f.mx)*(1+.14f*(1-b)*lips),f.my+(y-f.my)*opening);
  }
  actor[k][y][x]=px(mix(old,sample,weight*outer));actor[k][y][x].a=src.a;
 }
}
