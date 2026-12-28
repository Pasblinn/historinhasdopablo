# SPDX-License-Identifier: MIT
"""Offline tests: no network and no API key needed.

Run with: python3 -m unittest discover scripts
"""
import contextlib
import csv
import io
import json
import os
import tempfile
import unittest
import urllib.error
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import coletar

NOW = datetime(2026, 1, 20, 12, 0, tzinfo=timezone.utc)
ONE = "UC" + "a" * 22
TWO = "UC" + "b" * 22


def video(video_id, duration="PT50S", title="Title", live="none", **stats):
    return {"id": video_id, "contentDetails": {"duration": duration}, "statistics": stats,
            "snippet": {"title": title, "publishedAt": "2026-01-18T12:00:00Z", "liveBroadcastContent": live}}


def fake_api(channels=(ONE,), items=None, videos=(), broken=()):
    items = [("v1", "2026-01-18T12:00:00Z")] if items is None else items

    def get(resource, params):
        if resource == "channels":
            return {"items": [{"id": c, "contentDetails": {"relatedPlaylists": {"uploads": "UU" + c[2:]}}}
                              for c in channels]}
        if resource == "playlistItems":
            if params["playlistId"] in broken:
                raise coletar.ApiError("playlistItems: not found", fatal=False)
            return {"items": [{"contentDetails": {"videoId": v, **({"videoPublishedAt": d} if d else {})}}
                              for v, d in items]}
        wanted = params["id"].split(",")
        return {"items": [v for v in videos if v["id"] in wanted]}

    return get


def http_error(code, body):
    return urllib.error.HTTPError("https://example.invalid", code, "error", {}, io.BytesIO(json.dumps(body).encode()))


class Parsing(unittest.TestCase):
    def test_duration(self):
        for text, seconds in {"PT53S": 53, "PT1M39S": 99, "PT1H": 3600, "P1DT1S": 86401, "P0D": 0, "": 0, None: 0}.items():
            self.assertEqual(coletar.parse_duration(text), seconds, text)

    def test_formula_like_titles_are_neutralized(self):
        self.assertEqual(coletar.safe_cell("=1+1"), "'=1+1")
        self.assertEqual(coletar.safe_cell("Normal title"), "Normal title")


