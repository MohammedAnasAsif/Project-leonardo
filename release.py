"""Local review and one-time handoff. No network publishing capability."""
from pathlib import Path
import hashlib,json,sqlite3,re,sys,struct,zipfile,subprocess
from urllib.parse import urlsplit

def digest(b):return hashlib.sha256(b).hexdigest()
def manifest():
 copy=Path('POSTS.md').read_text(encoding='utf-8-sig')
 sections=[s.split('\n',1)[1].strip() for s in copy.split('\n## ')[1:]]
 cards=[f'card-{i:02}.png' for i in range(1,10)]
 media=cards+['Leonardo.mp4']
 with zipfile.ZipFile('Carousel.zip') as z:
  assert sorted(z.namelist())==cards
  for c in cards:
   raw=Path(c).read_bytes()
   assert struct.unpack('>II',raw[16:24])==(1080,1350) and z.read(c)==raw
 thread=sections[1].split('\n\n')
 assert len(thread)==4 and max(map(len,thread))<=280
 assert len(sections[2])<=500 and len(sections[3])<=2200 and len(sections[0])<=3000
 return {'story':'metr-2025','media':{m:digest(Path(m).read_bytes()) for m in media},
 'posts':{d:{'copy':sections[i],'files':files} for d,i,files in [
 ('linkedin',0,[]),('x',1,[]),('threads',2,[]),('carousel',3,cards),('reel',3,media[-1:])]}}
def verify(ffmpeg):
 result=subprocess.run([ffmpeg,'-hide_banner','-xerror','-i','Leonardo.mp4','-af','volumedetect','-f','null','-'],capture_output=True,timeout=100,check=True)
 log=result.stderr.decode(errors='replace')
 assert all(x in log for x in ['Video: h264','1080x1920','24 fps','Audio: aac'])
 duration=re.search(r'Duration: 00:00:([\d.]+)',log)
 assert duration and 30<=float(duration[1])<=60
 assert float(re.search(r'max_volume: ([-.\d]+)',log)[1])<0
 return duration[1]
def reserve(db,m,d,account,approval):
 entry=m['posts'][d]
 token=digest(json.dumps([m,d,account],sort_keys=True).encode())
 if not account.strip() or approval!={'version':token,'rights':True,'preview':True,'owner':True,'account':account}:raise PermissionError('Exact owner, account, rights and preview confirmation required')
 content=digest(json.dumps([entry['copy'],[m['media'][f] for f in entry['files']]]).encode())
 with db:
  db.execute('CREATE TABLE IF NOT EXISTS dispatch(story,format,account,content,token UNIQUE,url UNIQUE,PRIMARY KEY(story,format,account),UNIQUE(account,format,content))')
  db.execute('INSERT INTO dispatch VALUES(?,?,?,?,?,NULL)',(m['story'],d,account,content,token))
 return token
def receipt(db,token,url):
 u=urlsplit(url)
 with db:
  row=db.execute('SELECT format FROM dispatch WHERE token=? AND url IS NULL',(token,)).fetchone()
  if not row:raise ValueError('No open reservation')
  host,path={'x':('x.com',r'/[\w]+/status/\d+'),'threads':('threads.com',r'/@[\w.]+/post/[\w-]+'),'linkedin':('linkedin.com',r'/(posts/[\w%-]+|feed/update/urn:li:activity:\d+)'),'carousel':('instagram.com',r'/p/[\w-]+'),'reel':('instagram.com',r'/reel/[\w-]+')}[row[0]]
  if u.scheme!='https' or u.netloc not in [host,'www.'+host] or u.query or u.fragment or not re.fullmatch(path+'/?',u.path):raise ValueError('Expected canonical URL')
  db.execute('UPDATE dispatch SET url=? WHERE token=?',(url,token))
if __name__=='__main__':
 m=manifest()
 if len(sys.argv)==1:
  print(verify(str(next(Path('lib/imageio_ffmpeg/binaries').glob('*.exe')))))
  Path('MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 else:
  if m!=json.loads(Path('MANIFEST.json').read_text(encoding='utf8')):raise ValueError('Changed package')
  db=sqlite3.connect('.local/publications.db')
  action,ref,val=sys.argv[1:]
  if action=='receipt':receipt(db,ref,val)
  elif action=='version':print(digest(json.dumps([m,ref,val],sort_keys=True).encode()))
  elif action=='reserve':print(reserve(db,m,ref,val,json.loads(Path('.local/approval.json').read_text(encoding='utf8'))))
  else:raise ValueError('Unknown operation')
