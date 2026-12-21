from PIL import Image,ImageDraw,ImageFont
import numpy as np,soundfile as sf,subprocess as sp,imageio_ffmpeg as ff,math,functools
K='#111111';W='#F4F0E8';R='#B83232';O='#F39858'
@functools.lru_cache(None)
def font(f,z):return ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',z)
def txt(x,y,s,z,f='georgia',c=None,w=915,center=False):
 for l in s.split('|'):
  words=l.split();line=''
  for a in words+['']:
   if not a or d.textlength((line+' '+a).strip(),font=font(f,z))>w:
    d.text((x,y),line,font=font(f,z),fill=c or ink,anchor='mt' if center else 'lt')
    y+=int(z*1.23);line=''
   line=(line+' '+a).strip()
 return y
cover=Image.open('cover.png').convert('RGB').resize((1080,1350))
def base(i,h,dark):
 global im,d,ink,accent,bg
 ink,accent,bg=(W,O,K) if dark else (K,R,W)
 im=Image.new('RGB',(1080,h),bg)
 if not i:im.paste(cover if h==1350 else cover.resize((970,1213)),(0,0) if h==1350 else (55,112))
 d=ImageDraw.Draw(im)
 y=68 if h==1350 else 190
 d.rectangle((78,y,95,y+27),accent)
 txt(112,y,'L E O N A R D O',33,'consolab')
 txt(685,y,'FIELD NOTES   /   01',26,'consola')
 d.line((78,y+53,996,y+53),ink,2)
def dial(x,y,r,a):
 for j in range(60):
  t=j*math.pi/30
  def p(b):return (x+b*math.sin(t),y-b*math.cos(t))
  d.line([p(r),p(r-(31 if j%5==0 else 12))],ink,5 if j%5==0 else 2)
 t=a;d.line([(x,y),p(r-42)],accent,11);d.ellipse((x-15,y-15,x+15,y+15),accent)
def chart(y,u):
 for j,(s,v) in enumerate([('NO AI    /    BASELINE',100),('AI    /    RETROSPECTIVE',80),('AI    /    MODEL ESTIMATE',119)]):
  b=y+j*151
  txt(85,b,s,31,'consolab');txt(844,b,str(v),37,'consolab')
  d.rectangle((85,b+55,85+int(7*v*u),b+92),[ink,'#888888',accent][j])
pages=[
('Did AI save time?','',''),
('A feeling of speed','Code appears in seconds. But how long does it take to check, revise and finish the whole task?','METR studied that question in early 2025.'),
('Familiar territory','16 developers|246 tasks','Experienced contributors worked in open-source projects they knew well. They mostly used Cursor Pro with Claude 3.5 or 3.7 Sonnet when AI was allowed.'),
('One task at a time','AI allowed|AI off','Developers defined the work first. Researchers randomly assigned access to AI, then compared reported work time, including revisions after review.'),
('After the trial','20% less','That’s how much time developers thought AI had saved them. The researchers’ estimate from reported hours went the other way.'),
('Time per task','','With AI allowed, the estimated increase was 19%. The 95% confidence interval ran from 2% to 39% longer.'),
('Who volunteers?','A later trial hinted at gains. Some developers were reluctant to give up AI for a trial.','If the people who benefit most opt out, a study can miss some of the gains. Today’s tools and teams may also differ.'),
('Run a small test','01    Predict the time.|02    Log the work.|03    Count the fixes.','Compare similar tasks with and without AI. Include review and rework. A fast first draft can still take a long time to ship.'),
('Reading list','Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity','Joel Becker, Nate Rush, Elizabeth Barnes & David Rein  /  July 2025|arXiv 2507.09089v2  ·  Preprint')]
sheet=Image.new('RGB',(810,1014))
for i,(title,a,b) in enumerate(pages):
 base(i,1350,i in (0,3,4,8))
 txt(78,167,title,103 if not i else 88)
 if i:
  if i==5:
   txt(82,325,'INDEX   /   NO AI = 100',32,'consolab',accent);chart(430,1)
  elif i==1:
   txt(79,330,a,54,'arial');dial(535,801,210,1.95)
  elif i==8:
   txt(80,338,a,57,'georgiai',accent);txt(82,695,b,40,'arial')
   txt(82,955,'METR   /   24 FEB 2026',32,'consolab',accent)
   txt(82,1020,'We are Changing our Developer Productivity Experiment Design',45)
  else:
   txt(80,380,a,{2:115,3:121,4:183,6:65,7:71}[i],'georgiai',accent)
   if i==3:
    for j in range(2):
     for q in range(8):d.ellipse((720+q*32,440+j*150,740+q*32,460+j*150),outline=accent,fill=accent if j==0 else None,width=3)
   if i==4:txt(86,659,'PERCEIVED TIME   /   SELF-ESTIMATE',32,'consola')
  if i!=8:txt(82,1070 if i==1 else 919 if i==5 else 827,b,43,'arial')
  d.line((78,1227,996,1227),ink,2);txt(80,1260,'SOFTWARE   /   2025 CASE STUDY',27,'consola');txt(890,1260,f'0{i+1}/09',28,'consolab')
 else:txt(570,323,'EARLY 2025   /   SOFTWARE',29,'consolab',O)
 im.save(f'card-{i+1:02}.png');sheet.paste(im.resize((270,338)),(i%3*270,i//3*338))
sheet.save('proof.jpg',quality=93)


