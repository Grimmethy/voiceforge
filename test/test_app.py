import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "server"))
import app as forge


class StubTests(unittest.TestCase):
    def setUp(self):
        self.c = forge.app.test_client()

    def test_health(self):
        r = self.c.get("/api/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["app"], "voiceforge")

    def test_config_lists_planned_contract(self):
        j = self.c.get("/api/voiceforge/config").get_json()
        self.assertTrue(j["stub"])
        self.assertGreaterEqual(len(j["routes"]), 1)

    def test_backlog_parsed(self):
        sections = {s["section"]: s["items"] for s in self.c.get("/api/backlog").get_json()}
        self.assertTrue(sections["Next build"])
        self.assertTrue(all(i["done"] for i in sections["Done"]))

    def test_planned_routes_return_501_not_html(self):
        for rule in forge.app.url_map.iter_rules():
            if rule.rule.startswith("/api/") and rule.endpoint.startswith("r"):
                path = rule.rule.replace("<job_id>", "x")
                method = "POST" if "POST" in rule.methods else "GET"
                r = self.c.open(path, method=method)
                self.assertEqual(r.status_code, 501, path)
                self.assertEqual(r.get_json()["error"], "not built yet")

    def test_unknown_api_is_404_json(self):
        r = self.c.get("/api/nope")
        self.assertEqual(r.status_code, 404)

    def test_index_served(self):
        self.assertEqual(self.c.get("/").status_code, 200)


if __name__ == "__main__":
    unittest.main()
