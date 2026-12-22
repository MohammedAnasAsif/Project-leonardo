"""Leonardo print compositor. Original art stays local. Pure data in, never remote code."""
import hashlib, json, zipfile, subprocess, functools, os, re
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw

L=Path('.local')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@functools.lru_cache(None)
def font(f,n):return ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',n)
def typeat(x,y,text,size=48,f='arial',c=None,width=925,bottom=1220):
 for line in text.split('|'):
  s=''
  for word in line.split()+['']:
   if not word or d.textlength((s+' '+word).strip(),font=font(f,size))>width:
    b=d.textbbox((x,y),s,font=font(f,size),anchor='lt')
    if b[0]<0 or b[2]>1020 or b[3]>bottom or b[2]-x>width+6:raise ValueError((s,b,bottom))
    d.text((x,y),s,font=font(f,size),fill=c or fg,anchor='lt')
    y+=int(size*1.21)
    s=''
   s=(s+' '+word).strip()
 return y
def paper(dark=False,total=7):
 global page,d,fg,bg,a
 bg,fg,a=('#202b26','#fff3df','#ffae6a') if dark else ('#f4ecdf','#24231e','#9a3819')
 page=Image.new('RGB',(1080,1350),bg);d=ImageDraw.Draw(page)
 typeat(72,64,'L E O N A R D O',34,'consolab')
 typeat(697,66,'FIELD NOTES  /  '+issue,30,'consola')
 d.line((72,122,1008,122),fg,2)
 d.line((72,1230,1008,1230),fg,2)
 typeat(72,1263,section,31,'consola',bottom=1320)
 typeat(884,1262,f'{i:02} / {total:02}',30,'consolab',bottom=1320)
def photo(which,x,y,w,h,frame=0):
 # FFmpeg places the relevant region of the four-print contact sheet in a print box.
 cache=L/'print-cache'
 cache.mkdir(exist_ok=True)
 path=cache/f'piece-{sha(art)}-{which}-{w}-{h}.jpg'
 if path.is_file():
  try:
   with Image.open(path) as test:
    test.load()
    if test.size!=(w,h):raise ValueError()
  except (OSError,ValueError):path.unlink()

 if not path.exists():
  cmd=f'crop=iw/2-10:ih/2-10:{which%2}*iw/2+5:{which//2}*ih/2+5,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}'
  tmp=path.with_suffix(f'.{os.getpid()}.jpg')
  subprocess.run([ff,'-threads','1','-filter_threads','1','-loglevel','error','-y','-i',art,'-vf',cmd,'-frames:v','1','-q:v','1',tmp],timeout=120,check=True,creationflags=subprocess.CREATE_NO_WINDOW)
  with Image.open(tmp) as test:
   test.load()
   if test.size!=(w,h):raise ValueError('Bad print dimensions')
  os.replace(tmp,path)
 if frame:
  d.rectangle((x-frame+7,y-frame+8,x+w+frame+7,y+h+frame+8),'#443624')
  d.rectangle((x-frame,y-frame,x+w+frame,y+h+frame),'#fff7ee')
 page.paste(Image.open(path),(x,y))
def headline(s,n=92):
 typeat(70,181,s,n,'georgia',bottom=414)
def tag(y,s):typeat(72,y,s,32,'consolab',a)
def body(y,s,n=48):typeat(72,y,s,n)
def bars(rows,scale):
 for j,(s,v) in enumerate(rows):
  y=475+j*146
  typeat(72,y,s,43)
  typeat(838,y,str(v)+('%' if robot else ''),46,'consolab')
  d.rectangle((72,y+68,1008,y+99),'#d6ccbb')
  d.rectangle((72,y+68,72+round(936*v/scale),y+99),a if j==2 else fg)
