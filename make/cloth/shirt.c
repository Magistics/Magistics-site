// A T-shirt on a hanger, as cloth. Two panels cut from one pattern, sewn at the sides, sleeves and shoulders, dropped on a hanger and left to hang.
// Position based dynamics: threads hold their length, cloth resists bending a little, layers push each other apart. Writes the vertices, the pattern coordinates and the triangles.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 20000
typedef struct{float x,y,z;}v3;
static v3 p[MAXN],keep[MAXN],pr[MAXN];static float U[MAXN],V[MAXN],w[MAXN];static int side[MAXN],n=0;
typedef struct{int a,b;float l,k;}con;static con C[400000];static int m=0;
static int T[80000][3],nt=0;
static float H=.0135f; // spacing of the threads we follow, metres
static float rnd(){return rand()/(float)RAND_MAX;}
// outline of the pattern, half of it: x to the side, y down from the top of the shoulder at the neck
static int inside(float x,float y,int back){x=fabsf(x);
  float neck=.095f,drop=back?.022f:.085f; if(x<neck){float t=x/neck;if(y<drop*sqrtf(fmaxf(0,1-t*t)))return 0;}
  // shoulder: falls 4.5 cm on its way to the sleeve
  float sh=(x-neck)*.20f; if(x>=neck&&y<sh)return 0;
  if(y>.735f)return 0;
  if(x<=.285f)return 1;
  // sleeve: goes on along the shoulder, 23 cm more, hangs down
  float d=x-.285f; if(d>.215f)return 0; float top=(x-neck)*.20f+d*.55f,bot=.262f+d*.16f; return y>=top&&y<=bot;}
