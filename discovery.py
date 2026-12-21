"""Fetch metadata only. No feed content is executable."""
from datetime import datetime, timezone, timedelta
import email.utils, re, json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
import logging, time, hashlib, concurrent.futures
from pathlib import Path

SOURCES={
'arXiv':'https://export.arxiv.org/api/query?search_query=cat:cs.AI&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending',
'Nature Machine Intelligence':'https://www.nature.com/natmachintell.rss',
'MIT':'https://news.mit.edu/rss/topic/artificial-intelligence2',
'DeepMind':'https://deepmind.google/blog/rss.xml',
'Microsoft Research':'https://www.microsoft.com/en-us/research/feed/',
'OpenAI':'https://openai.com/news/rss.xml',
'MIT Technology Review':'https://www.technologyreview.com/topic/artificial-intelligence/feed',
'Reports':'https://api.crossref.org/works?filter=type:report&query.title=artificial%20intelligence&rows=10',
'Proceedings':'https://api.crossref.org/works?filter=type:proceedings-article&query.title=artificial%20intelligence&rows=5&sort=published&order=desc'}
def key(s):
 return hashlib.sha256(re.sub(r'\W','',s.casefold()).encode()).hexdigest()
def parse(name,body):
 if name in ('Proceedings','Reports'):
  for it in json.loads(body)['message']['items']:
   parts=it['published']['date-parts'][0]
   if len(parts)==3 and it.get('title'):
    yield it['title'][0],it['URL'],datetime(*parts,tzinfo=timezone.utc)
  return
 for el in ET.fromstring(body).iter():
  if el.tag.split('}')[-1] not in ('entry','item'):continue
  f={c.tag.split('}')[-1]:(c.text or '').strip() for c in el}
  link=f.get('id') or f.get('link')
  date=f.get('published') or f.get('pubDate') or f.get('date')
  if not (date and link and f.get('title')):continue
  try:stamp=datetime.fromisoformat(date)
  except ValueError:stamp=email.utils.parsedate_to_datetime(date)
  if not stamp.tzinfo:stamp=stamp.replace(tzinfo=timezone.utc)
  yield f['title'],link,stamp
def fetch(name):
 for attempt in range(2):
  try:
   url=SOURCES[name]
   if name in ('Proceedings','Reports'):
    today=datetime.now(timezone.utc).date()
    url=url.replace('&query',f',from-pub-date:{today-timedelta(days=7)},until-pub-date:{today}&query')
   req=urllib.request.Request(url,headers={'User-Agent':'LeonardoResearch/1.0 (daily metadata reader)'})
   with urllib.request.urlopen(req,timeout=20) as r:rows=list(parse(name,r.read(10000000)))
   if not rows:raise ValueError('no parseable rows')
   return rows
  except Exception as e:
   logging.warning('%s %s',name,e)
   if getattr(e,'code',0)==429:break
   if not attempt:time.sleep(5)
 return []
def canonical(url):
 u=urllib.parse.urlsplit(url)
 if u.scheme not in ('http','https') or not u.hostname:return ''
 path=u.path.rstrip('/')
 if u.hostname=='arxiv.org':path=re.sub(r'v\d+$','',path)
 return 'https://'+u.hostname+path
def collect(state,now,loader=fetch):
 day=now.date().isoformat()
 pending=[s for s in SOURCES if state['feeds'].get(s)!=day]
 result=[];failed=[]
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  for name,rows in zip(pending,pool.map(loader,pending)):
   if not rows:failed.append(name);continue
   state['feeds'][name]=day
   for title,url,stamp in rows:
    title=' '.join(title.split())[:320];url=canonical(url)
    age=now-stamp
    if not url or not timedelta(0)<=age<=timedelta(days=7):continue
    if name in ('OpenAI','Microsoft Research','MIT Technology Review') and not re.search(r'agent|research|model|report|artificial intelligence|AI\b|learning|reasoning|benchmark|robot|LLM',title,re.I):continue
    result.append((stamp,name,title,url))
 seen=set(state['seen']);fresh=[]
 for stamp,name,title,url in sorted(result,reverse=True):
  ids={key(title),key(url)}
  if not seen.intersection(ids):
   fresh.append(dict(source=name,title=title,url=url,published=stamp.isoformat(),priority='24h' if now-stamp<=timedelta(hours=24) else '7d'))
  seen.update(ids)
 state['seen']=sorted(seen)
 return fresh,failed
if __name__=='__main__':
 state=dict(feeds={},seen=[])
 rows,errors=collect(state,datetime.now().astimezone())
 Path('.local/sample.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
 print(state['feeds'],errors,len(rows))
 for r in rows[:6]:print(r['published'],r['title'][:75],r['url'])