def layout():
 paper(i in [3,5])
 if i==1:
  headline('A second try|for a robot' if robot else 'Did AI really|save time?',100)
  photo(0 if robot else 1,72,440,936,696)
  photo(1 if robot else 0,120 if robot else 623,823,324,324,13)
  typeat(493 if robot else 75,1173,'SIMULATION TO HARDWARE' if robot else 'A DEVELOPER FIELD STUDY',31,'consolab',a)
 if i==2:
  headline('Where did the|mistake begin?' if robot else 'A fast first draft')
  if robot:
   photo(1,72,423,516,440)
   photo(2,609,481,399,382)
   body(927,'Imagine a robot missing a tray. It may have misjudged the tray’s position several steps before releasing the object.')
  else:
   photo(3,72,330,936,450)
   tag(837,'THE QUESTION')
   body(918,'AI can suggest code in seconds. How much work remains once a developer checks it, tests it and makes revisions?')
 if i==3:
  headline('Rewind the trial' if robot else 'The experiment',85)
  photo(2,72,324,445,445)
  if robot:
   typeat(573,354,'01  Audit|02  Replay|03  Train',57,'georgiai',a,428)
   typeat(573,643,'IN SIMULATION',32,'consolab')
   body(842,'A second model spots a likely wrong turn and offers a hint. The robot tries again from there. Successful retries become training examples with the hints removed.',46)
  else:
   typeat(575,348,'16',103,'georgia',a)
   typeat(581,478,'DEVELOPERS',32,'consola')
   typeat(575,550,'246',103,'georgia',a)
   typeat(581,682,'REAL TASKS',32,'consola')
   body(839,'On familiar open-source projects, METR randomly assigned which tasks allowed AI. Developers reported their working time, including revisions after review.',46)
 if i==4:
  headline('Did the hint help?' if robot else 'Two views of time',84)
  tag(352,'LIBERO-PRO   /   SIMULATED SUCCESS' if robot else 'TIME INDEX   /   NO AI = 100')
  bars([('Expanded tools',77.1),('Add failure replay',78.3),('Add guidance',80.9)] if robot else [('Without AI',100),('Afterward, developers guessed',80),('Estimate from reported hours',119)],100 if robot else 125)
  body(951,'Guidance added 2.6 percentage points over replay alone. Table III gives no uncertainty interval for that difference.' if robot else 'Developers thought they saved 20%. METR estimated 19% more time with AI allowed. These are relative values, not minutes.',45)
 if i==5:
  if robot:
   headline('A physical test')
   typeat(72,337,'17 / 25',140,'georgiai',a)
   photo(3,691,320,298,244,8)
   for j,(s,n) in enumerate(zip(['Stack','Plant','Pen','Cube','Basket'],[5,4,3,2,3])):
    y=626+85*j;typeat(72,y,s,43)
    for k in range(5):
     x=452+k*120;d.ellipse((x,y,x+40,y+40),fill=a if k<n else None,outline=a,width=3)
   body(1090,'Each filled dot marks one successful trial on a single robot arm.',43)
  else:
   headline('How certain?')
   typeat(72,343,'2% to 39%',128,'georgiai',a)
   body(541,'The 95% confidence interval for the increase in work time was wide. The study involved a small group using early 2025 tools.',46)
   photo(0,72,894,936,274)
 if i==6:
  headline('No rewind button' if robot else 'Who volunteers?',87)
  photo(3 if robot else 1,72,340,936,455)
  tag(856,'THE LIMIT   /   HARDWARE' if robot else 'FOLLOW-UP   /   FEB 2026')
  body(937,'The five tasks tested the whole system. They can’t tell us how much the hint alone helped. A real arm can’t restore a saved scene.' if robot else 'A later trial hinted at gains. Some developers were reluctant to give up AI. That makes the size of any benefit hard to pin down.',46)
 if i==7:
  headline('Reading notes')
  photo(0 if robot else 3,72,332,334,268)
  typeat(453,356,'18 DEC 2026|PREPRINT|TABLES III & VII' if robot else '25 JUL 2025|PREPRINT|FIGURE 1',42,'consolab',a,550)
  typeat(72,661,'AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning' if robot else 'Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity',48,'georgiai',bottom=930)
  typeat(72,938,'Li, He, Jin, Hou & Pan' if robot else 'Becker, Rush, Barnes & Rein',42)
  typeat(72,1010,'arxiv.org/abs/2612.31345v1' if robot else 'arxiv.org/abs/2507.09089v2',39,'consolab',a)
  typeat(72,1100,'The images are AI illustrations. They do not show the study apparatus.' if robot else 'METR update, 24 Feb 2026. Links in caption. Images are AI illustrations.',36)
def build(name,folder):
 global robot,art,out,ff,section,issue,i
 robot=name=='auro';issue='03' if robot else '01'
 art=L/(name+'.png');out=folder/name;out.mkdir(exist_ok=True,parents=True)
 ff=json.loads((L/'config.json').read_text(encoding='utf-8-sig'))['ffmpeg']
 section='ROBOTICS   /   DEC 2026' if robot else 'SOFTWARE   /   EARLY 2025'
 sheet=Image.new('RGB',(1080,675),'#202b26')
 records={}
 with zipfile.ZipFile(folder/(name+'.zip'),'w') as z:
  for i in range(1,8):
   layout()
   p=out/f'{i:02}.png';page.save(p)
   records[p.name]=sha(p)
   z.writestr(zipfile.ZipInfo(p.name),p.read_bytes())
   sheet.paste(page.resize((270,337)),((i-1)%4*270,(i-1)//4*337))
 ImageDraw.Draw(sheet).text((839,507),'LEONARDO',font=font('consolab',32),fill='#f4ecdf')
 sheet.save(folder/(name+'.jpg'),quality=95)
 return records
def batch(folder):
 folder=Path(folder)
 info={name:build(name,folder) for name in ['metr','auro']}
 (folder/'hashes.json').write_text(json.dumps(info,indent=2)+'\n',encoding='utf8')
 return info
if __name__=='__main__':batch('.local/edition3')
