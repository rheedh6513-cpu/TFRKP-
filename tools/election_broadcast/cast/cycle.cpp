#include <cstdio>
#include <cmath>
#include <string>
#include <algorithm>
#include <vector>
#include <cstdlib>
using namespace std;
constexpr int W=1600,H=800,T=1774,U=887;
constexpr float pi=M_PI;
struct V{
 float x=0,y=0,z=0;
 V operator+(V a)const{return{x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return{x-a.x,y-a.y,z-a.z};}
 V operator*(float a)const{return{x*a,y*a,z*a};}
 float len()const{return sqrtf(x*x+y*y+z*z);}
 V unit()const{return *this*(1/max(.00001f,len()));}
 V cross(V a)const{return{y*a.z-z*a.y,z*a.x-x*a.z,x*a.y-y*a.x};}
};
struct P{unsigned char r,g,b,a;V val()const{return{float(r),float(g),float(b)};}};
P frame[H][W],sky[1536][1024],actor[2][U][T];float depth[H][W],scaleF,cx,top,focus;
float sat(float a){return clamp(a,0.f,1.f);}
float sm(float a){a=sat(a);return a*a*(3-2*a);}
float mix(float a,float b,float f){return a+(b-a)*f;}
V mix(V a,V b,float f){return a+(b-a)*f;}
unsigned char bval(float a){return clamp(a+.5f,0.f,255.f);}
P px(V c){return {bval(c.x),bval(c.y),bval(c.z),255};}
void readfile(string p,void *a,size_t n){auto f=fopen(("work/"+p+".rgba").c_str(),"rb");if(!f||fread(a,1,n,f)!=n)exit(2);fclose(f);}
V project(V p){
 float d=3650/(3650-p.z);return{800+scaleF*(cx+p.x*d),scaleF*((p.y-640)*d+640-top),p.z};
}
void background(int city,float z){
 #pragma omp parallel for
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
 float u=512+(i-800)*.634f/(1+.56f*z),v=5+j*.622f/(1+.63f*z)+20*z;
 int x=u,y=v;int k=y+512*city;
 V s=mix(mix(sky[k][x].val(),sky[k][x+1].val(),u-x),mix(sky[k+1][x].val(),sky[k+1][x+1].val(),u-x),v-y);
 float sh=0;
 if(!z||z<.6f)for(int h:{-1,1}){
 float dx=(i-800)/scaleF-h*831,dy=j/scaleF+top-1590;
 sh+=.44f*expf(-dx*dx/220000-dy*dy/11000)+.36f*expf(-dx*dx/68000-dy*dy/1700);
 }
 frame[j][i]=px(s*(1-sh));depth[j][i]=-5000;
 }
}
struct Point{V p,c;};
void tri(Point A,Point B,Point C){
 V a=A.p,b=B.p,c=C.p,u=b-a,v=c-a;
 float det=u.x*v.y-u.y*v.x;if(fabs(det)<.0001f)return;
 int x0=max(0,int(min({a.x,b.x,c.x}))),x1=min(W-1,int(max({a.x,b.x,c.x}))),y0=max(0,int(min({a.y,b.y,c.y}))),y1=min(H-1,int(max({a.y,b.y,c.y})));
 float ia=1/det;
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
 float X=x+.5-a.x,Y=y+.5-a.y;
 float r=(v.y*X-v.x*Y)*ia,t=(u.x*Y-u.y*X)*ia;
 if(r<0||t<0||r+t>1)continue;
 float z=a.z+u.z*r+v.z*t;
 if(z>depth[y][x]){
 depth[y][x]=z;frame[y][x]=px(A.c*(1-r-t)+B.c*r+C.c*t);}
 }
}
V steel{58,65,78},black{23,26,32},dark{14,17,23},white{215,218,220},silver{145,155,164},cloth{32,34,43};
void tube(V a,V b,float ra,float rb,V col,float shine=.12,float thin=1){
 V ax=(b-a).unit(),x=ax.cross(fabs(ax.x)>.9f?V{0,1,0}:V{1,0,0}).unit(),y=ax.cross(x);
 const int N=32;Point f[N+1],g[N+1];
 for(int i=0;i<=N;i++){
 float ang=i*2*pi/N;V n=x*cosf(ang)+y*sinf(ang);V nr=x*(cosf(ang)*thin)+y*sinf(ang);
 float li=max(0.f,-.52f*n.x-.68f*n.y+.51f*n.z);
 float h=powf(max(0.f,-.52f*n.x-.25f*n.y+.82f*n.z),15)*shine;
 V c=col*(.52f+.66f*li)+V{252,240,225}*h+V{99,120,143}*(.07f*powf(1-fabs(n.z),4.f));
 f[i]={project(a+nr*ra),c};g[i]={project(b+nr*rb),c*.88f};
 if(i){tri(f[i-1],g[i-1],f[i]);tri(f[i],g[i-1],g[i]);tri(f[i],f[i-1],{project(a),col});tri(g[i-1],g[i],{project(b),col*.56});}
 }
}
void ball(V p,float w,float h,float d,V col,float shine=.055){
 for(int i=0;i<14;i++){
 float a=(i/14.f-.5f)*pi,b=((i+1)/14.f-.5f)*pi;
 tube(p+V{0,sinf(a)*h,0},p+V{0,sinf(b)*h,0},w*cosf(a),w*cosf(b),col,shine,d/w);
 }
}
void rod(V a,V b,float r,V col,float sh=.14){tube(a,b,r,r,col,sh);}
void bike(int i,float phase){
 V accent=i==3?white:(i==1||i==4)?V{5,160,115}:V{17,103,227};
 V hb{0,697,210},hub{0,1285,304},br{0,1370,-145};
 rod({-283,1584,360},{283,1584,360},32,black);
 for(float side:{-1,1}){
 rod({side*242,1584,360},{side*289,1584,360},41,dark);
 rod({side*227,1584,360},{side*238,1584,360},33,silver);
 rod({side*51,1110,190},{side*51,1570,352},23,black);
 rod(br,{side*45,1558,342},26,steel);
 }
 rod({0,751,-319},br,46,dark);
 rod({0,780,-299},{0,1120,186},42,steel);
 rod(br,{0,996,142},42,black);
 rod({0,1096,197},{0,755,211},34,silver,.61);
 rod({0,1096,197},{0,905,207},48,dark);
 rod({0,916,206},{0,929,205},48,accent);
 rod({0,829,205},{0,753,212},42,black);
 rod(hb,{0,790,211},32,dark);
 for(auto z:{0,1,2,3}){
 float r=259-z*8;float w=35+z*2;
 rod(hub-V{w,0,0},hub+V{w,0,0},r,z==0?dark:z==1?silver:z==2?black:steel,.4);
 }
 for(float side:{-1,1}){
 rod(hub,hub+V{side*81,0,0},26,silver);
 rod(hub+V{side*81,0,0},hub+V{side*92,0,0},13,black);
 float p=phase+(side>0?pi:0);
 V pedal=br+V{152*side,-173*cosf(p),173*sinf(p)};
 V hip={side*94,756,-332},ankle=pedal+V{side*5,-86+14*sinf(p-.3f),-115};
 V vec=ankle-hip;float dist=vec.len(),f=(dist*dist+411*411-401*401)/(2*dist);
 V dir=vec.unit(),normal=V{0,-dir.z,dir.y}.unit();
 V knee=hip+dir*f+normal*sqrtf(max(0.f,411*411-f*f))+V{side*(16+6*cosf(p)),0,0};
 rod(br+V{side*69,0,0},pedal-V{side*73,0,0},19,steel,.35);
 rod(pedal-V{side*82,0,0},pedal+V{side*70,0,0},20,dark);
 ball(hip,112,102,114,cloth);
 tube(hip,knee,114,75,cloth,.028);
 tube(mix(hip,knee,.65),mix(hip,knee,.73),94,92,black,.02);
 tube(mix(hip,knee,.70),mix(hip,knee,.72),94,93,steel,.04);
 ball(knee,80,83,82,cloth);
 tube(knee,mix(knee,ankle,.37),78,70,cloth,.022);
 tube(mix(knee,ankle,.37),ankle,70,43,cloth,.025);
 tube(mix(knee,ankle,.65),ankle,60,46,black,.03);
 tube(mix(knee,ankle,.69),mix(knee,ankle,.73),61,60,white,.05);
 tube(mix(knee,ankle,.75),mix(knee,ankle,.78),58,57,accent,.05);
 V toe=pedal+V{side*6,-42,44},heel=ankle+V{0,38,-8};
 tube(heel+V{0,20,0},toe+V{0,20,34},57,62,black);
 ball(toe+V{0,19,27},64,23,74,black);
 tube(heel+V{0,12,0},toe+V{0,13,34},58,63,white);
 ball(toe+V{0,12,32},64,20,77,white);
 tube(heel+V{0,-22,0},toe,62,61,white);
 ball(toe,62,37,87,white);
 for(int l=0;l<3;l++){
 V q=mix(heel,toe,.34+.19*l)+V{0,-46+4.f*l,10};
 rod(q-V{46,0,0},q+V{46,0,0},7,black);rod(q-V{37,3,0},q+V{37,-3,0},4,silver);
 }
 ball(toe+V{0,-7,84},27,5,5,black);
 }
}
#include "reaction.h"
struct Rig{float pole,headX,headY,grip,leftR,elbowX,elbowY;};
Rig rig[]={{497,451,241,703,1,780,516},{1345,1334,253,702,0,0,0},{454,484,266,695,0,0,0},{1410,1388,272,701,-1,1042,480},{460,475,252,737,1,741,646},{1361,1325,257,741,0,0,0}};
void skin(Point A,Point B,Point C,int id){
 V a=A.p,b=B.p,c=C.p,u=b-a,v=c-a;
 float det=u.x*v.y-u.y*v.x;if(fabs(det)<.0001f)return;
 int x0=max(0,int(min({a.x,b.x,c.x}))),x1=min(W-1,int(max({a.x,b.x,c.x}))),y0=max(0,int(min({a.y,b.y,c.y}))),y1=min(H-1,int(max({a.y,b.y,c.y})));
 float ia=1/det;
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
 float X=x+.5-a.x,Y=y+.5-a.y;
 float r=(v.y*X-v.x*Y)*ia,t=(u.x*Y-u.y*X)*ia;
 if(r<0||t<0||r+t>1)continue;
 V uv=A.c+(B.c-A.c)*r+(C.c-A.c)*t;
 int i=uv.x,j=uv.y;if(i<0||j<0||i>T-2||j>U-2)continue;
 float du=uv.x-i,dv=uv.y-j;
 P* q=&actor[id][j][i];if(!(q->a|q[1].a|q[T].a|q[T+1].a))continue;
 float d0=(1-du)*(1-dv)*q->a,d1=du*(1-dv)*q[1].a,d2=(1-du)*dv*q[T].a,d3=du*dv*q[T+1].a;
 V rgb=q[0].val()*d0+q[1].val()*d1+q[T].val()*d2+q[T+1].val()*d3;
 frame[y][x]=px((rgb*uv.z+frame[y][x].val()*(255-d0-d1-d2-d3))*(1/255.f));
 }
}
void ride(int id,float p,float time,float answer,bool winner){
 float tilt=winner? -answer*8+9*sinf((time-faces[id].cue)*10)*answer : answer*(22+4*sinf(time*6+id));
 Rig f=rig[id];int s=id%2;
 float beat=sinf(p-.42f),lift=-cosf(2*p-.85),sway=19*beat+6*sinf(3.5*time+id);
 float arm=f.leftR,punch=arm?(.5f+.5f*cosf(2*pi*(time*.81f+id*.14f))):0;
 float breath=5.f*sinf(time*4.4f+id),bodyY=7.4f*lift+breath,roll=.041f*sinf(p-.3f);
 auto pt=[&](float x,float y){
 float a=x-f.pole,b=y-412,head=sm((422-y)/116)*sm((181-abs(x-f.headX))/41);
 float outside=sm((abs(a)-144)/95),waist=sm((713-y)/292);
 float root=sm((f.grip-14-y)/191);
 float swing=arm?sm((arm*(x-f.headX)-139)/55)*sm((f.elbowY+72-y)/94):0;
 float shoulders=mix(waist,root,outside);
 float depth=sm((y-399)/227)*outside*190-170*sm((y-526)/125)*(1-outside);
 float h=1+depth/3650;
 float twist=sin(p+.14f)*.123f;
 float dx=(sway-roll*b-(a*.5f*twist*twist))*shoulders/h;
 float dy=(bodyY+roll*a+11*twist)*shoulders;
 float dz=shoulders*(12*lift-17*beat-a*twist);
 if(head>0){
 float th=.027f*sinf(p-.8f)+.022f*cosf(time*3.65+id);
 th+=answer*(winner?.021f:((id==2)?.115f:-.063f));
 float ax=x-f.headX,ay=y-f.headY;
 dx=mix(dx,19*beat+7*sinf(3.5*time+id)-th*ay+5*cosf(p-.55f),head);
 dy=mix(dy,tilt+bodyY*.76f+4*sinf(2*p-1.3f)+th*ax+4*sinf(3.3f*time+id),head);
 dz=mix(dz,16*lift-18*beat+17*sinf(time*3.7f+id)-ax*.064f*cosf(p),head);
 }
 if(swing>0){
 float ang=arm*(.075f*(punch-.53f)+.02f*sinf(p+.2f));
 float u=x-f.elbowX,v=y-f.elbowY;
 dx=mix(dx,sway*.71f+(cosf(ang)-1)*u-sinf(ang)*v,swing);
 dy=mix(dy,bodyY*.76f+roll*arm*158+23*(1-punch)+sinf(ang)*u+(cosf(ang)-1)*v,swing);
 dz=mix(dz,15*beat+28*punch,swing);
 }
 if(!winner)dy+=answer*shoulders*8;
 if(arm)dy+=swing*(1-answer)*36;
 float sc=(3650-depth)/(3650-depth-dz);
 float lum=1-.031f*twist*4+.015f*lift;
 float X=800+scaleF*(cx+(a+dx)*sc),Y=scaleF*(640+(y-640+dy)*sc-top);
 return Point{{X,Y,0},{x,y,mix(1.f,lum,max(shoulders,swing))}};
 };
 const int step=8;Point prev[232],row[232];
 int from=max(0,int(f.pole)-444),to=min(T,int(f.pole)+436);
 for(int y=0;y<U;y+=step){
 for(int x=from,k=0;x<to;x+=step,k++)row[k]=pt(x,y);
 if(y)for(int x=from+step,k=1;x<to;x+=step,k++){
 skin(prev[k-1],prev[k],row[k],s);skin(prev[k-1],row[k],row[k-1],s);}
 copy(row,row+120,prev);
 }
}
void run(int v,float j){
 float t=j/30.f;
 float start=1.68f+v*.055f,z=sm((t-start)/.98f);
 scaleF=mix(.404f,.891f,z);top=mix(-52.f,0.f,z);background(v,z);
 float rate[]={1.35,1.21,1.235,1.38,1.42,1.28},ph[]={.27f,3.6f,1.7f,4.4f,2.35f,.95f};
 for(int k=0;k<2;k++){
 int id=v*2+k;cx=(k?1:-1)*mix(336.f,391.f,z)/scaleF;
 float p=ph[id]+pi*2*(rate[id]*t+.032f*sinf(4*t+id)+.012f*sinf(8*t));
 bike(id,p);emote(id,t);ride(id,p,t,reaction(id,t),faces[id].won);
 }

}
#ifndef GAME_STRIP
int main(int argc,char**argv){
 readfile("bg",sky,sizeof(sky));
 readfile("faces",atlas,sizeof(atlas));
 for(int v=0;v<3;v++){
 for(int k=0;k<2;k++)readfile(to_string(2*v+k),actor[k],sizeof(actor[k]));
 for(int k=0;k<2;k++)for(int row=0;row<U;row++)copy(actor[k][row],actor[k][row]+T,base[k][row]);
 if(argc>1){for(int j=1;j<argc;j++){run(v,atoi(argv[j]));fwrite(frame,1,sizeof(frame),stdout);}}
 else for(int j=-6;j<145;j++){run(v,j-.123f);static P first[H][W];copy(&frame[0][0],&frame[0][0]+H*W,&first[0][0]);run(v,j+.123f);for(int r=0;r<H;r++)for(int x=0;x<W;x++){V a=frame[r][x].val(),b=first[r][x].val();frame[r][x]=px((a+b)*.5f);}fwrite(frame,1,sizeof(frame),stdout);}
 }
}
#endif
