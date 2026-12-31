import json, tempfile, pathlib, unittest
from webhook_tester.core import sign, verify, make_record, load_records
class T(unittest.TestCase):
    def test_sign_verify(self):
        sig=sign(b'{"a":1}',"secret"); self.assertTrue(verify(b'{"a":1}',"secret",sig))
    def test_bad_sig(self): self.assertFalse(verify(b"x","secret","sha256=deadbeef"))
    def test_record_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/"w.jsonl"; rec=make_record("POST","/hook",{"X-Test":"1"},b'{"ok":true}')
            p.write_text(json.dumps(rec)+"\n"); self.assertEqual(load_records(str(p))[0]["path"],"/hook")
if __name__=="__main__": unittest.main()
