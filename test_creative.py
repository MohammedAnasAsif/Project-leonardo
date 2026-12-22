import unittest,json,tempfile,copy,sqlite3
from pathlib import Path
import creative,edition_gate,release
class Creative(unittest.TestCase):
 def test_route(self):
  self.assertTrue(creative.job_for('Redesign both METR and AuroRUA carousels'))
  self.assertIsNone(creative.job_for('Publish an unapproved carousel'))
 def test_validation(self):
  brief=json.loads(Path('briefs/brief-commerce-v1.json').read_text())
  creative.edition(brief)
  for bad in ({'slides':[]},{'photos':'../../private'},{'command':'shell'},{'issue':'a/'}):
   with self.assertRaises(ValueError):creative.edition({**brief,**bad})
 def test_gate(self):
  db=sqlite3.connect(':memory:')
  for name in json.loads(Path('EDITION-3.json').read_text(encoding='utf8')):
   m,d,a,t=edition_gate.prepare(Path('.local/edition3'),name)
   with self.assertRaises(PermissionError):release.reserve(db,m,d,a,{})
 def test_zip(self):
  import zipfile
  base=Path('.local/edition3')
  for name,rows in json.loads((base/'hashes.json').read_text()).items():
   with zipfile.ZipFile(base/(name+'.zip')) as z:
    self.assertEqual(len(z.namelist()),7)
    for path,sha in rows.items():self.assertEqual(release.digest(z.read(path)),sha)
if __name__=='__main__':unittest.main()

class Recovery(unittest.TestCase):
 def test_inputs(self):
  label='brief-commerce-v2'
  src=Path('briefs/'+label+'.json').read_text()
  a=creative.fingerprint(label,lambda _:src)
  self.assertEqual(a,creative.fingerprint(label,lambda _:src))
  self.assertNotEqual(a,creative.fingerprint(label,lambda _:src.replace('AI shopping','Online shopping')))
 def test_partial(self):
  import tempfile
  from unittest.mock import patch
  with tempfile.TemporaryDirectory(dir='.local') as d,patch.object(creative.s,'L',Path(d)):
   folder=Path(d)/'builds/job-art-test'
   folder.mkdir(parents=True)
   for name in ['metr.zip','metr.jpg','auro.jpg']:(folder/name).write_bytes(b'a')
   with self.assertRaises(FileNotFoundError):creative.artifacts('art-test')
   p=folder/'auro.zip'
   p.write_bytes(b'b')
   record=creative.artifacts('art-test')
   self.assertTrue(creative.intact('art-test',record))
   p.unlink()
   self.assertFalse(creative.intact('art-test',record))
   p.write_bytes(b'c')
   self.assertFalse(creative.intact('art-test',record))
 def test_old_approval(self):
  m,d,a,t=edition_gate.prepare(Path('.local/edition3'),'metr-linkedin')
  m['media']['revised']='changed'
  with self.assertRaises(PermissionError):
   release.reserve(sqlite3.connect(':memory:'),m,d,a,dict(version=t,account=a,owner=True,rights=True,preview=True))
