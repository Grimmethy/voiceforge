import os
import shutil
import sys
import tempfile
import unittest
import urllib.error
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "server"))
import app as voiceforge  # noqa: E402
import kokoro_client  # noqa: E402

LINES = [{"id": "line_one", "text": "Hello there."}, {"id": "line_two", "text": "Buy now."}]


def fake_audio(text):
    return ("AUDIO:" + text).encode("utf-8")


class VoRouteTests(unittest.TestCase):
    def setUp(self):
        self.out = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.out, True)
        self.vo_dir = os.path.join(self.out, "vo")
        patcher = mock.patch.object(voiceforge, "VO_OUTPUT_DIR", self.vo_dir)
        patcher.start()
        self.addCleanup(patcher.stop)
        patcher = mock.patch("socket.socket", side_effect=AssertionError("network blocked in tests"))
        patcher.start()
        self.addCleanup(patcher.stop)
        voiceforge.app.config["TESTING"] = True
        self.client = voiceforge.app.test_client()

    def post(self, lines):
        return self.client.post("/api/vo", json={"lines": lines})

    def test_successful_batch_writes_one_file_per_line(self):
        with mock.patch("kokoro_client.synthesize", side_effect=fake_audio):
            resp = self.post(LINES)
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual([r["status"] for r in data["lines"]], ["ok", "ok"])
        self.assertEqual(sorted(os.listdir(self.vo_dir)), ["line_one.wav", "line_two.wav"])
        with open(os.path.join(self.vo_dir, "line_one.wav"), "rb") as handle:
            self.assertEqual(handle.read(), fake_audio("Hello there."))

    def test_unreachable_sidecar_returns_503_and_writes_nothing(self):
        with mock.patch("kokoro_client.synthesize",
                        side_effect=kokoro_client.KokoroUnreachable("connection refused")):
            resp = self.post(LINES)
        self.assertEqual(resp.status_code, 503)
        self.assertIn("error", resp.get_json())
        self.assertFalse(os.path.exists(self.vo_dir))

    def test_single_line_failure_is_marked_and_others_written(self):
        def flaky(text):
            if text == "Buy now.":
                raise kokoro_client.KokoroLineError("sidecar rejected line: HTTP 422")
            return fake_audio(text)

        with mock.patch("kokoro_client.synthesize", side_effect=flaky):
            resp = self.post(LINES)
        self.assertEqual(resp.status_code, 200)
        by_id = {r["id"]: r for r in resp.get_json()["lines"]}
        self.assertEqual(by_id["line_two"]["status"], "failed")
        self.assertEqual(by_id["line_one"]["status"], "ok")
        self.assertEqual(os.listdir(self.vo_dir), ["line_one.wav"])

    def test_route_no_longer_returns_501(self):
        with mock.patch("kokoro_client.synthesize", side_effect=fake_audio):
            resp = self.post(LINES)
        self.assertNotEqual(resp.status_code, 501)

    def test_path_escaping_id_is_rejected_and_writes_nothing(self):
        with mock.patch("kokoro_client.synthesize", side_effect=fake_audio) as synth:
            resp = self.post([{"id": "../escape", "text": "x"}])
        self.assertEqual(resp.status_code, 400)
        synth.assert_not_called()
        self.assertFalse(os.path.exists(self.vo_dir))

    def test_malformed_json_returns_400_with_custom_error(self):
        """Kills mutant line-127: silent=True -> silent=False.

        With silent=True the handler sees None and returns our custom 400
        carrying "body must be". With silent=False Flask raises BadRequest
        itself and returns its own error payload -- no "body must be".
        """
        resp = self.client.post(
            "/api/vo",
            data="{invalid json",
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("body must be", resp.data.decode("utf-8"))

    def test_non_object_body_is_rejected(self):
        """Kills mutant line-128: first `or` -> `and`.

        With the original `or`, a non-dict body is rejected before any
        attribute access. With `and`, the handler reaches
        `body.get("lines")` on a list, which raises AttributeError and
        turns into a 500 instead of our 400.
        """
        resp = self.client.post(
            "/api/vo", json=["not", "an", "object"]
        )
        self.assertEqual(resp.status_code, 400)

    def test_empty_text_line_is_rejected(self):
        """Kills mutant line-139: `or` -> `and`.

        An empty string is a valid str, so `not isinstance(text, str)` is
        False. The original `or` still catches it via `not text.strip()`.
        The `and` mutant requires both to be True and lets it through.
        """
        with mock.patch("kokoro_client.synthesize", side_effect=fake_audio):
            resp = self.post([{"id": "line_one", "text": ""}])
        self.assertEqual(resp.status_code, 400)

    def test_existing_output_dir_is_reused(self):
        """Kills mutant line-157: exist_ok=True -> exist_ok=False.

        Pre-create the output directory; the real code tolerates it with
        exist_ok=True. The mutant raises FileExistsError and the route
        falls back to a 500.
        """
        os.makedirs(self.vo_dir, exist_ok=True)
        with mock.patch("kokoro_client.synthesize", side_effect=fake_audio):
            resp = self.post(LINES)
        self.assertEqual(resp.status_code, 200)


class KokoroClientTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch("socket.socket", side_effect=AssertionError("network blocked in tests"))
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_refused_connection_raises_typed_error(self):
        with mock.patch("urllib.request.urlopen", side_effect=urllib.error.URLError("refused")):
            with self.assertRaises(kokoro_client.KokoroUnreachable):
                kokoro_client.synthesize("hi")

    def test_http_error_raises_line_error(self):
        err = urllib.error.HTTPError("http://sidecar", 422, "bad", None, None)
        with mock.patch("urllib.request.urlopen", side_effect=err):
            with self.assertRaises(kokoro_client.KokoroLineError):
                kokoro_client.synthesize("hi")


if __name__ == "__main__":
    unittest.main()
