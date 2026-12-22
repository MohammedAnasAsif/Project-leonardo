"""Installed as a reviewed snapshot. GitHub is a data queue, never a shell."""
import os,sys,json,logging,subprocess,datetime,re,hashlib,msvcrt
from logging.handlers import RotatingFileHandler
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import discovery,release,editor,creative
LOCAL=Path('.local')
ROOT=Path.cwd()
REPO='https://github.com/MohammedAnasAsif/Project-leonardo.git'
def git(*args,body=None):
 p=subprocess.run([cfg['git'],'-c','user.name=Leonardo Worker','-c','user.email=worker@localhost',*args],input=body,capture_output=True,timeout=240 if args[0]=='push' else 100,creationflags=subprocess.CREATE_NO_WINDOW)
 if p.returncode:raise RuntimeError(args[0]+' failed '+p.stderr.decode(errors='replace')[:250])
 return p.stdout.decode('utf8').strip()
def publish_report(head,files):
 # Keep user staging untouched. A competing fast-forward causes rejection and a fresh run.
 tmp=LOCAL/'report.index'
 tmp.unlink(missing_ok=True)
 os.environ['GIT_INDEX_FILE']=str(tmp.resolve())
 try:
  git('read-tree',head)
  for name,s in files.items():
   sha=git('hash-object','-w','--stdin',body=s if isinstance(s,bytes) else s.encode('utf8'))
   git('update-index','--add','--cacheinfo','100644',sha,name)
  commit=git('commit-tree',git('write-tree'),'-p',head,'-m','Leonardo daily discovery and queue results')
 finally:os.environ.pop('GIT_INDEX_FILE')
 try:
  git('push','origin',commit+':refs/heads/main')
 except subprocess.TimeoutExpired:
  logging.warning('Push timed out. Checking remote before retry.')
  if git('ls-remote','origin','refs/heads/main').split()[0]!=commit:raise
 git('merge','--ff-only',commit)
def shortlist(rows):
 # Diversify sources within freshness buckets. Never promote metadata to verified claims.
 picked=[];used=set()
 for band in ('24h','7d'):
  for r in rows:
   if r['priority']==band and r['source'] not in used:
    picked.append(r);used.add(r['source'])
 return picked

