"""Export issue 03 from original collage plus editorial plates."""
from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
import zipfile,subprocess
root=Path('.local/robot')
root.mkdir(exist_ok=True)
ff=next(Path('lib/imageio_ffmpeg/binaries').glob('*.exe'))
subprocess.run([ff,'-loglevel','error','-y','-i','.local/issue03.png','-vf','scale=1080:1350:flags=lanczos',root/'01.png'],check=True)
paper='#F4E9D6';ink='#202A25';red='#993918';gold='#F1A973'
def label(x,y,text,z,f='georgia',c=None,w=915):
 for paragraph in text.split('|'):
  font=ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',z)
  line=''
  for word in paragraph.split()+['']:
   if not word or d.textlength(line+' '+word,font=font)>w:
    d.text((x,y),line,fill=c or fg,font=font,anchor='lt')
    y+=round(z*1.22);line=''
   line=(line+' '+word).strip()
 return y
def plate(i,title):
 global im,d,bg,fg,a
 bg,fg,a=(ink,paper,gold) if i in (3,5) else (paper,ink,red)
 im=Image.new('RGB',(1080,1350),bg);d=ImageDraw.Draw(im)
 label(72,65,'L E O N A R D O',32,'consolab')
 label(676,65,'FIELD NOTES  /  03',29,'consola')
 d.line((72,127,1000,127),fg,2)
 label(72,205,title,86)
 d.line((72,1213,1000,1213),fg,2)
 label(72,1255,'ROBOTICS     /     DEC 2026',30,'consola')
 label(888,1255,f'0{i}/07',30,'consola')
def finish(i,y):
 assert y<1210,y
 im.save(root/f'{i:02}.png')
plate(2,'Where did the|mistake begin?')
label(78,495,'Imagine a robot dropping a carton beside a tray. The first mistake may have happened earlier, when it judged where the tray was.',52,'arial')
for j,t in enumerate(['Locate','Grip','Lift','Release']):
 x=80+j*230
 d.line((x,936,x+210,936),a if not j else fg,4)
 d.ellipse((x,922,x+28,950),a if not j else fg)
 label(x,990,t,44,'georgiai',a if not j else fg)
finish(2,label(80,1115,'ILLUSTRATIVE SEQUENCE',30,'consola',a))
plate(3,'Rewind the trial')
y=418
for j,(h,s) in enumerate([('Audit','A second model checks the video, tool calls and hidden simulator state.'),('Replay','It suggests a correction. The robot tries again from the suspected misstep.'),('Train','The team keeps successful retries and removes the hint from the training input.')]):
 label(80,y,'0'+str(j+1),38,'consola',a)
 label(201,y,h,56,'georgiai',a)
 y=label(202,y+85,s,42,'arial',w=780)+61
finish(3,y-61)
plate(4,'Did the hint help?')
label(80,390,'LIBERO-PRO   /   SIMULATED SUCCESS',34,'consolab',a)
for j,(s,v) in enumerate([('Expanded tools',77.1),('Add failure replay',78.3),('Add guidance',80.9)]):
 y=520+j*143
 label(80,y,s,43,'arial');label(810,y,f'{v}%',42,'consolab')
 d.rectangle((80,y+66,980,y+91),'#D9CEBE')
 d.rectangle((80,y+66,80+9*v,y+91),a if j==2 else fg)
finish(4,label(80,1000,'Guidance added 2.6 percentage points over replay alone. Table III gives no uncertainty interval for that gap.',43,'arial'))
plate(5,'On a physical arm')
label(70,388,'17 / 25',151,'georgiai',a)
for j,(s,n) in enumerate(zip(['Stack','Plant','Pen','Cube','Basket'],[5,4,3,2,3])):
 y=637+j*82
 label(85,y,s,40,'arial')
 for k in range(5):
  x=460+k*99
  d.ellipse((x,y,x+39,y+39),fill=a if k<n else None,outline=a,width=3)
finish(5,label(80,1100,'FILLED DOT   /   SUCCESSFUL ATTEMPT',33,'consola',a))
plate(6,'What can’t|we rewind?')
label(80,516,'A simulator can restore an earlier scene. In a real kitchen, someone has to pick up the carton.',57,'georgiai',a)
finish(6,label(80,879,'The physical test covered five tasks on one setup. It tested the whole system, so we can’t isolate how much the hint helped on the real arm.',45,'arial'))
plate(7,'Read the study')
label(80,383,'AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning',55,'georgiai',a)
label(80,705,'Rui Li, Zexin He, Chengkai Jin, Zhi Hou and Xingang Pan',42,'arial')
label(80,897,'18 DEC 2026   /   PREPRINT|arxiv.org/abs/2612.31345v1',37,'consolab')
finish(7,label(80,1075,'Figure 2 and Tables III and VII. The cover is an AI illustration of the idea.',36,'arial'))
sheet=Image.new('RGB',(960,600),ink)
with zipfile.ZipFile('Robot-carousel.zip','w') as z:
 for i in range(7):
  p=root/f'{i+1:02}.png';z.write(p,p.name)
  sheet.paste(Image.open(p).resize((240,300)),(i%4*240,i//4*300))
sheet.save('robot-proof.jpg',quality=94)
