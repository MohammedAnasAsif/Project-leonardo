"""Per-destination release attestations. No network sending. Uses the existing duplicate ledger."""
from pathlib import Path
from release import digest, reserve, receipt
import json,sqlite3,sys
def prepare(root,name):
 entry=json.loads(Path('EDITION-3.json').read_text(encoding='utf8'))[name]
 dest=entry['destination']
 account=json.loads(Path('.local/destinations.json').read_text(encoding='utf-8-sig'))[dest]
 for path,h in entry['media'].items():
  p=(root/path).resolve()
  if not p.is_relative_to(root.resolve()) or digest(p.read_bytes())!=h:raise ValueError('media changed')
 m={'story':{'metr':'metr-2025','auro':'aurorua-2026'}[name.split('-')[0]],'media':entry['media'],'posts':{dest:{'copy':entry['copy'],'files':list(entry['media'])}}}
 token=digest(json.dumps([m,dest,account],sort_keys=True).encode())
 return m,dest,account,token
if __name__=='__main__':
 root=Path('.local/edition3')
 db=sqlite3.connect('.local/publications.db')
 action,name=sys.argv[1:3]
 if action=='receipt':
  receipt(db,name,sys.argv[3])
 elif action in ('check','reserve'):
  m,d,account,token=prepare(root,name)
  if action=='check':print(name,token)
  else:
   approval=json.loads((root/(name+'-approval.json')).read_text(encoding='utf8'))
   print(reserve(db,m,d,account,approval))
 else:raise ValueError(action)
