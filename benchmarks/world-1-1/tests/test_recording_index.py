"""Check the links between the published World 1-1 recording indexes."""
from collections import Counter
import csv
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
import unittest


BENCHMARK = Path(__file__).resolve().parents[1]
DIGEST = "original_mp4_sha256"


def read_index(name):
    with (BENCHMARK / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


class RecordingIndexTest(unittest.TestCase):
    def setUp(self):
        self.runs = read_index("runs.csv")
        self.collection = read_index("recording-collection.csv")

    def test_every_run_has_one_matching_original_recording(self):
        for rows in (self.runs, self.collection):
            for row in rows:
                self.assertRegex(row[DIGEST], r"\A[0-9a-f]{64}\Z")
        runs = Counter(row[DIGEST] for row in self.runs)
        originals = Counter(row[DIGEST] for row in self.collection)
        self.assertEqual(runs, originals)
        self.assertTrue(runs)
        for digest, count in runs.items():
            self.assertEqual(count, 1, f"Recording is shared by multiple runs: {digest}")

    def test_public_video_links_match_release_checksums(self):
        checksums = {}
        for line in (BENCHMARK / "recordings.sha256").read_text(encoding="utf-8").splitlines():
            digest, filename = line.split("  ", 1)
            self.assertNotIn(filename, checksums)
            checksums[filename] = digest

        linked = {}
        release = "/Coolnextai/RSIGames-Play/releases/download/media-v2/"
        for row in self.runs:
            if not row["published_video_url"]:
                continue
            url = urlsplit(row["published_video_url"])
            self.assertEqual((url.scheme, url.netloc), ("https", "github.com"))
            self.assertTrue(url.path.startswith(release), url.path)
            filename = unquote(PurePosixPath(url.path).name)
            self.assertNotIn(filename, linked)
            linked[filename] = row[DIGEST]
        self.assertTrue(linked)
        self.assertEqual(linked, checksums)


if __name__ == "__main__":
    unittest.main()
