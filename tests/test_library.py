import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "server"))
import library  # noqa: E402

VALID = {"mood": "upbeat", "tempo_bpm": "120", "genre": "pop", "length_s": "30",
         "license": "CC0", "source": "freesound"}


def write_sidecar(directory, stem, fields, media=True):
    with open(os.path.join(directory, stem + ".yaml"), "w", encoding="utf-8") as handle:
        for key, value in fields.items():
            handle.write("%s: %s\n" % (key, value))
    if media:
        with open(os.path.join(directory, stem + ".mp3"), "wb") as handle:
            handle.write(b"")


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.music = os.path.join(self.tmp, "music")
        self.sfx = os.path.join(self.tmp, "sfx")
        os.makedirs(self.music)
        os.makedirs(self.sfx)
        patcher = mock.patch("socket.socket", side_effect=AssertionError("network blocked in tests"))
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_valid_sidecar_is_indexed(self):
        write_sidecar(self.music, "track1", VALID)
        assets, exclusions = library.index_library(self.music, self.sfx)
        self.assertEqual(len(assets), 1)
        asset = assets[0]
        self.assertTrue(asset["media"].endswith("track1.mp3"))
        for field in library.REQUIRED_FIELDS:
            self.assertIn(field, asset)
        self.assertEqual(asset["license"], "CC0")
        self.assertEqual(exclusions, [])

    def test_missing_field_is_excluded_with_reason(self):
        for field in library.REQUIRED_FIELDS:
            fields = {k: v for k, v in VALID.items() if k != field}
            write_sidecar(self.music, "no_" + field, fields)
        assets, exclusions = library.index_library(self.music, self.sfx)
        self.assertEqual(assets, [])
        self.assertEqual(len(exclusions), len(library.REQUIRED_FIELDS))
        for field in library.REQUIRED_FIELDS:
            self.assertTrue(any(field in e["reason"] for e in exclusions), field)

    def test_non_cleared_licence_is_excluded_from_query(self):
        write_sidecar(self.music, "bylicence", dict(VALID, license="CC-BY-4.0"))
        write_sidecar(self.music, "emptylicence", dict(VALID, license=""))
        self.assertEqual(library.query_cleared(self.music, self.sfx), [])

    def test_cc0_asset_is_returned_by_query(self):
        write_sidecar(self.music, "cc0track", VALID)
        write_sidecar(self.sfx, "adcleared", dict(VALID, license="ad-cleared"))
        write_sidecar(self.sfx, "bylicence", dict(VALID, license="CC-BY-4.0"))
        stems = {a["stem"] for a in library.query_cleared(self.music, self.sfx)}
        self.assertEqual(stems, {"cc0track", "adcleared"})

    def test_missing_library_dirs_are_empty(self):
        missing = os.path.join(self.tmp, "nope")
        self.assertEqual(library.index_library(missing, missing), ([], []))


if __name__ == "__main__":
    unittest.main()
