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
 with zipfile.ZipFile(folder/'custom.zip','w') as z:
  for j,row in enumerate(spec['slides']):
   s.i=j+1;s.paper(j%3==2,len(spec['slides']))
   s.headline(row['title'],79)
   if j in (1,4) and len(row['body'])<=145:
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
