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
