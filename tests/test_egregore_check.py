import sys,json,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent.parent/"tools"))
from egregore_check import check
class T(unittest.TestCase):
 def test_ok(self):
  with tempfile.TemporaryDirectory() as d:
   Path(d,"index.json").write_text(json.dumps({"specs":[{"code":"A-01","human_name":"Feature humana","spec":"a.md","state":"active"}]})); Path(d,"a.md").write_text("x")
   self.assertEqual(check(d),[])
 def test_sem_nome_humano(self):
  with tempfile.TemporaryDirectory() as d:
   Path(d,"index.json").write_text(json.dumps({"specs":[{"code":"A-01","spec":"a.md","state":"active"}]})); Path(d,"a.md").write_text("x")
   self.assertTrue(check(d))
if __name__=="__main__": unittest.main()
