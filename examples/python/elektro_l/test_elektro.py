import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from elektro import BANDS, slot_url, verify


class TestArchive(unittest.TestCase):
    def fixture(self, path, broken=False, incomplete=False):
        base = 'H-000-GOMS3_-GOMS3_4_____'
        data = {f'HRIT/{base}-{b}_014W-{s:06d}___-202612061145-C_': b'fixture' for b in BANDS for s in range(1,7)}
        for marker in ['PRO______','EPI______']:
            data[f'HRIT/{base}-_________-{marker}-202612061145-__'] = b'fixture'
        files = [{'name':n,'bytes':len(d),'complete':True,'sha256':hashlib.sha256(d).hexdigest()} for n,d in data.items()]
        if broken: files[0]['sha256'] = '0'*64
        with zipfile.ZipFile(path,'w') as z:
            for n,d in data.items(): z.writestr(n,d)
            z.writestr('manifest.json',json.dumps({'slot':'20261206T1212','complete':not incomplete,'files':files}))
            z.writestr('calibration.json','{}'); z.writestr('projection.json','{}')

    def test_good_and_bad(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'test.zip'
            self.fixture(p); self.assertTrue(verify(p,'20261206T1212')['complete'])
            self.fixture(p,broken=True)
            with self.assertRaisesRegex(ValueError,'hash mismatch'): verify(p)
            self.fixture(p,incomplete=True)
            with self.assertRaisesRegex(ValueError,'incomplete'): verify(p)

    def test_slot(self):
        self.assertTrue(slot_url('20261206T1212').endswith('/20261206T1212'))
        for bad in ['../etc','20261232T1212']:
            with self.assertRaises(ValueError): slot_url(bad)


if __name__ == '__main__': unittest.main()
