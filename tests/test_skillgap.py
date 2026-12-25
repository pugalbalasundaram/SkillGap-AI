import json, threading, unittest, urllib.request
from http.server import ThreadingHTTPServer
from skillgap import analyze, normalize_skill, parse_skills, ROLES
from skillgap.server import Handler

class NormalizeTests(unittest.TestCase):
    def test_aliases(self):
        self.assertEqual(normalize_skill("ml"), "Machine Learning")
        self.assertEqual(normalize_skill(" sklearn "), "scikit-learn")
        self.assertEqual(normalize_skill("PYTHON"), "Python")
        self.assertIsNone(normalize_skill("underwater basket weaving"))
    def test_parse_dedupes_and_reports_unknown(self):
        known, unknown = parse_skills("Python, python, cobol, SQL")
        self.assertEqual(known, ["Python", "SQL"]); self.assertEqual(unknown, ["cobol"])

class AnalyzeTests(unittest.TestCase):
    def test_full_match_is_100(self):
        role = "Data Scientist"
        report = analyze(list(ROLES[role]["skills"]), role)
        self.assertEqual(report.match_percent, 100.0); self.assertEqual(report.gaps, [])
        self.assertEqual(report.estimated_weeks, 0)
    def test_no_skills_is_zero_with_roadmap(self):
        report = analyze([], "GenAI Engineer")
        self.assertEqual(report.match_percent, 0.0); self.assertTrue(report.roadmap)
        self.assertGreater(report.estimated_weeks, 0)
    def test_weighted_partial_match_and_gap_order(self):
        report = analyze("Python, SQL", "AI/ML Engineer")
        self.assertTrue(0 < report.match_percent < 50)
        priorities = [g.priority for g in report.gaps]
        self.assertEqual(priorities, sorted(priorities, reverse=True))
        self.assertNotIn("Python", [g.skill for g in report.gaps])
    def test_unknown_role_rejected(self):
        with self.assertRaises(ValueError): analyze("Python", "Wizard")
    def test_roadmap_phases_cover_all_gaps(self):
        report = analyze("Python", "Forward Deployed Engineer")
        in_roadmap = [s["skill"] for p in report.roadmap for s in p["skills"]]
        self.assertEqual(sorted(in_roadmap), sorted(g.skill for g in report.gaps))
        self.assertTrue(all(p["weeks"] > 0 for p in report.roadmap))
    def test_category_breakdown_bounds(self):
        report = analyze("Python, Docker", "Backend Developer")
        self.assertTrue(all(0 <= c["match_percent"] <= 100 for c in report.category_breakdown))

class ServerTests(unittest.TestCase):
    def test_roles_and_analyze_endpoints(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with urllib.request.urlopen(base + "/api/roles") as r: data = json.load(r)
            self.assertGreaterEqual(len(data["roles"]), 5); self.assertIn("Python", data["skills"])
            req = urllib.request.Request(base + "/api/analyze", method="POST",
                headers={"Content-Type": "application/json"},
                data=json.dumps({"role": "GenAI Engineer", "skills": ["Python", "RAG"]}).encode())
            with urllib.request.urlopen(req) as r: report = json.load(r)
            self.assertGreater(report["match_percent"], 0); self.assertTrue(report["roadmap"])
        finally:
            server.shutdown(); server.server_close()

if __name__ == "__main__": unittest.main()
