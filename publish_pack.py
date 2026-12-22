"""Create a standalone release candidate per story and destination; no browser or posting access."""
from pathlib import Path
import json,hashlib,zipfile,io,re
from PIL import Image
from release import digest
root=Path('.local/edition3')
old=json.loads(Path('MANIFEST.json').read_text(encoding='utf8'))
field=Path('FIELD-NOTES.md').read_text(encoding='utf8')
def section(left,right=''):
 text=field.split(left,1)[1]
 return (text.split(right,1)[0] if right else text).strip()
accounts=json.loads(Path('.local/destinations.json').read_text(encoding='utf-8-sig'))
records={};private={}
def put(name,dest,copy,media=None):
 if dest=='x':
  parts=copy.split('\n\n')
  assert all(len(p)<=280 and p.startswith(str(i)+'/') for i,p in enumerate(parts,1))
 else:assert len(copy)<={'linkedin':3000,'threads':500,'carousel':2200,'reel':2200}[dest]
 item={'destination':dest,'copy':copy,'media':media or {}}
 item['revision']=digest(json.dumps(item,sort_keys=True).encode())
 records[name]=item;private[name]={'account':accounts[dest],'revision':item['revision'],'approved':False}
for platform in ('linkedin','x','threads'):
 put('metr-'+platform,platform,old['posts'][platform]['copy'])
for dest,text in [('linkedin',section('**LinkedIn**','**X**')),('x',section('**X**','**Threads**')),('threads',section('**Threads**','## Visual exploration'))]:
 put('auro-'+dest,dest,text)
hashes=json.loads((root/'hashes.json').read_text())
for story in ('metr','auro'):
 media={}
 with zipfile.ZipFile(root/(story+'.zip')) as z:
  assert len(z.namelist())==7
  for f in z.namelist():
   raw=z.read(f)
   assert digest(raw)==hashes[story][f]
   im=Image.open(io.BytesIO(raw));im.load()
   assert im.size==(1080,1350)
   media[story+'/'+f]=digest(raw)
 text=old['posts']['carousel']['copy'].split('AI-generated illustration.')[0].strip()+'\n\nImages are AI illustrations.' if story=='metr' else section('### Instagram caption for the robotics carousel').replace('The cover is a synthetic illustration. The carton is an explanatory example.', 'Images are AI illustrations. The tray example is hypothetical.')
 put(story+'-carousel','carousel',text,media)
for label in ('music','narrated'):
 path=root/(label+'.mp4')
 text=old['posts']['reel']['copy'].split('AI-generated illustration.')[0].strip()+'\n\nAI-generated imagery and original score.'+(' Synthetic narration.' if label=='narrated' else '')
 put('metr-'+label,'reel',text,{path.name:digest(path.read_bytes())})
Path('EDITION-3.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
(root/'accounts-review.json').write_text(json.dumps(private,indent=2),encoding='utf8')
print(len(records),'review candidates')