class Channels(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "list.csv"
            path.write_text(text, encoding="utf-8")
            return coletar.read_channels(path)

    def test_valid_list(self):
        self.assertEqual(self.read(f"channel_id,language\n{ONE},pt\n{TWO},en\n"), {ONE: "pt", TWO: "en"})

    def test_rejects_bad_empty_and_repeated(self):
        for text in ("channel_id,language\n../../etc,pt\n", "channel_id,language\n",
                     f"channel_id,language\n{ONE},pt\n{ONE},pt\n"):
            with self.assertRaises(ValueError):
                self.read(text)


class Collect(unittest.TestCase):
    def run_collect(self, channels, get):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        failed = coletar.collect(channels, folder.name, 14, 180, NOW, get, log=lambda text: None)
        return failed, Path(folder.name)

    def rows(self, out, channel):
        (file,) = (out / channel).glob("*.csv")
        with open(file, newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    def test_saves_values_as_returned(self):
        get = fake_api(videos=[video("v1", viewCount="1000", likeCount="20", commentCount="3")])
        failed, out = self.run_collect({ONE: "pt"}, get)
        (row,) = self.rows(out, ONE)
        self.assertEqual(failed, [])
        self.assertEqual((row["views"], row["likes"], row["comments"], row["duration_seconds"]), ("1000", "20", "3", "50"))

    def test_hidden_numbers_stay_empty(self):
        _, out = self.run_collect({ONE: "pt"}, fake_api(videos=[video("v1")]))
        self.assertEqual(self.rows(out, ONE)[0]["likes"], "")

    def test_skips_old_private_long_and_live_videos(self):
        items = [("ok", "2026-01-18T12:00:00Z"), ("old", "2025-12-01T12:00:00Z"), ("private", None),
                 ("long", "2026-01-18T12:00:00Z"), ("live", "2026-01-18T12:00:00Z")]
        videos = [video("ok"), video("old"), video("private"), video("long", "PT3M1S"), video("live", live="live")]
        _, out = self.run_collect({ONE: "pt"}, fake_api(items=items, videos=videos))
        self.assertEqual([row["video_id"] for row in self.rows(out, ONE)], ["ok"])

    def test_channel_without_recent_videos_saves_an_empty_reading(self):
        failed, out = self.run_collect({ONE: "pt"}, fake_api(items=[]))
        self.assertEqual((failed, self.rows(out, ONE)), ([], []))

    def test_missing_and_broken_channels_do_not_stop_the_others(self):
        get = fake_api(channels=(ONE, TWO), videos=[video("v1")], broken=("UU" + ONE[2:],))
        missing = "UC" + "c" * 22
        failed, out = self.run_collect({ONE: "pt", missing: "pt", TWO: "en"}, get)
        self.assertEqual(failed, [ONE, missing])
        self.assertEqual(len(self.rows(out, TWO)), 1)


class Paging(unittest.TestCase):
    def test_follows_pages_until_a_full_page_is_old(self):
        pages = {None: ("2026-01-19T00:00:00Z", "p2"), "p2": ("2026-01-15T00:00:00Z", "p3"),
                 "p3": ("2025-11-01T00:00:00Z", "p4")}
        seen = []

        def get(resource, params):
            token = params.get("pageToken")
            seen.append(token)
            date, following = pages[token]
            return {"items": [{"contentDetails": {"videoId": f"v-{token}", "videoPublishedAt": date}}],
                    "nextPageToken": following}

        ids = coletar.recent_video_ids("UUx", NOW - timedelta(days=14), get)
        self.assertEqual((ids, seen), (["v-None", "v-p2"], [None, "p2", "p3"]))


class Requests(unittest.TestCase):
    def test_key_is_sent_only_in_the_header(self):
        opener = mock.Mock(return_value=contextlib.nullcontext(io.BytesIO(b'{"items": []}')))
        coletar.call("videos", {"id": "v1"}, "secret-value", opener=opener)
        request = opener.call_args.args[0]
        self.assertNotIn("secret-value", request.full_url)
        self.assertEqual(request.get_header("X-goog-api-key"), "secret-value")

    def test_refusal_is_fatal_and_hides_the_key(self):
        body = {"error": {"message": "quota exceeded"}}
        opener = mock.Mock(side_effect=http_error(403, body))
        with self.assertRaises(coletar.ApiError) as caught:
            coletar.call("videos", {"id": "v1"}, "secret-value", opener=opener)
        self.assertTrue(caught.exception.fatal)
        self.assertIn("quota exceeded", str(caught.exception))
        self.assertNotIn("secret-value", str(caught.exception))
        self.assertEqual(opener.call_count, 1)

    def test_not_found_is_not_fatal(self):
        opener = mock.Mock(side_effect=http_error(404, {"error": {"message": "gone"}}))
        with self.assertRaises(coletar.ApiError) as caught:
            coletar.call("playlistItems", {}, "k", opener=opener)
        self.assertFalse(caught.exception.fatal)

    def test_server_error_is_retried(self):
        opener = mock.Mock(side_effect=[http_error(503, {}), contextlib.nullcontext(io.BytesIO(b'{"ok": 1}'))])
        self.assertEqual(coletar.call("videos", {}, "k", opener=opener, sleep=lambda s: None), {"ok": 1})


class Retention(unittest.TestCase):
    def test_only_own_files_past_the_limit_expire(self):
        with tempfile.TemporaryDirectory() as folder:
            channel = Path(folder) / ONE
            channel.mkdir()
            other = Path(folder) / "UC-my-notes"
            other.mkdir()
            old, limit = NOW - timedelta(days=31), NOW - timedelta(days=30)
            for path in (channel / f"{old.strftime(coletar.STAMP)}.csv", channel / f"{limit.strftime(coletar.STAMP)}.csv",
                         channel / "notes.csv", other / f"{old.strftime(coletar.STAMP)}.csv"):
                path.write_text("x")
            self.assertEqual(coletar.expired_files(folder, NOW), [channel / f"{old.strftime(coletar.STAMP)}.csv"])


class CommandLine(unittest.TestCase):
    def main(self, *extra, key=""):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "list.csv"
            path.write_text(f"channel_id,language\n{ONE},pt\n", encoding="utf-8")
            errors = io.StringIO()
            with mock.patch.dict(os.environ, {"YOUTUBE_API_KEY": key}), contextlib.redirect_stderr(errors), \
                    contextlib.redirect_stdout(io.StringIO()):
                code = coletar.main(["--channels", str(path), "--out", str(Path(folder) / "out"), *extra])
            return code, errors.getvalue()

    def test_missing_key(self):
        code, errors = self.main()
        self.assertEqual(code, 2)
        self.assertIn("YOUTUBE_API_KEY", errors)

    def test_dry_run_needs_no_key(self):
        self.assertEqual(self.main("--dry-run")[0], 0)

    def test_example_list_is_readable(self):
        example = Path(__file__).with_name("canais.exemplo.csv")
        self.assertEqual(set(coletar.read_channels(example).values()), {"pt", "en"})


if __name__ == "__main__":
    unittest.main()
