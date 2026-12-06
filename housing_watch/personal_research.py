"""Question-led local research using the existing original-source collector."""

import hashlib
import json
import os
import sqlite3
from contextlib import closing
from datetime import datetime
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile

from . import personal_community, personal_library, personal_opportunities
from .research_workflow import collect_originals, fetch_original, validate_url
from .timeutil import KST, iso_utc


ROOT = Path(__file__).resolve().parent.parent / "data" / "personal-research"
NAME = "우와앙아 리서치"
STYLE = Path(__file__).with_name("personal_research.css")
READER = Path(__file__).with_name("personal_research.js")
CATALOG = Path(__file__).with_name("personal_library.js")
GOOD = {"collected", "unchanged", "cached"}


def _key(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]


def _local_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(KST).strftime("%Y-%m-%d %H:%M KST")


def _write(path, text):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(text)
            tmp.close()
            os.replace(tmp.name, path)
        finally:
            if not tmp.closed:
                tmp.close()
            Path(tmp.name).unlink(missing_ok=True)


def _request_links(entries):
    return "".join(
        f'<li><a class="topic" href="{entry["id"]}.html" data-report="{entry["id"]}">'
        f'<span class="topic-title">{escape(entry["question"])}</span>'
        f'<span class="topic-meta">{entry["status"]} · {_local_time(entry["updated_at"])[:10]}</span></a></li>'
        for entry in entries
    )


def _navigation():
    groups = []
    for label, topics in personal_library.MENU:
        links = "".join(
            f'<li><a class="topic" href="library.html#{key}" data-report="library-{key}">'
            f'<span class="topic-title">{title}</span></a></li>' for key, title in topics
        )
        if label == "개인":
            links = ('<li><a class="topic" href="index.html" data-report="home" aria-current="page">'
                     '<span class="topic-title">홈</span></a></li>') + links
        groups.append(f'<section class="nav-section"><h2>{label}</h2><ul>{links}</ul></section>')
    return ('<nav class="research-nav" id="research-menu" aria-label="자료와 조사 기록">'
            + "".join(groups)
            + '<div class="history-shortcut"><a class="topic history-link" href="#investigations" '
              'data-report="investigations"><span class="topic-title">조사 기록</span></a></div></nav>')


def _page(title, body, css, page_class, script=""):
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title>
<style>{css}</style></head><body class="{page_class}">{body}{script}</body></html>'''


def _index_page(entries, css, home, publications):
    request_links = _request_links(entries)
    request_list = f'<ul>{request_links}</ul>' if request_links else '<p>아직 등록된 조사 요청이 없습니다.</p>'
    published_links = "".join(
        f'<li><a class="topic" href="{escape(href, quote=True)}" target="_blank" rel="noopener">'
        f'<span class="topic-title">{escape(title)}</span></a></li>' for title, href in publications
    )
    published = (f'<section><h2>발행 기록</h2><ul>{published_links}</ul></section>'
                 if published_links else "")
    body = f'''<header class="masthead">
  <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true"></span>{NAME}</a>
  <div class="masthead-controls">
    <button class="back" type="button" hidden>‹ 조사 기록</button>
    <button class="menu-toggle" type="button" aria-controls="research-menu" aria-expanded="false">메뉴</button>
  </div>
</header>
<div class="research-desk">
  {_navigation()}
  <main id="research-detail">
    {home}
    <section id="investigations" aria-labelledby="investigations-title">
      <h1 id="investigations-title">조사 기록</h1>{request_list}{published}
    </section>
    <iframe id="research-reader" title="조사 결과와 출처" hidden></iframe>
  </main>
