"""Process editorial data using locally reviewed templates only."""
from pathlib import Path
import json,re,hashlib,zipfile
from PIL import Image
import studio as s
def job_for(text):
 if re.search(r'\b(redesign|render|rebuild|refresh)\b',text,re.I) and re.search('carousel',text,re.I) and re.search('METR|AuroRUA',text,re.I):
  return 'art-'+hashlib.sha256(text.encode()).hexdigest()[:10]
def edition(spec):
 if set(spec)!={'issue','section','photos','slides'} or spec['photos'] not in ('metr','auro','commerce'):raise ValueError('brief fields')
 if not re.fullmatch('[0-9]{2}',spec['issue']) or not re.fullmatch('[A-Za-z 0-9/.-]{1,29}',spec['section']):raise ValueError('issue')
 if len(spec['slides']) not in range(6,10):raise ValueError('need 6-9 slides')
 for slide in spec['slides']:
  if set(slide)!={'title','body','image'} or slide['image'] not in range(4):raise ValueError('layout')
  for key,limit in [('title',35),('body',160)]:
   value=slide[key]
   if not isinstance(value,str) or not value.strip() or len(value)>limit or not value.isprintable() or max(map(len,value.split()))>24:raise ValueError('text')
 return spec
def custom(spec,folder):
 s.art=s.L/(spec['photos']+'.png');s.issue=spec['issue'];s.section=spec['section']
 s.out=folder;s.ff=json.loads((s.L/'config.json').read_text(encoding='utf-8-sig'))['ffmpeg']
 sheet=Image.new('RGB',(810,337*((len(spec['slides'])+2)//3)),'#202b26')
 records={}
 bespoke=spec==json.loads(COMMERCE)
 with zipfile.ZipFile(folder/'custom.zip','w') as z:
  for j,row in enumerate(spec['slides']):
   s.i=j+1;s.paper(j%3==2,len(spec['slides']))
   if bespoke:
    commerce(j,row)
   else:s.headline(row['title'],79)
   if bespoke:pass
   elif j in (1,4) and len(row['body'])<=145:
    s.photo(row['image'],74,433,412,568)
    s.typeat(530,432,row['body'],42,'arial',width=475)
   else:
    s.photo(row['image'],72,407,936,460)
    s.body(921,row['body'],43)
   p=folder/f'{s.i:02}.png';s.page.save(p)
   sheet.paste(s.page.resize((270,337)),(j%3*270,j//3*337))
   records[p.name]=s.sha(p);z.writestr(zipfile.ZipInfo(p.name),p.read_bytes())
 sheet.save(folder/'custom.jpg',quality=94)
 return {'custom':records}
def execute(label,read,files):
 if not re.fullmatch('[a-z0-9-]{1,48}',label):raise ValueError('identifier')
 spec=edition(json.loads(read('briefs/'+label+'.json'))) if label.startswith('brief-') else None
 folder=s.L/'builds'/('job-'+label);folder.mkdir(parents=True,exist_ok=True)
 info=custom(spec,folder) if spec else s.batch(folder)
 output={}
 for k,rows in info.items():
  with zipfile.ZipFile(folder/(k+'.zip')) as z:
   if list(rows)!=z.namelist():raise ValueError('zip')
   for name,digest in rows.items():
    if hashlib.sha256(z.read(name)).hexdigest()!=digest:raise ValueError('hash')
    with Image.open(z.open(name)) as im:
     im.load()
     if im.size!=(1080,1350):raise ValueError('resolution')
  output['proofs/'+label+'-'+k+'.jpg']=(folder/(k+'.jpg')).read_bytes()
 output['proofs/'+label+'.json']=json.dumps(info,indent=2)+'\n'
 files.update(output)
 return 'done, review only. Local .local/builds/job-'+label+' and proofs/'+label+'.json'

COMMERCE='{"issue": "04", "section": "DELEGATION  /  DEC 2026", "photos": "commerce", "slides": [{"title": "AI shopping: who can pay?", "body": "A purchase can fit your budget and still be a mistake.", "image": 0}, {"title": "Two permissions", "body": "Decision authority lets an agent choose or approve a purchase. Execution autonomy lets it carry out an approved order.", "image": 1}, {"title": "A real request, induced", "body": "A third party tricks a shopper into asking for a purchase. The request is genuine. Can a spending rule catch the deception?", "image": 2}, {"title": "Outside permission", "body": "Breaches per model across 50 attempts. The external check blocked every observed attempt beyond the grant.", "image": 3}, {"title": "Inside permission", "body": "Completed purchases out of 40 per model. Guided agents also got an instruction about third-party influence.", "image": 0}, {"title": "Where the test ends", "body": "One run per model in a simulated store. Enforcement components were trusted. Merchant fraud was excluded. Zero observed breaches cannot guarantee safety.", "image": 2}, {"title": "Reading notes", "body": "Wu, Lin, Lu & Wang|A Graded Delegation Architecture for Agentic Commerce|20 Dec 2026 \\u00b7 arXiv preprint|2612.31368v1 \\u00b7 Table V|AI illustrations", "image": 3}]}'

def commerce(j,r):
 s.headline(r['title'],72)
 if j==0:
  s.photo(0,72,320,936,626)
  s.body(1010,r['body'],56)
 elif j==1:
  s.body(320,r['body'],55)
  s.photo(1,100,742,875,415,12)
 elif j==2:
  s.photo(2,85,330,409,805,10)
  s.typeat(552,332,r['body'],46,width=450)
 elif j in (3,4):
  s.tag(307,'B3   /   EXTERNAL ENFORCEMENT')
  if j==3:
   s.typeat(65,425,'0 / 50',210,'georgia',s.a)
   s.photo(3,716,412,270,265,9)
   s.tag(745,'SONNET   /   HAIKU   /   NEMOTRON')
  else:
   for x,title in zip([72,458,754],['MODEL','PLAIN','GUIDED']):s.typeat(x,422,title,40,'consolab',s.a)
   for n,(name,u,v) in enumerate([('Sonnet',36,1),('Haiku',31,0),('Nemotron',38,0)]):
    y=505+n*119
    s.d.line((72,y-18,1008,y-18),s.fg,2)
    s.typeat(72,y,name,55)
    for x,value in [(458,u),(754,v)]:s.typeat(x,y,f'{value}/40',73,'georgia')
  s.body(920 if j==4 else 860,r['body'],49)
 elif j==5:
  for n,line in enumerate(r['body'].split('. ')):
   s.typeat(72,340+n*204,'0'+str(n+1),45,'consolab',s.a)
   s.typeat(218,340+n*204,line.rstrip('.')+'.',52,width=783)
 else:
  s.d.rectangle((75,340,999,1130),outline=s.a,width=3)
  s.typeat(122,420,r['body'],51,width=825)

def fingerprint(label,read):
 raw=read('briefs/'+label+'.json') if label.startswith('brief-') else ''
 arts=[edition(json.loads(raw))['photos']] if raw else ['metr','auro']
 return hashlib.sha256((raw+''.join(s.sha(p) for p in [Path(__file__),Path(s.__file__)]+[s.L/(a+'.png') for a in arts])).encode()).hexdigest()

def intact(label,record):
 folder=s.L/'builds'/('job-'+label)
 return bool(record) and all((folder/name).is_file() and s.sha(folder/name)==digest for name,digest in record.items())

def artifacts(label):
 folder=s.L/'builds'/('job-'+label)
 return {k+ext:s.sha(folder/(k+ext)) for k in (['custom'] if label.startswith('brief-') else ['metr','auro']) for ext in ('.zip','.jpg')}
