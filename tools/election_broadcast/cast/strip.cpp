// Reuse the MP4 rig and render transparent riders separately for scripted GUI.
#define GAME_STRIP
#include "cycle.cpp"
#include <cstring>

P copyHead[U][T];
void pose(int n,int id,float amount,bool win){
 int k=id%2;
 // The original close-up plates have complementary neutral and expressive faces.
 if(n<6) emote(id,faces[id].cue+faces[id].duration*(win==faces[id].won?amount:0));
 else memcpy(actor[k],base[k],sizeof(base[k]));
 if(n<6&&win==faces[id].won)return;
 // Invert the expression without reusing another candidate's features.
 memcpy(copyHead,actor[k],sizeof(copyHead));
 float x0=n>=6?(n==7?1318:1334):faces[id].mx;
 float y0=n>=6?(n==8?340:337):faces[id].my;
 for(int y=y0-132;y<y0+51;y++)for(int x=x0-98;x<x0+98;x++){
  float dx=(x-x0)/69.f,dy=(y-y0)/42.f;
  float corners=expf(-powf((abs(dx)-.65f)/.38f,2)-dy*dy);
  float eyes=expf(-powf((dy+2.1f)*2.4f,2)-dx*dx);
  float v=y+amount*(win?1.f:-1.f)*(corners*(n==6&&!win?24:win?18:13)-3*eyes);
  P q=px(lookup(&copyHead[0][0],T,x,v));q.a=copyHead[y][x].a;
  actor[k][y][x]=q;
 }
}
int main(){
 readfile("faces",atlas,sizeof(atlas));
 for(int n=0;n<9;n++)for(int win=0;win<=1;win++){
  int id=n<6?n:1,k=id%2;
  readfile(to_string(n),base[k],sizeof(base[k]));
  Rig saved=rig[id];
  // Mirror the resting sleeve and handle across the stem on a loss.
  if(!win&&saved.leftR){
   int m=saved.pole;
   for(int y=0;y<U;y++)for(int dx=(id==0&&y<316?93:135);dx<446;dx++){
    int a=m+dx*saved.leftR,b=m-dx*saved.leftR;
    if(a>=0&&a<T&&y>175)base[k][y][a]=(b>=0&&b<T&&y>=315)?base[k][y][b]:P{};
   }
   rig[id].leftR=0;
  }
  memcpy(actor[k],base[k],sizeof(base[k]));
  for(int j=0;j<36;j++){
   float t=j/12.f,zoom=sm((t-.78f)/.59f),response=sm((t-1.28f-(win?0:.16f))/.58f);
   float phase=pi*2*(t*(1.19f+.045f*(n%5))+.13f*n+.025f*sinf(t*5+n));
   scaleF=mix(.317f,.70f,zoom);cx=zoom*(saved.pole-saved.headX);top=mix(-58.f,-24.f,zoom);
   for(int r=0;r<H;r++){
    fill(frame[r],frame[r]+W,P{});fill(depth[r],depth[r]+W,-5000.f);
   }
   pose(n,id,response,win);
   bike(n==7?1:n>=6?3:id,phase);
   ride(id,phase,t+faces[id].cue-1.28f,response,win);
   // 2x antialiasing. Keep alpha at the outer edge of each cutout.
   P out[288][144];
   for(int y=0;y<288;y++)for(int x=0;x<144;x++){
    V col{};int count=0;
    for(int u=0;u<2;u++)for(int v=0;v<2;v++){
     P q=frame[y*2+u][656+2*x+v];if(q.a){col=col+q.val();count++;}
    }
    P q=px(col*(1.f/max(count,1)));q.a=(255*count+2)/4;out[y][x]=q;
   }
   fwrite(out,1,sizeof(out),stdout);
  }
  rig[id]=saved;
 }
}
