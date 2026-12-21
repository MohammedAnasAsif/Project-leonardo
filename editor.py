"""Offline routing only. Outputs cannot authorize actions or supply research claims."""
import json, urllib.request, re
from pathlib import Path
def classify(text):
 labels=['research','production','review','distribution']
 payload={'model':'qwen2.5:1.5b','stream':False,'prompt':'Classify the editorial request as research, production, review or distribution. Return one word only. Request: '+text[:600],'options':{'temperature':0,'num_predict':8,'num_ctx':2048}}
 opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
 req=urllib.request.Request('http://127.0.0.1:11434/api/generate',json.dumps(payload).encode(),{'Content-Type':'application/json'})
 with opener.open(req,timeout=45) as r:answer=json.load(r)['response'].strip().lower().strip('.')
 return answer if answer in labels else 'review'
def index_paper(url,root):
 import pypdf
 match=re.fullmatch(r'https://arxiv.org/abs/(\d{4}\.\d{4,5})',url)
 if not match:raise ValueError('Non-arXiv identifier')
 code=match[1]
 folder=root/'papers';folder.mkdir(exist_ok=True)
 src=folder/(code+'.pdf')
 if not src.exists():
  import time
  time.sleep(4)
  with urllib.request.urlopen('https://arxiv.org/pdf/'+code,timeout=40) as res:
   data=res.read(25000001)
   if not data.startswith(b'%PDF') or len(data)>25000000:raise ValueError('Invalid or oversized PDF')
  src.write_bytes(data)
 pages=[p.extract_text() or '' for p in pypdf.PdfReader(src).pages]
 if not pages or not all(p.strip() for p in pages):raise ValueError('Page needs manual inspection')
 (folder/(code+'.txt')).write_text('\n\n'.join(f'PAGE {i}\n{p}' for i,p in enumerate(pages,1)),encoding='utf8')
 topics={'methods':'method|protocol|dataset|sample','comparison':'baseline|control|benchmark','uncertainty':'confidence|variance|standard deviation','limits':'limitation|caveat|threats to validity','supplement':'appendix|supplement'}
 index={k:[i for i,p in enumerate(pages,1) if re.search(v,p,re.I)] for k,v in topics.items()}
 (folder/(code+'.json')).write_text(json.dumps(index),encoding='utf8')
 return len(pages)