def run():
 if git('branch','--show-current')!='main' or git('remote','get-url','origin')!=REPO or git('remote','get-url','--push','origin')!=REPO:raise RuntimeError('Unexpected branch or remote')
 git('fetch','origin','main')
 head=git('rev-parse','FETCH_HEAD')
 if git('merge-base','HEAD',head)!=git('rev-parse','HEAD'):raise RuntimeError('Local commits pending review')
 changed=git('diff','--name-only','HEAD',head).splitlines()
 if any(n.startswith(('.local/','lib/','.git/')) or n.endswith(('.mp4','.png','.exe','.dll')) for n in changed):raise RuntimeError('Protected local paths')
 git('merge','--ff-only',head)
 def read(name):return git('show',head+':'+name)
 now=datetime.datetime.now().astimezone()
 day=now.date().isoformat()
 docs=[read(x+'.md') for x in ['AGENTS','BRAND','TASKS','REVIEW']]
 fingerprint=release.digest('\n'.join(docs).encode())
 exists=git('ls-tree','--name-only',head,'automation/state.json')
 state=json.loads(read('automation/state.json')) if exists else dict(feeds={},seen=[],jobs={},errors=[],docs='',history=[])
 files={};notes=[]
 if fingerprint!=state['docs']:
  for i,section in enumerate(['protocol','brand','queue','review']):
   state.setdefault('tracked',{})[section]=release.digest(docs[i].encode())
  state['docs']=fingerprint
  pending=re.findall(r'^- \[ \] (.*)',docs[2],re.M)
  notes.append('Read instructions at '+head[:9]+'. '+str(len(pending))+' open checkboxes. See automation/inbox.json for manual items.')
  inbox=[]
  for x in [s for s in pending if not s.startswith('run:')]:
   route='review'
   if len(inbox)<5:
    try:route=editor.classify(x)
    except Exception:logging.exception('routing fallback')
   inbox.append({'task':x,'route':route})
  files['automation/inbox.json']=json.dumps(inbox,indent=2)+'\n'
 jobs=re.findall(r'^- \[ \] run:([a-z-]+) ([a-z0-9-]{1,48})$',docs[2],re.M)
 for line in re.findall(r'^- \[ \] (.*)',docs[2],re.M):
  ref=creative.job_for(line)
  if ref:jobs.append(('render',ref))
 for path in git('ls-tree','-r','--name-only',head,'briefs/').splitlines():
  hit=re.fullmatch(r'briefs/(brief-[a-z0-9-]{1,40})\.json',path)
  if hit:jobs.append(('render',hit[1]))
 if now.hour>=7 or ('discover','daily') in jobs and not state['feeds']:
  old=len(state['seen'])
  fresh,errors=discovery.collect(state,now)
  if fresh or day not in state['history']:
   path='discovery/'+day+'.json'
   previous=json.loads(read(path)) if git('ls-tree','--name-only',head,path) else []
   files[path]=json.dumps(previous+fresh,indent=2,ensure_ascii=False)+'\n'
   files['discovery/shortlist.json']=json.dumps(shortlist(previous+fresh),indent=2,ensure_ascii=False)+'\n'
   if day not in state['history']:state['history'].append(day)
   notes.append(f'{len(fresh)} new unverified leads in {path}.')
  if fresh:
   for item in fresh:
    if item['source']=='arXiv':
     state.setdefault('papers',{})[day]=item['url']
     break
  if errors!=state['errors']:
   notes.append('Pending retry: '+', '.join(errors) if errors else 'Feed failures recovered.')
   state['errors']=errors
  if errors:logging.warning('retry %s',errors)
 for stamp,url in list(state.get('papers',{}).items())[:2]:
  try:
   count=editor.index_paper(url,LOCAL)
   notes.append(f'Indexed {count} PDF pages locally for {url}. Full editorial reading and verification pending.')
   del state['papers'][stamp]
  except Exception:
   logging.exception('paper retry')
   state['papers'][stamp]=state['papers'].pop(stamp)
   if stamp not in state.setdefault('paper_errors',[]):
    notes.append('PDF indexing pending retry for '+url)
    state['paper_errors'].append(stamp)
 jobs.extend(('render',k[7:]) for k in state['jobs'] if re.fullmatch('render/art-[0-9a-f]{10}',k))
 for kind,label in dict.fromkeys(jobs):
  if label=='brief-commerce-v1':continue
  key=kind+'/'+label
  if kind!='render' and state['jobs'].get(key,'').startswith('done'):continue
  try:
   if kind=='render':
    fp=creative.fingerprint(label,read)
    prior=state.setdefault('renders',{}).get(label,{})
    if state['jobs'].get(key,'').startswith('done') and prior.get('input')==fp and creative.intact(label,prior.get('files')):continue
    outcome=creative.execute(label,read,files)
    state['renders'][label]=dict(input=fp,files=creative.artifacts(label))
    notes.append('Verified '+label+' input '+fp[:12]+'.')
   elif kind=='discover':
    if not all(state['feeds'].get(s)==day for s in discovery.SOURCES):continue
    outcome='done, '+str(len(state['feeds']))+' feeds checked'
   elif kind=='brief':
    if not state['history']:continue
    name='discovery/'+state['history'][-1]+'.json'
    rows=json.loads(files[name] if name in files else read(name))
    files['discovery/shortlist.json']=json.dumps(shortlist(rows),indent=2,ensure_ascii=False)+'\n'
    outcome='done, '+str(len(shortlist(rows)))+' source-diverse leads for editorial review'
   elif kind=='verify':
    if release.manifest()!=json.loads(read('MANIFEST.json')):raise ValueError('manifest mismatch')
    outcome='done, ZIP, copy limits, hashes and full decode '+release.verify(cfg['ffmpeg'])+'s'
   elif kind=='mix':
    order=['latest','technical','latest','industry','latest','latest','technical','latest','foundational','latest']
    files['automation/rotation.json']=json.dumps(list(zip(order,['photo','paint','photo','graphic','photo','paint','photo','graphic','paint','photo'])),indent=2)+'\n'
    outcome='done, generated 6/2/1/1 editorial rotation'
   else:outcome='manual review required'
  except Exception as e:
   logging.exception(key);outcome='retry '+type(e).__name__
  if state['jobs'].get(key)!=outcome:
   notes.append(key+' '+outcome+'.');state['jobs'][key]=outcome
 if notes:
  files['PROGRESS.md']=read('PROGRESS.md')+'\n\n## '+now.isoformat(timespec='minutes')+' — Local worker\n\n'+'\n'.join('- '+n for n in notes)+'\n'
  files['automation/state.json']=json.dumps(state,indent=2,sort_keys=True)+'\n'
  publish_report(head,files)
 logging.info('completed %s %s',head[:9],notes or 'no changes')
 return int(bool(state.get('papers')) or bool(state['errors']) or any(v.startswith('retry') for v in state['jobs'].values()))
if __name__=='__main__':
 os.environ.update(GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never')
 logging.basicConfig(handlers=[RotatingFileHandler(LOCAL/'worker.log',maxBytes=1000000,backupCount=4,encoding='utf8')],format='%(asctime)s %(levelname)s %(message)s',level=logging.INFO)
 with open(LOCAL/'run.lock','a+b') as lock:
  try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
  except OSError:sys.exit(0)
  try:
   cfg=json.loads((LOCAL/'config.json').read_text(encoding='utf-8-sig'))
   sys.exit(run())
  except Exception:
   logging.exception('failed; retry next interval')
   sys.exit(1)
