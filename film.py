from render import *
import render as g
fps=24
sr=24000
clips=[sf.read(f'{i}.wav')[0] for i in range(10)]
lines=open('lines.txt',encoding='utf-8-sig').read().replace('A I','AI').replace('two hundred and forty six','246').replace('twenty twenty five','2025').replace('nineteen percent','19%').replace('twenty percent','20%').splitlines()
length=[math.ceil(len(a)/1000)+10 for a in clips]+[204]
N=sum(length)
mix=np.zeros(N*1000)
for i,a in enumerate(clips):
 k=sum(length[:i])*1000+4000
 mix[k:k+len(a)]=a*.72/max(abs(a))
t=np.arange(len(mix))/sr
for i,note in enumerate([146.83,174.61,130.81,110,146.83,196,174.61,130.81,110,146.83,146.83]):
 k=sum(length[:i])*1000
 u=t[:min(len(t)-k,sr*7)]
 for j,m in enumerate([1,1.5,2,3,4.01]):
  v=np.maximum(0,u-j*.19)
  mix[k:k+len(u)]+=.021*np.sin(2*np.pi*note*m*v)*np.exp(-v*.59)*(1-np.exp(-v*14))
for k in range(0,len(t)-2400,sr):
 u=t[:2400];mix[k:k+2400]+=.034*np.sin(2*np.pi*1230*u)*np.exp(-u*94)
mix*=np.clip((t[-1]-t)/1.6,0,1)
sf.write('mix.wav',mix,sr)
p=sp.Popen([ff.get_ffmpeg_exe(),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','Leonardo.mp4'],stdin=sp.PIPE)
titles=['Did AI save time?','Early 2025','246 tasks','Random assignment','20% less','Reported effort','Time per task','One small study','Your next test','Follow the work','Study notes']
sub=['','16 developers','Open source','AI allowed  /  AI off','Perceived time','Implementation time','No AI = 100','Earlier tools','01   Predict','02   Track','']
proof=Image.new('RGB',(880,1564))
for i,n in enumerate(length):
 base(i,1920,True)
 txt(83,312,titles[i],86 if i!=3 else 77)
 if i==10:
  txt(85,560,pages[8][1],58,'georgiai',O,820)
  txt(85,1000,'Becker, Rush, Barnes & Rein|July 2025   /   METR|arXiv 2507.09089v2',46,'consola',W)
 elif i:
  txt(84,480,sub[i],52,'consolab',O)
 if i<10:
  g.d.rectangle((0,1300,1080,1920),K)
  txt(502,1350,lines[i],48,'arial',W,810,True)
 raw=g.im
 for j in range(n):
  a=raw.copy();g.d=ImageDraw.Draw(a);u=j/n
  if i==10 and j<95:
   g.d.rectangle((0,290,1080,1920),K)
   txt(85,400,'February 2026',82,'georgiai',O)
   txt(85,655,'A later trial suggested gains. Selection bias makes the size of any benefit uncertain.',59,'arial',W,820)
   txt(85,1220,'METR   /   24 FEB 2026',39,'consola',O)
  elif i==6:chart(700,min(1,u*3)**.55)
  elif i==1:
   for l in range(16):
    x=140+l%4*215;y=690+l//4*147
    if l<4+u*28:g.d.ellipse((x,y,x+80,y+80),outline=O,width=4,fill=O if i==1 else None)
  elif i==2:
   for l in range(min(246,int(400*u)+1)):
    x=99+(l%21)*39;y=660+l//21*45
    g.d.rectangle((x,y,x+21,y+23),O if l%21==0 else W)
  elif i==3:
   for sign,label in [(-1,'ON'),(1,'OFF')]:
    x=490+sign*280
    g.d.line([(490,660),(490,780),(x,990)],W,4)
    g.d.ellipse((x-48,942,x+48,1038),outline=O,width=6)
    txt(x,1090,label,48,'consolab',O,200,True)
   q=min(1,u*1.45)
   x=490-280*q;y=780+210*q
   g.d.ellipse((x-31,y-31,x+31,y+31),O)
  elif i==4:
   for l in range(10):
    x=90+l*84
    g.d.rectangle((x,760,x+61,1030),outline=W,width=3,fill=O if l<8 or u<.3 else None)
   txt(90,1100,'80 OF 100   /   INDEX',39,'consola')
  elif i==5 or i==9:
   for j2,s2 in enumerate(['First draft','Review','Revisions'] if i==5 else ['Forecast','Record time','Compare quality']):
    if u>j2*.26:
     txt(100,690+j2*175,'0'+str(j2+1),42,'consola',O)
     txt(205,680+j2*175,s2,65,'georgiai')
     g.d.line((100,780+j2*175,900,780+j2*175),W,2)
  elif i==7:
   txt(80,745,'2025',222,'georgiai',O)
   txt(90,1060,'FEBRUARY   —   JUNE',44,'consola')
  elif i and i<10:dial(500,917,282,2*math.pi*(u+i)/3)
  if j==n//2 or (i==10 and j==48):proof.paste(a.resize((220,391)),((3 if i==10 and j==48 else i%4)*220,i//4*391))
  if j<6 and i:a=Image.blend(prev,a,(j+1)/6)
  if i==10 and j>n-15:a=Image.blend(Image.new('RGB',a.size,K),a,(n-j)/15)
  p.stdin.write(a.tobytes())
 prev=a
 print(i,flush=True)
p.stdin.close();assert p.wait()==0
proof.crop((0,0,880,1173)).save('film-proof.jpg')