</div>'''
    script = '<script>' + READER.read_text(encoding="utf-8") + '</script>'
    return _page(NAME, body, css, "library", script)


def _request_body(row, root, css):
    sources = json.loads(row["sources"])
    findings = json.loads(row["findings"])
    answers = []
    for finding in findings.values():
        source = sources[finding["url"]]
        current = source["status"] in GOOD and source["document"]["content_hash"] == finding["hash"]
        label = "근거 보기" if current else "이전 원문 기준 · 재확인 필요"
        answers.append('<li><p>%s</p><a href="#s-%s">%s</a><blockquote>%s</blockquote></li>' % (
            escape(finding["answer"]), _key(finding["url"]), label, escape(finding["excerpt"])))
    evidence = []
    for url, source in sources.items():
        doc = source.get("document") or {}
        if source["status"] in GOOD:
            status = "원문 수집 · " + _local_time(doc["last_successful_collection"])
        else:
            status = "수집 실패 · %s · %s" % (_local_time(source["attempted_at"]), source.get("error", ""))
            if doc:
                status += " · 이전 저장본 " + _local_time(doc["last_successful_collection"])
        content = ('<details><summary>저장한 원문 텍스트</summary><p>%s</p></details>' % escape(doc["text"])
                   if doc else "")
        evidence.append('<li id="s-%s"><a href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
                        '<div class="muted">%s</div>%s</li>' % (
            _key(url), escape(url, quote=True), escape(source["title"]), escape(status), content))
    if row["question"].startswith(personal_opportunities.PREFIX):
        briefing = personal_opportunities.render(
            row, sources, findings, root, css, _page, _write, "".join(evidence), GOOD
        )
        if briefing is not None:
            return briefing
    answer_list = '<ul>%s</ul>' % ''.join(answers) if answers else '<p>아직 기록된 답변이 없습니다.</p>'
    source_list = '<ol>%s</ol>' % ''.join(evidence) if evidence else '<p>아직 수집한 출처가 없습니다.</p>'
    return (f'<article class="report"><header><h1>{escape(row["question"])}</h1></header>'
            f'<section><h2>조사 결과</h2>{answer_list}</section>'
            f'<section><h2>출처</h2>{source_list}</section></article>')


def _render(conn, root, request_id, public_import):
    # Serialize HTML writes with updates so an older writer cannot replace a newer index.
    with conn:
        conn.execute("BEGIN IMMEDIATE")
        entries = conn.execute("""SELECT id, question, updated_at, sources, findings,
            CASE WHEN findings != '{}' THEN '답변 기록' WHEN sources != '{}' THEN '출처 확인 중' ELSE '요청 접수' END AS status
            FROM personal_requests ORDER BY updated_at DESC, id""").fetchall()
        css = STYLE.read_text(encoding="utf-8")
        for entry in entries:
            report_path = root / (entry["id"] + ".html")
            if request_id is not None and request_id != entry["id"] and report_path.exists():
                continue
            back = '<header class="report-back"><a href="index.html#investigations">‹ 조사 기록</a></header>'
            panel = '<script>if (window.self !== window.top) document.body.classList.add("in-reader");</script>'
            page = _page(entry["question"], back + _request_body(entry, root, css), css, "report-page", panel)
            _write(report_path, page)
        cache = root / personal_library.PUBLIC_CACHE
        public = personal_library._read_json(cache, {})
        if public_import and public_import["generated_at"] >= public.get("generated_at", ""):
            _write(cache, json.dumps(public_import, ensure_ascii=False))
            public = public_import
        content, publications = personal_library.render(root, public)
        search = '<script>' + CATALOG.read_text(encoding="utf-8") + '</script>'
        _write(root / "library.html", _page(f"주제별 자료 · {NAME}", content, css, "library-catalog", search))
        _write(root / "index.html", _index_page(entries, css, personal_community.render(conn, root), publications))
    return root / ((request_id or "index") + ".html")


def run(question=None, sources=(), findings=(), refresh=False, *, root=None, fetcher=fetch_original,
        refresh_community=False, refresh_library=False):
    root = ROOT if root is None else Path(root)
    question = (question or "").strip()
    if not question and (sources or findings or refresh):
        raise ValueError("자료를 추가하거나 갱신할 조사 질문이 필요합니다.")
    for title, url in sources:
        if not title.strip():
            raise ValueError("출처 제목이 필요합니다.")
        validate_url(url, resolve=False)
    request_id = _key(question) if question else None
    root.mkdir(parents=True, exist_ok=True)
    errors = []
    public_import = None
    if refresh_library:
        try:
            public_import = personal_library.fetch_public_catalog()
        except (OSError, ValueError) as exc:
            errors.append(f"공개 자료 갱신 실패 · {exc}")
    with closing(sqlite3.connect(str(root / "research.sqlite"), timeout=60)) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("""CREATE TABLE IF NOT EXISTS personal_requests(
            id TEXT PRIMARY KEY, question TEXT NOT NULL, sources TEXT NOT NULL DEFAULT '{}',
            findings TEXT NOT NULL DEFAULT '{}', updated_at TEXT NOT NULL)""")
        if refresh_community:
            errors.extend(personal_community.refresh(conn, root)["failures"])
        if question:
            with conn:
                conn.execute("INSERT OR IGNORE INTO personal_requests(id,question,updated_at) VALUES (?,?,?)",
                             (request_id, question, iso_utc()))
            existing = conn.execute("SELECT sources FROM personal_requests WHERE id=?", (request_id,)).fetchone()
            requested = {url: item["title"] for url, item in json.loads(existing[0]).items()} if refresh else {}
            requested.update({url: title.strip() for title, url in sources})
            received = []
            if requested:
                raw = root / "raw"
                raw.mkdir(exist_ok=True)
                originals = [dict(id=_key(url), url=url, title=title, kind="original") for url, title in requested.items()]
                received, _ = collect_originals(conn, originals, raw, max_fetches=len(originals),
                                                max_age_hours=0, fetcher=fetcher)
            with conn:
                conn.execute("BEGIN IMMEDIATE")
                row = conn.execute("SELECT * FROM personal_requests WHERE id=?", (request_id,)).fetchone()
                saved, answers = json.loads(row["sources"]), json.loads(row["findings"])
                for item in received:
                    url = item["url"]
                    source = saved.setdefault(url, {})
                    attempt = item.get("attempted_at") or item.get("last_successful_collection", "")
                    if attempt < source.get("attempted_at", ""):
                        continue
                    source.update(title=item["title"], status=item["status"], attempted_at=attempt, error=item.get("error", ""))
                    if item["status"] in GOOD:
                        source["document"] = item
                    else:
                        errors.append("%s · %s" % (url, item.get("error", item["status"])))
                for url, excerpt, answer in findings:
                    source = saved.get(url, {})
                    doc = source.get("document") or {}
                    excerpt = " ".join(excerpt.split())
                    if not answer.strip() or not excerpt or source.get("status") not in GOOD or excerpt not in doc.get("text", ""):
                        errors.append("현재 수집한 원문에서 근거를 확인해야 합니다 · " + url)
                        continue
                    answers[_key(url + "\n" + excerpt)] = dict(url=url, excerpt=excerpt, answer=answer.strip(),
                                                               hash=doc["content_hash"])
                if received or findings:
                    conn.execute("UPDATE personal_requests SET sources=?,findings=?,updated_at=? WHERE id=?",
                                 (json.dumps(saved, ensure_ascii=False), json.dumps(answers, ensure_ascii=False),
                                  iso_utc(), request_id))
        path = _render(conn, root, request_id, public_import)
    return {"path": path, "errors": errors}
