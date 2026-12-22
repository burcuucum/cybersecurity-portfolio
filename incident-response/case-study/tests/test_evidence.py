import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import analyse_evidence as a
class EvidenceTests(unittest.TestCase):
    def test_packets(self):
        p=a.parse_pcap(a.fixture())
        self.assertEqual(len(p),5)
        self.assertIn('203.0.113.17',p[1]['detail'])
        self.assertEqual([x['detail'] for x in p[2:]],['SYN','SYN-ACK','ACK'])
    def test_truncation(self):
        with self.assertRaises(ValueError): a.parse_pcap(a.fixture()[:-1])
    def test_email(self):
        e=a.parse_email((a.ROOT/'data'/'suspicious-message.eml').read_bytes())
        self.assertIn('dmarc=fail',e['authentication_results'])
        self.assertEqual(len(e['attachments'][0]['sha256']),64)
        self.assertEqual(len(e['urls']),1)
if __name__=='__main__':unittest.main()