static float topline(float x,int back){x=fabsf(x);float neck=.095f,drop=back?.022f:.085f;if(x<neck){float t=x/neck;return drop*sqrtf(fmaxf(0,1-t*t));}return (x-neck)*.20f+(x>.285f?(x-.285f)*.55f:0);}
static void link(int a,int b,float k){float dx=U[a]-U[b],dy=V[a]-V[b];C[m].a=a;C[m].b=b;C[m].l=sqrtf(dx*dx+dy*dy);C[m].k=k;m++;}
#define GX 120
#define GY 120
static int id[2][GX][GY];
int main(int c,char**v){int seed=c>1?atoi(v[1]):3;srand(seed);const char*out=c>2?v[2]:"shirt.txt";if(c>3)H=atof(v[3]);
  for(int s=0;s<2;s++)for(int i=0;i<GX;i++)for(int j=0;j<GY;j++){id[s][i][j]=-1;float x=(i-GX/2)*H,y=j*H;if(!inside(x,y,s))continue;id[s][i][j]=n;U[n]=x;V[n]=y;side[n]=s;float an=x>0.285f||x<-.285f?.35f:0; // the sleeves start a little lowered
    float ax=fabsf(x);p[n].x=x*(1-an*.10f);p[n].y=-y-(ax>.285f?(ax-.285f)*.35f:0);p[n].z=(s?-1:1)*(.034f+.012f*sinf(x*9+seed)*sinf(y*7+seed*2))+(rnd()-.5f)*.003f;w[n]=1;n++;}
  // the outline follows the pattern, not the grid
  for(int s=0;s<2;s++)for(int i=0;i<GX;i++){int a=-1,z=-1;for(int j=0;j<GY;j++)if(id[s][i][j]>=0){if(a<0)a=id[s][i][j];z=id[s][i][j];}if(a<0)continue;float x=U[a],y=topline(x,s);p[a].y+=V[a]-y;V[a]=y;if(fabsf(x)>.285f){float b=.262f+(fabsf(x)-.285f)*.16f;p[z].y+=V[z]-b;V[z]=b;}}
  for(int s=0;s<2;s++)for(int i=0;i<GX-2;i++)for(int j=0;j<GY-2;j++){int a=id[s][i][j],b=id[s][i+1][j],d=id[s][i][j+1],e=id[s][i+1][j+1];if(a<0){if(b>=0&&d>=0&&e>=0){int t[3]={b,s?e:d,s?d:e};memcpy(T[nt++],t,12);link(b,d,.5f);}continue;}
    if(b>=0)link(a,b,1);if(d>=0)link(a,d,1);if(e>=0&&b>=0&&d>=0){link(a,e,.35f);link(b,d,.35f);if((i+j)&1){int t[2][3]={{a,d,e},{a,e,b}};memcpy(T[nt],t,24);nt+=2;}else{int t[2][3]={{a,d,b},{b,d,e}};memcpy(T[nt],t,24);nt+=2;}if(s){int k;for(k=nt-2;k<nt;k++){int z=T[k][1];T[k][1]=T[k][2];T[k][2]=z;}}}
    if((b>=0)+(d>=0)+(e>=0)==2){int o0=b>=0?b:d,o1=e>=0?e:(b>=0?d:e);if(b>=0&&d>=0){o0=d;o1=b;link(b,d,.5f);}else if(b>=0){o0=e;o1=b;link(a,e,.5f);}else{o0=d;o1=e;link(a,e,.5f);}int t[3]={a,s?o1:o0,s?o0:o1};memcpy(T[nt++],t,12);}
    if(i<GX-3&&id[s][i+2][j]>=0&&b>=0)link(a,id[s][i+2][j],.030f);if(j<GY-3&&id[s][i][j+2]>=0&&d>=0)link(a,id[s][i][j+2],.030f);
    if(i<GX-5&&id[s][i+4][j]>=0&&b>=0)link(a,id[s][i+4][j],.010f);if(j<GY-5&&id[s][i][j+4]>=0&&d>=0)link(a,id[s][i][j+4],.010f);}
  // seams: where both panels have an edge on the shoulder, the side or under the sleeve, they are one
  int sew=0;static int seam[8000][2];static int grip[8000];for(int i=1;i<GX-1;i++)for(int j=0;j<GY-1;j++){int a=id[0][i][j],b=id[1][i][j];if(a<0||b<0)continue;float x=fabsf(U[a]),y=V[a];int up=j==0||id[0][i][j-1]<0,dn=id[0][i][j+1]<0,lf=id[0][i-1][j]<0,rt=id[0][i+1][j]<0;
    int shoulder=up&&x>=.095f,hem=y>.735f-H*1.5f,cuff=x>.50f-H*1.5f,edge=(lf||rt||dn)&&!hem&&!cuff;if(shoulder||edge){seam[sew][0]=a;seam[sew][1]=b;grip[sew]=shoulder&&x<.225f;sew++;}}
  memcpy(pr,p,sizeof p);
  // the hanger: two arms, 3.6 cm deep, from the neck down to the shoulders
  float hx=.218f,hy0=.004f,hy1=-.043f,hr=.0125f;
int S=c>4?atoi(v[4]):4200,it=12;float dt=1/200.f;
  static int head[65536],nxt[MAXN];
  for(int s=0;s<S;s++){float tt=s*dt,wind=s<S*.5f?1:.62f,damp=.990f;if(s==S-(c>5?atoi(v[5]):170))memcpy(keep,p,sizeof p);
    for(int i=0;i<n;i++){v3 o=p[i];float gx=.55f*wind*sinf(tt*1.3f+p[i].y*3)*(-p[i].y),gz=2.2f*wind*(sinf(tt*1.9f+p[i].x*5+seed)+.6f*sinf(tt*3.1f+p[i].y*8))*(-p[i].y+.1f);
      float ax=(p[i].x-pr[i].x)*damp+gx*dt*dt,ay=(p[i].y-pr[i].y)*damp-9.8f*dt*dt,az=(p[i].z-pr[i].z)*damp+gz*dt*dt,sp=sqrtf(ax*ax+ay*ay+az*az),lim=.0045f;if(sp>lim){float g=lim/sp;ax*=g;ay*=g;az*=g;}p[i].x+=ax;p[i].y+=ay;p[i].z+=az;pr[i]=o;}
    for(int r=0;r<it;r++){
      for(int k=0;k<m;k++){con*e=&C[k];v3*a=&p[e->a],*b=&p[e->b];float dx=b->x-a->x,dy=b->y-a->y,dz=b->z-a->z,L=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f;if(e->k<.05f&&L>e->l)continue;float g=(L-e->l)/L*.5f*e->k;a->x+=dx*g;a->y+=dy*g;a->z+=dz*g;b->x-=dx*g;b->y-=dy*g;b->z-=dz*g;}
      for(int k=0;k<sew;k++){v3*a=&p[seam[k][0]],*b=&p[seam[k][1]];float x=(a->x+b->x)*.5f,y=(a->y+b->y)*.5f,z=(a->z+b->z)*.5f,g=.0016f;a->x=b->x=x;a->y=b->y=y;if(grip[k]){z*=.72f;x+=(U[seam[k][0]]*.985f-x)*.25f;float t=fabsf(x)/hx;t=t>1?1:t;float yy=hy0+(hy1-hy0)*t+hr;if(y<yy)y=yy;a->x=b->x=x;a->y=b->y=y;}a->z=z+g;b->z=z-g;}
      for(int i=0;i<n;i++){float ax=fabsf(p[i].x),sx=p[i].x<0?-1:1,t=(ax*hx+(p[i].y-hy0)*(hy1-hy0))/(hx*hx+(hy1-hy0)*(hy1-hy0));t=t<0?0:t>1?1:t;float dx=ax-hx*t,dy=p[i].y-(hy0+(hy1-hy0)*t),dz=p[i].z,cz=dz>.012f?.012f:dz<-.012f?-.012f:dz;dz-=cz;float L=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f;if(L<hr){float g=hr/L;p[i].x=sx*(hx*t+dx*g);p[i].y=hy0+(hy1-hy0)*t+dy*g;p[i].z=cz+dz*g;pr[i].x+=(p[i].x-pr[i].x)*.9f;pr[i].z+=(p[i].z-pr[i].z)*.9f;pr[i].y+=(p[i].y-pr[i].y)*.9f;}}
    }
    if(s%600==0){float a=0,b=0;for(int i=0;i<n;i++){a=fmaxf(a,-p[i].y);b=fmaxf(b,fabsf(p[i].z));}printf("%d y %.3f z %.3f\n",s,a,b);fflush(stdout);}
    // layers push each other apart
    float R=H*.80f,cs=H*1.0f;if(s%2==0){memset(head,-1,sizeof head);for(int i=0;i<n;i++){int X=floorf(p[i].x/cs),Y=floorf(p[i].y/cs),Z=floorf(p[i].z/cs);unsigned h=((unsigned)(X*73856093)^(unsigned)(Y*19349663)^(unsigned)(Z*83492791))&65535;nxt[i]=head[h];head[h]=i;}
      for(int i=0;i<n;i++){int X=floorf(p[i].x/cs),Y=floorf(p[i].y/cs),Z=floorf(p[i].z/cs);for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int d=-1;d<2;d++){unsigned h=((unsigned)((X+a)*73856093)^(unsigned)((Y+b)*19349663)^(unsigned)((Z+d)*83492791))&65535;for(int k=head[h];k>=0;k=nxt[k]){if(k<=i)continue;if(side[i]==side[k]&&fabsf(U[i]-U[k])<H*2.6f&&fabsf(V[i]-V[k])<H*2.6f)continue;float dx=p[k].x-p[i].x,dy=p[k].y-p[i].y,dz=p[k].z-p[i].z,L=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f;if(L<R){float g=(R-L)/L*.5f;p[i].x-=dx*g;p[i].y-=dy*g;p[i].z-=dz*g;p[k].x+=dx*g;p[k].y+=dy*g;p[k].z+=dz*g;g*=.92f;pr[i].x-=dx*g;pr[i].y-=dy*g;pr[i].z-=dz*g;pr[k].x+=dx*g;pr[k].y+=dy*g;pr[k].z+=dz*g;}}}}}
  }
  for(int i=0;i<n;i++)if(!(fabsf(p[i].x)<5)){printf("flew apart\n");break;}
  FILE*f=fopen(out,"w");fprintf(f,"%d %d\n",n,nt);float ym=0,xm=0,zm=0;for(int i=0;i<n;i++){fprintf(f,"%.5f %.5f %.5f %.4f %.4f %d %.5f %.5f %.5f\n",p[i].x,p[i].y,p[i].z,U[i],V[i],side[i],keep[i].x,keep[i].y,keep[i].z);if(-p[i].y>ym)ym=-p[i].y;if(fabsf(p[i].x)>xm)xm=fabsf(p[i].x);if(fabsf(p[i].z)>zm)zm=fabsf(p[i].z);}for(int i=0;i<nt;i++)fprintf(f,"%d %d %d\n",T[i][0],T[i][1],T[i][2]);fclose(f);printf("seed %d: %d points, %d triangles, %d threads, %d seam points, size x %.2f y %.2f z %.2f\n",seed,n,nt,m,sew,xm,ym,zm);}
