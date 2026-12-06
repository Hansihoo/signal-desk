import io
import json
import sqlite3
import tarfile
import tempfile
import unittest
from contextlib import closing, redirect_stdout
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from unittest.mock import patch

from housing_watch import personal_research
from housing_watch.cli import main
from housing_watch.cloud_state import create_archive


class PersonalResearchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name)
        self.root = self.project / "data" / "personal-research"
        self.url = "https://example.org/schedule"
        self.sentence = "The reading room closes at six on Saturday."

    def fetch(self, source):
        body = ("<p>" + (self.sentence + " ") * 4 + "</p>").encode()
        return body, "text/html;charset=utf-8", source["url"]

    def test_acquisition_all_selected_sources_and_grounded_finding(self):
        sources = [("Calendar <official>", self.url + str(i)) for i in range(8)]
        findings = [(sources[0][1], self.sentence, "Closes at six <test>.")]
        result = personal_research.run("Library hours?", sources + sources[:1], findings, root=self.root, fetcher=self.fetch)
        self.assertEqual(result["errors"], [])
        page = result["path"].read_text(encoding="utf-8")
        self.assertEqual(page.count("저장한 원문 텍스트"), 8)
        self.assertIn("Closes at six &lt;test&gt;", page)
        self.assertIn("Calendar &lt;official&gt;", page)
        self.assertIn(result["path"].name, (self.root / "index.html").read_text(encoding="utf-8"))
        bad = personal_research.run("Library hours?", findings=[(self.url, "unknown", "unsupported answer")], root=self.root)
        self.assertTrue(bad["errors"])
        self.assertNotIn("unsupported answer", bad["path"].read_text(encoding="utf-8"))

    def test_refresh_keeps_old_evidence_and_marks_it_for_review(self):
        def unavailable(source):
            raise OSError("unavailable")
        args = dict(question="Hours?", root=self.root)
        personal_research.run(sources=[("Library", self.url)], findings=[(self.url, self.sentence, "Saturday at six")],
                              fetcher=self.fetch, **args)
        failed = personal_research.run(refresh=True, fetcher=unavailable, **args)
        self.assertTrue(failed["errors"])
        page = failed["path"].read_text(encoding="utf-8")
        for label in ("수집 실패", "이전 저장본", "재확인 필요", self.sentence):
            self.assertIn(label, page)
        self.sentence = "The schedule now changes on the first day of each month."
        changed = personal_research.run(refresh=True, fetcher=self.fetch, **args)
        self.assertIn("재확인 필요", changed["path"].read_text(encoding="utf-8"))
        self.assertEqual(len(list((self.root / "raw").glob("*.raw"))), 2)

    def test_opportunity_brief_links_separate_pages_for_items_sharing_a_source(self):
        question = "개인 기회 브리핑 | 2026-12-05"
        a = "# 유료 과제\n지원·제안\n## 맡는 일\n외주 전용 본문 <검수>"
        b = "# 개인 아이디어\n개인 프로젝트\n## 첫 검증\n프로젝트 전용 본문"
        result = personal_research.run(
            question, [("공식 공고", self.url)],
            [(self.url, self.sentence, a), (self.url, "reading room", b)],
            root=self.root, fetcher=self.fetch,
        )
        self.assertEqual(result["errors"], [])
        index = result["path"]
        menu = index.read_text(encoding="utf-8")
        self.assertNotIn("전용 본문", menu)
        self.assertNotIn("저장한 원문 텍스트", menu)
        first = index.parent / f"{index.stem}-{personal_research._key(self.url + chr(10) + self.sentence)}.html"
        second = index.parent / f"{index.stem}-{personal_research._key(self.url + chr(10) + 'reading room')}.html"
        audit = index.parent / f"{index.stem}-sources.html"
        for page in (first, second, audit):
            self.assertIn(page.name, menu)
            self.assertIn(index.name, page.read_text(encoding="utf-8"))
        self.assertIn("외주 전용 본문 &lt;검수&gt;", first.read_text(encoding="utf-8"))
        self.assertNotIn("프로젝트 전용 본문", first.read_text(encoding="utf-8"))
        self.assertIn("프로젝트 전용 본문", second.read_text(encoding="utf-8"))
        self.assertIn("저장한 원문 텍스트", audit.read_text(encoding="utf-8"))
        revised = "# 유료 과제\n보류·종료\n## 상태\n마감 확인"
        personal_research.run(question, findings=[(self.url, "Saturday", revised)], root=self.root)
        self.assertEqual(index.read_text(encoding="utf-8").count("유료 과제"), 1)
        self.assertIn("마감 확인", first.read_text(encoding="utf-8"))

    def test_index_lists_previous_and_new_requests_without_embedded_results(self):
        index = personal_research.run(root=self.root)["path"]
        self.assertIn("아직 등록된 조사 요청이 없습니다.", index.read_text(encoding="utf-8"))
        first = personal_research.run("First <question>", root=self.root)["path"]
        second = personal_research.run("Second question", root=self.root)["path"]
        home = index.read_text(encoding="utf-8")
        self.assertIn("<title>우와앙아 리서치</title>", home)
        self.assertIn('aria-hidden="true"></span>우와앙아 리서치</a>', home)
        self.assertIn("커뮤니티 최신 글", home)
        self.assertNotIn('<article class="report">', home)
        self.assertIn('<iframe id="research-reader" title="조사 결과와 출처" hidden>', home)
        self.assertIn('href="#investigations" data-report="investigations"', home)
        self.assertIn('<section id="investigations"', home)
        navigation = home.split('<nav ', 1)[1].split('</nav>', 1)[0]
        self.assertNotIn("First &lt;question&gt;", navigation)
        self.assertNotIn("Second question", navigation)
        for page in (first, second):
            html = page.read_text(encoding="utf-8")
            self.assertEqual(home.count(f'href="{page.name}" data-report="{page.stem}"'), 1)
            self.assertNotIn(f'data-report="{page.stem}"', navigation)
            self.assertIn('href="index.html#investigations"', html)
            self.assertIn('<article class="report">', html)
        self.assertIn('<h1>First &lt;question&gt;</h1>', first.read_text(encoding="utf-8"))

    def test_existing_library_links_original_pages_beside_private_requests(self):
        site = self.project / "site"
        preview = site / "preview"
        preview.mkdir(parents=True)
        (preview / "public-report.html").write_text("public original", encoding="utf-8")
        (preview / "history").mkdir()
        (preview / "history/public-report-r1.html").write_text("prior version", encoding="utf-8")
        (preview / "ai-model-guides.html").write_text("Theo originals", encoding="utf-8")
        (preview / "model-guides").mkdir()
        (preview / "model-guides/old-guide.html").write_text("Theo guide", encoding="utf-8")
        (site / "index.html").write_text("source list", encoding="utf-8")
        source = {"title": "Saved AI model source", "url": "https://example.org/model",
                  "topic_id": "ai", "category": "LLM 모델", "published_at": "2026-12-01", "source": "Model news"}
        saved = {"reports": [{"id": "public-report", "topic_path": ["사업", "국책사업"],
                              "title": "Old public report <test>", "checked_on": "2026-12-01"}],
                 "source_records": [source],
                 "report_history": [{"id": "public-report", "revision": 1,
                                     "document": {"checked_on": "2026-11-29"}}],
                 "model_pages": {"pages": [{"slug": "old-guide", "document": {"title": "Original guide"}}]}}
        (site / "research-data.json").write_text(json.dumps(saved), encoding="utf-8")
        dated = site / "archive/2026-11-30"
        dated.mkdir(parents=True)
        (dated.parent / "index.json").write_text('[{"date": "2026-11-30"}]', encoding="utf-8")
        archive_only = {"title": "Older housing source", "url": "https://example.org/home",
                        "category": "국민임대", "published_at": "2026-11-29", "source": "Housing provider"}
        duplicate = dict(source, title="Outdated duplicate", url=source["url"] + "?utm_source=archive")
        (dated / "briefing.json").write_text(json.dumps({"items": [duplicate, archive_only]}), encoding="utf-8")
        personal_research.run("Private request", root=self.root)
        home = (self.root / "index.html").read_text(encoding="utf-8")
        library = (self.root / "library.html").read_text(encoding="utf-8")
        self.assertIn("Private request", home)
        self.assertIn('href="library.html#government"', home)
        self.assertIn('href="library.html#models"', home)
        nav = home.split('<nav ', 1)[1].split('</nav>', 1)[0]
        self.assertNotIn("가져온 자료", nav)
        headings = [nav.index(f"<h2>{name}</h2>") for name in ("개인", "리서치", "사업기획")]
        self.assertEqual(headings, sorted(headings))
        self.assertIn('data-report="investigations"', nav.rsplit("<a ", 1)[1])
        self.assertNotIn("전체 리서치", nav)
        self.assertNotIn("지난 브리핑", nav)
        self.assertNotIn("Old public report", home)
        self.assertIn('<section id="government"', library)
        self.assertIn('../../site/preview/public-report.html">Old public report &lt;test&gt;', library)
        self.assertIn('../../site/preview/history/public-report-r1.html">2026-11-29 · 1차', library)
        self.assertIn('../../site/preview/ai-model-guides.html', library)
        models = library.split('<section id="models"', 1)[1].split('<section id="agents"', 1)[0]
        self.assertIn("Saved AI model source", models)
        self.assertIn("../../site/preview/model-guides/old-guide.html", models)
        self.assertNotIn("Outdated duplicate", library)
        housing = library.split('<section id="housing"', 1)[1].split('<section id="news"', 1)[0]
        self.assertIn("Older housing source", housing)
        self.assertNotIn("Older housing source", models)
        self.assertNotIn("Private request", library)
        self.assertEqual((preview / "public-report.html").read_text(encoding="utf-8"), "public original")

    def test_public_import_keeps_local_records_and_links_missing_public_editions(self):
        site = self.project / "site"
        local_archive = site / "archive/2026-12-01"
        local_archive.mkdir(parents=True)
        (local_archive.parent / "index.json").write_text('[{"date": "2026-12-01"}]', encoding="utf-8")
        (local_archive / "index.html").write_text("Local archive", encoding="utf-8")
        (site / "library.json").write_text(json.dumps([
            {"title": "Local housing", "url": "https://example.org/local", "topic_id": "housing"},
        ]), encoding="utf-8")
        original = {"title": "Model v2", "updated_on": "2026-12-03", "html": "Full model document"}
        public = {
            "library.json": [
                {"title": "Published housing", "url": "https://example.org/local?utm_source=test", "topic_id": "housing"},
                {"title": "Published release", "url": "https://example.org/new", "topic_id": "ai"},
            ],
            "archive/index.json": [{"date": "2026-12-02"}, {"date": "2026-12-01"}],
            "research-data.json": {
                "schema_version": 1, "generated_at": "2026-12-04T00:00:00Z",
                "reports": [{"id": "grant", "title": "Published grant", "topic_path": ["사업", "국책사업"],
                             "checked_on": "2026-12-04"}],
                "report_versions": [{"id": "grant", "revision": 2}],
                "report_history": [
                    {"id": "grant", "revision": rev, "document": {"checked_on": f"2026-12-0{rev}"}}
                    for rev in (1, 2)
                ],
                "model_pages": {"pages": [{"slug": "model", "revision": 2, "document": original}],
                                "history": [{"slug": "model", "revision": 1, "document": original}]},
            },
        }
        private = personal_research.run("Private request", root=self.root)["path"]
        with patch("housing_watch.personal_library._download_json", side_effect=public.__getitem__):
            result = personal_research.run(root=self.root, refresh_library=True)
        self.assertEqual(result["errors"], [])
        cache = self.root / "public-library.json"
        before = cache.read_bytes()
        self.assertNotIn(b"Full model document", before)
        self.assertNotIn(b"Private request", before)

        def assert_reader():
            home = (self.root / "index.html").read_text(encoding="utf-8")
            library = (self.root / "library.html").read_text(encoding="utf-8")
            self.assertIn(private.name, home)
            self.assertIn('href="../../site/archive/2026-12-01/index.html"', home)
            self.assertIn('href="https://hansihoo.github.io/signal-desk/archive/2026-12-02/index.html"', home)
            for text in ("Local housing", "Published release", "Published grant", "Model v2",
                         "/preview/history/grant-r1.html", "/preview/model-guides/model-r1.html"):
                self.assertIn(text, library)
            self.assertNotIn("Published housing", library)
            self.assertNotIn("/preview/history/grant-r2.html", library)

        assert_reader()
        with patch("housing_watch.personal_library._download_json", side_effect=OSError("offline")):
            failed = personal_research.run(root=self.root, refresh_library=True)
        self.assertIn("offline", failed["errors"][0])
        self.assertEqual(cache.read_bytes(), before)
        assert_reader()

    def test_community_home_shows_recent_posts_and_keeps_last_fetch_after_failure(self):
        now = datetime.now(timezone.utc)
        recent = format_datetime(now - timedelta(hours=1))
        newest = format_datetime(now - timedelta(minutes=15))
        earlier = format_datetime(now - timedelta(days=2))
        older = format_datetime(now - timedelta(days=8))

        def feed(source, previous):
            is_geek = source["id"] == "geeknews"
            title = "GeekNews post" if is_geek else "Hacker News post"
            url = "https://news.hada.io/topic?id=15" if is_geek else "https://example.org/story"
            prior = (f"<item><title>Earlier GeekNews post</title><link>https://news.hada.io/topic?id=14</link>"
                     f"<pubDate>{earlier}</pubDate></item>") if is_geek else ""
            body = f"""<rss><channel>
                <item><title>{title}</title><link>{url}</link><pubDate>{recent if is_geek else newest}</pubDate>
                <comments>https://news.ycombinator.com/item?id=28</comments></item>
                {prior}
                <item><title>Older post</title><link>https://example.org/old</link><pubDate>{older}</pubDate></item>
                <item><title>Undated post</title><link>https://example.org/undated</link></item>
            </channel></rss>"""
            return body.encode(), "", "", False

        unavailable = RuntimeError("번역기 미설치")
        with patch("housing_watch.agent_news._fetch", side_effect=feed), \
                patch("housing_watch.personal_community.translate_batch", side_effect=unavailable):
            result = personal_research.run("Private question", root=self.root, refresh_community=True)
        self.assertEqual(result["errors"], [])
        index = self.root / "index.html"
        original = index.read_text(encoding="utf-8")
        self.assertEqual(original.count("Hacker News post"), 1)
        self.assertLess(original.index("Hacker News post"), original.index("GeekNews post"))
        self.assertLess(original.index("GeekNews post"), original.index("Earlier GeekNews post"))
        self.assertEqual(original.count('class="community-day"'), 2)
        self.assertIn('data-community-filter="geeknews"', original)
        self.assertNotIn("최근 7일 · 게시일순", original)
        self.assertIn('href="https://news.ycombinator.com/item?id=28"', original)
        self.assertNotIn("Older post", original)
        self.assertNotIn("Undated post", original)
        self.assertNotIn("Private question", original.split('<section id="investigations"', 1)[0])
        translations = {
            "https://example.org/story": {"original": "Hacker News post", "ko": "해커 뉴스의 글"},
            "https://news.hada.io/topic?id=15": {"original": "Old title", "ko": "이전 제목 번역"},
        }
        (self.root / "community-translations.json").write_text(json.dumps(translations), encoding="utf-8")
        with patch("housing_watch.agent_news._fetch", side_effect=OSError("offline")), \
                patch("housing_watch.personal_community.translate_batch", side_effect=unavailable):
            result = personal_research.run(root=self.root, refresh_community=True)
        saved = index.read_text(encoding="utf-8")
        self.assertEqual(len(result["errors"]), 3)
        self.assertIn("갱신 실패 · 마지막 수집", saved)
        self.assertIn('class="community-post-title">해커 뉴스의 글</span>', saved)
        self.assertIn('title="Hacker News post"', saved)
        self.assertIn('href="https://news.ycombinator.com/item?id=28"', saved)
        self.assertIn('class="community-post-title">GeekNews post</span>', saved)
        self.assertNotIn("이전 제목 번역", saved)

    def test_community_refresh_translates_new_and_changed_titles_and_reuses_cached_titles(self):
        title = "A new local search tool"
        date = format_datetime(datetime.now(timezone.utc) - timedelta(minutes=3))

        def feed(source, previous):
            geek = source["id"] == "geeknews"
            name = "한국어 원문" if geek else title
            url = "https://news.hada.io/topic?id=15" if geek else "https://example.org/search"
            body = (f'<rss><channel><item><title>{name}</title><link>{url}</link><pubDate>{date}</pubDate>'
                    '<comments>https://news.ycombinator.com/item?id=28</comments></item></channel></rss>')
            return body.encode(), "", "", False

        with patch("housing_watch.agent_news._fetch", side_effect=feed), \
                patch("housing_watch.personal_community.translate_batch") as translate:
            translate.return_value = ["새 로컬 검색 도구"]
            home = personal_research.run(root=self.root, refresh_community=True)["path"]
            self.assertIn("새 로컬 검색 도구", home.read_text(encoding="utf-8"))
            self.assertEqual(translate.call_args.args[1], ["A new local search tool"])
            personal_research.run(root=self.root, refresh_community=True)
            self.assertEqual(translate.call_count, 1)

            title = "A new offline search tool"
            translate.return_value = ["새 오프라인 검색 도구"]
            personal_research.run(root=self.root, refresh_community=True)
            updated = home.read_text(encoding="utf-8")
            self.assertEqual(translate.call_count, 2)
            self.assertEqual(translate.call_args.args[1], [title])
            self.assertIn('class="community-post-title">새 오프라인 검색 도구', updated)
            self.assertIn(f'title="{title}"', updated)
            self.assertIn('href="https://news.ycombinator.com/item?id=28"', updated)
            self.assertNotIn("새 로컬 검색 도구", updated)

    def test_private_cli_does_not_use_public_db_or_enter_cloud_backup(self):
        with patch.object(personal_research, "ROOT", self.root), patch("housing_watch.cli.connect", side_effect=AssertionError), \
                patch("housing_watch.cli.load_config", side_effect=AssertionError), redirect_stdout(io.StringIO()):
            self.assertEqual(main(["personal-research", "--question", "Private example question"]), 0)
            self.assertEqual(main(["personal-research"]), 0)
        archive = self.project / "site" / "archive"
        archive.mkdir(parents=True)
        (archive / "index.json").write_text("[]", encoding="utf-8")
        with closing(sqlite3.connect(str(self.project / "data" / "housing_watch.sqlite"))) as conn:
            conn.execute("CREATE TABLE public_records (id TEXT)")
        output = self.project / "release.tar.gz"
        create_archive(self.project, output)
        with tarfile.open(output) as backup:
            self.assertEqual(set(backup.getnames()), {"data/housing_watch.sqlite", "site/archive/index.json"})
        with closing(sqlite3.connect(str(self.project / "data" / "housing_watch.sqlite"))) as conn:
            conn.execute("CREATE TABLE personal_requests (id TEXT)")
        with self.assertRaisesRegex(ValueError, "personal research"):
            create_archive(self.project, output)
