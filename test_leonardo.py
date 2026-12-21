import unittest,sqlite3,datetime,json
from unittest.mock import patch
import discovery as d,release as r

class Pipeline(unittest.TestCase):
 def test_feed_recovery(self):
  now=datetime.datetime.now().astimezone()
  state=dict(feeds={},seen=[])
  def loader(name):
   if name=='MIT':return []
   return [('Same paper','https://arxiv.org/abs/1234.56789v1',now),('stale','https://example.com/old',now-d.timedelta(days=8)),('future','https://example.com/next',now+d.timedelta(days=1))]
  res,err=d.collect(state,now,loader)
  self.assertEqual((len(res),err),(1,['MIT']))
  seen=[]
  def replay(name):
   seen.append(name)
   return [('Changed title','https://arxiv.org/abs/1234.56789v2',now)]
  self.assertEqual(d.collect(state,now,replay),([],[]))
  self.assertEqual(seen,['MIT'])
  self.assertEqual(d.collect(state,now,loader),([],[]))
 def test_dispatch(self):
  db=sqlite3.connect(':memory:')
  m={'posts':{'x':{'files':[],'copy':'fictional fixture'}},'story':'test'}
  account='fixture'
  token=r.digest(json.dumps([m,'x',account],sort_keys=True).encode())
  ok=dict(version=token,owner=True,rights=True,preview=True,account=account)
  for field in ('owner','rights','preview','version','account'):
   with self.assertRaises(PermissionError):r.reserve(db,m,'x',account,{**ok,field:False})
  self.assertEqual(r.reserve(db,m,'x',account,ok),token)
  with self.assertRaises(sqlite3.IntegrityError):r.reserve(db,m,'x',account,ok)
  with self.assertRaises(ValueError):r.receipt(db,token,'https://example.org/')
  r.receipt(db,token,'https://x.com/fixture/status/000')
  with self.assertRaises(ValueError):r.receipt(db,token,'https://x.com/fixture/status/001')
  m['posts']['x']['copy']='changed'
  with self.assertRaises(PermissionError):r.reserve(db,m,'x',account,ok)
 def test_version(self):
  self.assertEqual(r.manifest(),json.loads(r.Path('MANIFEST.json').read_text(encoding='utf8')))
 def test_feed_dates(self):
  self.assertEqual(d.canonical('https://arxiv.org/abs/2412.01234v4?utm_source=mail'),'https://arxiv.org/abs/2412.01234')
  self.assertEqual(d.canonical('javascript:bad'),'')
if __name__=='__main__':unittest.main()
