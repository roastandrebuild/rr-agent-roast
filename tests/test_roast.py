import sys
import unittest
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'skills/rr-site-roast/scripts'))
from audit_html import audit, CHECKS
from score_report import score, EXPECTED

class AuditTests(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def write(self,name,html): (self.root/name).write_text(html,encoding='utf-8')
    def test_missing_and_advisory(self):
        self.write('a.html','<html><body><img src="x"><button></button><script>fake text</script></body></html>')
        r=audit(self.root); c={x['id']:x for x in r['pages'][0]['checks']}
        self.assertEqual(len(c),18);self.assertEqual(c['SEO-01']['status'],'fail');self.assertEqual(c['A11Y-02']['status'],'fail');self.assertEqual(c['A11Y-04']['status'],'review');self.assertEqual(c['AGENT-03']['status'],'review')
    def test_duplicate_titles(self):
        for n in ['a.html','b.html']:self.write(n,'<html><head><title>Example</title></head><body><h1>Hello</h1></body></html>')
        r=audit(self.root);self.assertEqual(sum(x['id']=='SEO-06' for x in r['findings']),2)
    def test_jsonld_and_label(self):
        self.write('a.html','<html><head><script type="application/ld+json">{bad}</script></head><body><label>Email <input name="email"></label><a href="/home"><img alt="Home"></a></body></html>')
        c={x['id']:x for x in audit(self.root)['pages'][0]['checks']};self.assertEqual(c['SEO-05']['status'],'fail');self.assertEqual(c['A11Y-03']['status'],'pass');self.assertEqual(c['A11Y-05']['status'],'pass')
    def test_no_html(self): self.assertIsNone(audit(self.root)['summary']['verified_pass_rate'])
    def test_limit(self):
        for n in ['a.html','b.html']:self.write(n,'<html></html>')
        self.assertTrue(audit(self.root,1)['truncated'])
    def test_symlink(self):
        self.write('a.html','<html></html>'); (self.root/'b.html').symlink_to(self.root/'a.html');self.assertEqual(audit(self.root)['pages_checked'],1)
    def test_large_file(self): self.write('a.html','x'*1000001);self.assertEqual(audit(self.root)['pages_checked'],0)
    def test_no_raw_content(self):
        self.write('a.html','<title>PRIVATE_PLACEHOLDER</title>');self.assertNotIn('PRIVATE_PLACEHOLDER',str(audit(self.root)))
    def test_line_evidence(self):
        self.write('a.html','<html>\n<body>\n<img src="x">\n</body></html>');self.assertEqual(next(x['lines'] for x in audit(self.root)['findings'] if x['id']=='A11Y-02'),[3])
    def test_invalid_path(self):
        with self.assertRaises(ValueError):audit(self.root/'missing')

class ScoreTests(unittest.TestCase):
    def report(self,state='pass',observed=True):return {'rubric_version':'1.0','primary_journey_observed':observed,'criteria':[{'id':i,'state':state,'evidence':'fictional test'} for i in sorted(EXPECTED)]}
    def test_all_pass(self): self.assertEqual(score(self.report())['overall']['quality'],100)
    def test_all_unknown(self): self.assertIsNone(score(self.report('unknown'))['overall']['quality'])
    def test_no_observed_journey(self): self.assertTrue(score(self.report(observed=False))['quality_withheld'])
    def test_duplicate_criterion(self):
        r=self.report();r['criteria'][0]=r['criteria'][1]
        with self.assertRaises(ValueError):score(r)
    def test_partial(self):self.assertEqual(score(self.report('partial'))['overall']['quality'],50)
    def test_low_coverage(self):
        r=self.report('unknown');r['criteria'][0]['state']='pass';self.assertIsNone(score(r)['overall']['quality'])
    def test_not_applicable(self):
        r=self.report('not_applicable');self.assertIsNone(score(r)['overall']['coverage'])
if __name__=='__main__':unittest.main()
