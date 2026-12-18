import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from coop_governance.core import analyze, chart_svg, demo
from coop_governance.server import make_server
from coop_governance.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class TestCore(unittest.TestCase):
    def test_demo(self):
        s = demo()
        self.assertEqual(s["headline"], "approved")
        self.assertEqual(s["kpi_values"], ["84/120", "60", "80.3", "110"])
        self.assertTrue(s["quorum_met"] and s["approved"])
        self.assertEqual(len(s["rows"]), 4)
    def test_no_quorum(self):
        s = analyze({"members_total": 100, "present": 30, "votes_for": 20, "votes_against": 5, "abstentions": 5})
        self.assertEqual(s["headline"], "no quorum")
        self.assertTrue(s["warnings"])
    def test_validation(self):
        with self.assertRaises(ValueError):
            analyze({"members_total": 0, "present": 0})
        with self.assertRaises(ValueError):
            analyze({"members_total": 10, "present": 11})
    def test_votes_exceed_present(self):
        s = analyze({"members_total": 100, "present": 60, "votes_for": 50, "votes_against": 20, "abstentions": 0})
        self.assertTrue(any("exceed" in w for w in s["warnings"]))
    def test_grafico_deterministic(self):
        self.assertEqual(chart_svg(demo()), chart_svg(demo()))
        self.assertIn("#a3e635", chart_svg(demo()))
class TestI18n(unittest.TestCase):
    def test_page_trilingual(self):
        i18n = PAGE.split("const I18N=", 1)[1].split(";\nlet lang", 1)[0]
        for key in ['title', 'subtitle', 'hero', 'indicators', 'k1', 'k2', 'k3', 'k4', 'list', 'try', 'tryhint', 'analyze', 'score', 'limits', 'ok', 'err', 'local']:
            self.assertEqual(i18n.count('"' + key + '":'), 3, key)
        for frag in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', 'localStorage.getItem("ara1558-lang")']:
            self.assertIn(frag, PAGE)
    def test_readmes_link(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for frag in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png", "assets/grafico.svg"]:
                self.assertIn(frag, txt, f + " " + frag)
class TestServer(unittest.TestCase):
    def test_health_demo_post_page(self):
        server = make_server(0)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True); t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1558", "porta": 15580})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["headline"], "approved")
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/assembly",
                data=json.dumps({"members_total": 10, "present": 8, "votes_for": 6, "votes_against": 1, "abstentions": 1}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["headline"], "approved")
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
                self.assertIn("data-lang", r.read().decode())
        finally:
            server.shutdown()
if __name__ == "__main__":
    unittest.main()
