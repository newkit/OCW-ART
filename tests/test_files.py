"""Unit tests of publishing to the deploy server (ocwart/files.py, ART-PROJECT
§6.4): the folders and URLs, the publish plan and MANIFEST.tsv (only what
passed the privacy check), the site's pages for the server (videos, journal,
full-size links, nothing from other sites), the README's new links, the
journal's Markdown, and the call of OCW's art-sync. Fixture archives in a
temporary directory; no network, no ffmpeg, no server.

    /usr/bin/python3 -m unittest discover -s tests -p 'test_*.py'   (make test)
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from ocwart import core, files, gallery, mdhtml, publish, readme  # noqa: E402
from test_gallery import FakeEncoder, GalleryFixture  # noqa: E402

D1, D2, D3 = "2026-10-01", "2026-10-02", "2026-10-03"
FILES = "https://files.example.test:8443/art/"
SITE = "https://art.example.test:8443/"
SERVER = {"OCW_ART_PUBLISH_TARGET": "server", "OCW_ART_FILES_URL": FILES, "OCW_ART_SITE_URL": SITE,
          "OCW_ART_DEPLOY_MACHINE": "pub"}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


class UrlTest(unittest.TestCase):
    def test_folders_and_urls(self):
        with mock.patch.dict(os.environ, SERVER):
            self.assertEqual(files.area_of("ocw-build-history-2026-10-01.zip"), "days")
            self.assertEqual(files.area_of("ocw-build-history-2026-10-01-videos.zip"), "days")
            self.assertEqual(files.area_of("index.md"), "days")
            self.assertEqual(files.area_of("ocw-diary-day-01-2026-10-01.mp4"), "videos")
            self.assertEqual(files.area_of("ocw-build-diary.mp4"), "videos")
            self.assertEqual(files.area_of("gallery-2026-10-01.zip"), "gallery")
            self.assertEqual(files.area_of("2026-10-01/090000-a b.png"), "media")
            self.assertEqual(files.url("2026-10-01/090000-a b.png"), FILES + "media/2026-10-01/090000-a%20b.png")
            self.assertEqual(files.url("ocw-build-diary.mp4"), FILES + "videos/ocw-build-diary.mp4")
            self.assertEqual(files.folder_url("media", D1), FILES + f"media/{D1}/")
            self.assertEqual(gallery.site_url(), SITE)
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "github"}):
            self.assertTrue(files.url("ocw-build-diary.mp4").startswith(
                "https://github.com/newkit/OCW-ART/releases/download/build-history/"))
            self.assertEqual(gallery.site_url(), gallery.PAGES_URL)
        with mock.patch.dict(os.environ, {"OCW_ART_PUBLISH_TARGET": "ftp"}), self.assertRaises(SystemExit):
            files.target()

    def test_the_defaults_are_the_deploy_server(self):
        with mock.patch.dict(os.environ, {}, clear=False), mock.patch.object(files, "setting",
                                                                             lambda k, e, d: d):
            self.assertEqual(files.target(), "server")
            self.assertEqual(files.files_url(), "https://ocw-files.newk.it:44433/art/")
            self.assertEqual(files.site_url(), "https://ocw-art.newk.it:44433/")
            self.assertEqual(files.machine(), "ocw")

    def test_the_example_config_names_every_setting(self):
        text = (HERE.parent / "ocw-art.example.toml").read_text()
        for key in ("publish_target", "files_base_url", "site_base_url", "deploy_machine"):
            self.assertRegex(text, rf"(?m)^# {key} = ", key)


class StageTest(GalleryFixture):
    """Days 1 and 2 are published (in SHA256SUMS); day 3 (today) is not."""

    def setUp(self):
        super().setUp()
        self.envp = mock.patch.dict(os.environ, SERVER)
        self.envp.start()
        self.media(D1, "090000-first.png", "100000-clip.mp4", "110000-tone.wav")
        self.media(D2, "080000-second.jpg", "081000-withheld.png", "082000-buildhost.example.lan.png")
        self.media(D3, "070000-today.png")
        (self.hist / "withheld.txt").write_text(f"# why\n{D2}/081000-withheld.png  # a real name\n")
        (self.hist / "diary").mkdir()
        sums = {}
        for name, data, where in ((f"ocw-build-history-{D1}.zip", b"zip1", self.hist),
                                  (f"ocw-build-history-{D2}.zip", b"zip2", self.hist),
                                  (f"ocw-diary-day-01-{D1}.mp4", b"vid1", self.hist / "diary"),
                                  ("ocw-build-diary.mp4", b"diary", self.hist / "diary")):
            (where / name).write_bytes(data)
            sums[name] = sha(data)
        (self.hist / "SHA256SUMS").write_text("".join(f"{h}  {n}\n" for n, h in sorted(sums.items())))
        (self.hist / "index.md").write_text("# index\n")
        rel = self.hist / ".work" / "gallery" / "release"
        rel.mkdir(parents=True)
        (rel / f"gallery-{D1}.zip").write_bytes(b"g1")
        self.p_lfs = mock.patch.object(files, "lfs_oids", lambda: {f"{D1}/090000-first.png":
                                                                   sha(b"media 090000-first.png")})
        self.p_lfs.start()

    def tearDown(self):
        self.p_lfs.stop()
        self.envp.stop()
        super().tearDown()

    def plan(self):
        return json.loads((core.WORK / "server" / "publish.json").read_text())

    def test_only_checked_days_and_files(self):
        r = files.stage()
        a = self.plan()["areas"]
        self.assertEqual(sorted(a["days"]), ["index.md", f"ocw-build-history-{D1}.zip", f"ocw-build-history-{D2}.zip"])
        self.assertEqual(sorted(a["videos"]), ["ocw-build-diary.mp4", f"ocw-diary-day-01-{D1}.mp4"])
        self.assertEqual(sorted(a["gallery"]), [f"gallery-{D1}.zip"])
        # the media of the published days; not today's, not the withheld one, not a private name
        self.assertEqual(sorted(a["media"]), [f"{D1}/090000-first.png", f"{D1}/100000-clip.mp4",
                                              f"{D1}/110000-tone.wav", f"{D2}/080000-second.jpg"])
        self.assertEqual(r["skipped"], [f"{D2}/082000-buildhost.example.lan.png"])
        e = a["media"][f"{D1}/090000-first.png"]
        self.assertEqual((e["sha256"], e["source"]), (sha(b"media 090000-first.png"), "lfs"))
        self.assertEqual(a["media"][f"{D2}/080000-second.jpg"]["source"], "local")
        self.assertEqual(Path(e["path"]), self.hist / D1 / "090000-first.png")
        # MANIFEST.tsv: tracked text with every file's size, hash, source and URL
        m = files.read_manifest()
        self.assertEqual(len(m), 10)
        self.assertEqual(m[f"media/{D1}/090000-first.png"]["url"], FILES + f"media/{D1}/090000-first.png")
        self.assertEqual(m["videos/ocw-build-diary.mp4"]["size"], 5)
        self.assertEqual(files.published_sizes()[f"ocw-build-history-{D1}.zip"], 4)
        self.assertNotIn("buildhost", files.manifest_path().read_text())

    def test_a_zip_that_differs_from_sha256sums_stops(self):
        (self.hist / f"ocw-build-history-{D1}.zip").write_bytes(b"changed")
        with self.assertRaises(SystemExit):
            files.stage()

    def test_a_source_survives_restaging(self):
        files.stage(source_of=lambda area, name: "release" if area == "days" else None)
        files.stage()
        self.assertEqual(files.read_manifest()[f"days/ocw-build-history-{D1}.zip"]["source"], "release")

    def test_publish_zips_stages_and_syncs_only_files(self):
        calls = []
        with mock.patch.object(files, "sync", lambda what="all", dry_run=False: calls.append(what)), \
                mock.patch.object(publish, "run", lambda cmd, **kw: Path(kw["cwd"], cmd[3]).write_bytes(b"zz")
                                  if cmd[0] == "zip" else None), \
                mock.patch.object(publish, "ASSET_MAX", 1):
            publish.publish([D2])
        self.assertEqual(calls, ["files"])
        # on the server no 2 GB split: one zip, no videos zip
        self.assertFalse((self.hist / f"ocw-build-history-{D2}-videos.zip").exists())
        self.assertIn(f"ocw-build-history-{D2}.zip", self.plan()["areas"]["days"])

    def test_sync_calls_the_kit(self):
        with mock.patch.object(files, "ocw_kit", lambda: self.tmp / "deploy-server.sh"), \
                mock.patch.object(files.subprocess, "run") as run:
            (self.tmp / "deploy-server.sh").write_text("")
            run.return_value.returncode = 0
            files.sync("site", dry_run=True)
            cmd = run.call_args[0][0]
            self.assertEqual(cmd[1:3], ["art-sync", "pub"])
            self.assertIn("--site", cmd)
            self.assertIn("--dry-run", cmd)
            self.assertEqual(cmd[cmd.index("--plan") + 1], str(core.WORK / "server" / "publish.json"))
            run.return_value.returncode = 1
            with self.assertRaises(SystemExit):
                files.sync("files")

    def test_the_site_for_the_server(self):
        (self.days / f"{D1}.toml").write_text('title = "First light"\ntagline = "A road appears."\n'
                                              'hero = "090000-first.png"\n')
        (self.hist / D1 / "journal.json").write_text(json.dumps({"number": 1, "commits": [{}], "merges": 0}))
        (self.hist / D1 / "journal.md").write_text(
            f"# OCW build diary – day 1, {D1}\n\n3 commits, see [tokens.json](tokens.json) and "
            "[prompts.md](prompts.md).\n\n## Commits\n\n| Time | Commit |\n|---|---|\n| 09:00 | `abc` **bold** |\n\n"
            "## Media\n\n| Time | File |\n|---|---|\n| 09:00 | [090000-first.png](090000-first.png) |\n")
        (self.hist / D1 / "tokens.json").write_text("{}")
        gallery.build(encoder=FakeEncoder())
        page = self.site(f"days/{D1}/index.html")
        # the day video plays from the files server, with the hero's web copy as its poster
        self.assertIn(f'<video controls preload="none" playsinline poster="w/090000-first.png.jpg" '
                      f'src="{FILES}videos/ocw-diary-day-01-{D1}.mp4">', page)
        self.assertIn(f'href="{FILES}days/ocw-build-history-{D1}.zip"', page)
        self.assertIn(f'href="{FILES}gallery/gallery-{D1}.zip"', page)
        self.assertIn(f'href="{FILES}media/{D1}/"', page)
        self.assertIn("A road appears.", page)
        # the journal: rendered, without its title and the Media table; tracked files link to GitHub
        self.assertIn('<section class="journal" id="journal">', page)
        self.assertIn("<td>09:00</td><td><code>abc</code> <strong>bold</strong></td>", page)
        self.assertIn(f'href="https://github.com/newkit/OCW-ART/blob/main/build-history/{D1}/tokens.json"', page)
        self.assertIn("prompts.md", page)
        self.assertNotIn('href="prompts.md"', page)
        self.assertNotIn("<h3>Media</h3>", page.split('id="journal"')[1])
        # every item links its full size on the files server
        data = json.loads(page.split('type="application/json">')[1].split("</script>")[0])
        self.assertEqual(data["items"][0]["u"], FILES + f"media/{D1}/090000-first.png")
        self.assertTrue(data["server"])
        # today's day has not passed its privacy check: not on the public site (its thumbnails are made)
        self.assertFalse((gallery.site_dir() / "days" / D3).exists())
        self.assertNotIn(D3, self.site("index.html"))
        self.assertTrue(gallery.out_path({"day": D3, "file": "070000-today.png"}, "t").is_file())
        # a local preview with every day (OCW_ART_SITE_ALL_DAYS): today without full-size links
        with mock.patch.dict(os.environ, {"OCW_ART_SITE_ALL_DAYS": "1"}):
            gallery.build(encoder=FakeEncoder())
        p3 = self.site(f"days/{D3}/index.html")
        d3 = json.loads(p3.split('type="application/json">')[1].split("</script>")[0])
        self.assertIsNone(d3["items"][0]["u"])
        gallery.build(encoder=FakeEncoder())
        # the home page: what it is, the diary video, the day list
        index = self.site("index.html")
        self.assertIn(f'src="{FILES}videos/ocw-build-diary.mp4"', index)
        self.assertIn("Every screenshot, video, sound", index)
        self.assertIn(f'href="days/{D1}/"', index)
        self.assertIn("No cookies, no tracking", index)
        # nothing is loaded from another site: every src / stylesheet is local or the files server
        for p in gallery.site_dir().rglob("*.html"):
            for m in re.finditer(r'(?:src|poster)="([^"]+)"|<link [^>]*href="([^"]+)"', p.read_text()):
                u = m.group(1) or m.group(2)
                self.assertTrue(not u.startswith(("http:", "https:", "//")) or u.startswith(FILES), (p.name, u))
        self.assertNotIn("<script src=\"http", index)
        self.assertNotIn("cookie", (gallery.SITE_SRC / "gallery.js").read_text().lower())

    def test_readme_links_the_new_places(self):
        (self.days / f"{D1}.toml").write_text('title = "First light"\nhero = "090000-first.png"\n')
        (self.hist / D1 / "journal.json").write_text(json.dumps({"number": 1, "commits": [{}], "merges": 0}))
        (self.hist / D1 / "journal.md").write_text("# day\n")
        gallery.build(encoder=FakeEncoder())
        files.stage()
        tpl = self.tmp / "tpl.md"
        tpl.write_text("{{hero}}\n{{totals}}\n{{days}}\n")
        with mock.patch.object(readme, "TEMPLATE", tpl), mock.patch.object(readme, "EVOLUTION", self.tmp / "none"), \
                mock.patch.object(readme, "DAYS", self.days), mock.patch.object(readme, "tracked", lambda p: True):
            text = readme.build(write=False)
        self.assertIn(f"[▶ Day video]({FILES}videos/ocw-diary-day-01-{D1}.mp4)", text)
        self.assertIn(f"[⇩ Day zip]({FILES}days/ocw-build-history-{D1}.zip) (4 B)", text)
        self.assertIn(f"[Gallery]({SITE}days/{D1}/)", text)
        self.assertIn(f"[pictures and videos]({FILES}media/{D1}/)", text)
        self.assertIn(f"[⇩ gallery zip]({FILES}gallery/gallery-{D1}.zip)", text)
        self.assertIn(f'<a href="{FILES}videos/ocw-build-diary.mp4"><img src="{SITE}days/{D1}/w/', text)
        self.assertNotIn("releases/download", text)
        self.assertNotIn("Git LFS", text)


class MarkdownTest(unittest.TestCase):
    def test_render(self):
        md = ("# Title\n\nSome *text* with <b> and `x<y`.\n\n## Table\n\n| a | b |\n|---|---|\n| 1 \\| 2 | [l](t) |\n\n"
              "- one\n- two\n  more\n\n## Skip\n\nhidden\n\n### Inner\n\nalso hidden\n\n## After\n\n1. first\n")
        h = mdhtml.render(md, lambda t: "https://x/" + t if t == "t" else None, skip_sections=("Skip",))
        self.assertIn("<h2>Title</h2>", h)
        self.assertIn("<p>Some <em>text</em> with &lt;b&gt; and <code>x&lt;y</code>.</p>", h)
        self.assertIn('<td>1 | 2</td><td><a href="https://x/t">l</a></td>', h)
        self.assertIn("<ul><li>one</li><li>two more</li></ul>", h)
        self.assertNotIn("hidden", h)
        self.assertIn("<h3>After</h3>", h)
        self.assertIn("<ol><li>first</li></ol>", h)
        self.assertEqual(mdhtml.inline("[a](b)"), "a")  # an unknown target: text only


if __name__ == "__main__":
    unittest.main()
