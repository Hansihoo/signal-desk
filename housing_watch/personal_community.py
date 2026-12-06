"""Recent community submissions for the offline personal home."""

import json
import re
from datetime import datetime, timedelta
from html import escape
from itertools import groupby
from pathlib import Path
from typing import NamedTuple
from xml.etree import ElementTree

from .agent_news import collect_agent_news, export_sources, load_sources
from .community_translation import MODEL_REVISION, translate_batch
from .db import ensure_news_schema
from .signal_review import canonical_url
from .timeutil import KST, now_utc


COMMUNITIES = (
    ("geeknews", "GeekNews", ("geeknews",)),
    ("hacker-news", "Hacker News", ("hacker-news", "hn-newest")),
)
DAYS = 7
LIMIT = 10
TRANSLATIONS_FILE = "community-translations.json"


class Post(NamedTuple):
    when: datetime
    community: str
    source: str
    original: str
    url: str
    href: str


def refresh(conn, root):
    ids = {feed for _, _, feeds in COMMUNITIES for feed in feeds}
    sources = [source for source in load_sources() if source["id"] in ids]
    ensure_news_schema(conn)
    return collect_agent_news(conn, sources=sources, raw_dir=root / "raw" / "community", days=DAYS)


def _timestamp(value):
    try:
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return stamp if stamp.tzinfo is not None else None


def _link(value):
    try:
        return canonical_url(value)
    except ValueError:
        return ""


def _discussion_links(conn, feeds):
    links = {}
    for feed in feeds:
        state = conn.execute("SELECT raw_path FROM agent_news_sources WHERE id=?", (feed,)).fetchone()
        if not state or not state[0]:
            continue
        try:
            root = ElementTree.fromstring(Path(state[0]).read_bytes())
        except (OSError, ElementTree.ParseError):
            continue
        for entry in root.findall("channel/item"):
            link = _link(entry.findtext("link") or "")
            discussion = _link(entry.findtext("comments") or "")
            if link and discussion.startswith("https://news.ycombinator.com/item?id="):
                links[link] = discussion
    return links


def _recent(conn, feeds, now):
    cutoff = now - timedelta(days=DAYS)
    items = {}
    for feed in feeds:
        rows = conn.execute("SELECT title, url, published_at FROM news_items WHERE source_id = ?", ("ai_agent_" + feed,))
        for row in rows:
            published = _timestamp(row["published_at"])
            url = _link(row["url"])
            if url and published and cutoff <= published <= now:
                previous = items.get(url)
                if previous is None or published > previous[0]:
                    items[url] = (published, row["title"])
    return sorted(items.items(), key=lambda item: item[1][0], reverse=True)[:LIMIT]


def _source_status(name, feeds, states):
    successful = [stamp for feed in feeds if (stamp := _timestamp(states.get(feed, {}).get("succeeded_at", "")))]
    seen = max(successful).astimezone(KST).strftime("%m/%d %H:%M KST") if successful else ""
    failed = sum(bool(states.get(feed, {}).get("error")) for feed in feeds)
    if failed:
        label = "갱신 실패" if failed == len(feeds) else "일부 갱신 실패"
        status = f"{label} · 마지막 수집 {seen}" if seen else label
    else:
        status = f"마지막 수집 {seen}" if seen else "아직 수집하지 않았습니다."
    return f'<li><strong>{name}</strong><span>{status}</span></li>'


def _translations(root):
    try:
        data = json.loads((root / TRANSLATIONS_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict):
        raise ValueError("커뮤니티 제목 번역은 원문 URL을 키로 쓰는 JSON 객체여야 합니다.")
    return data


def _post(post, title):
    original_hint = f' title="{escape(post.original, quote=True)}"' if title != post.original else ""
    return (f'<li data-community="{post.community}"><a class="community-row" href="{escape(post.href, quote=True)}" '
            f'target="_blank" rel="noopener noreferrer"{original_hint}>'
            f'<span class="community-post-title">{escape(title)}</span>'
            f'<span class="community-origin">{post.source}</span>'
            f'<time datetime="{post.when.isoformat()}">{post.when:%H:%M}</time></a></li>')


def _posts(conn, now):
    posts = []
    for key, name, feeds in COMMUNITIES:
        discussions = _discussion_links(conn, feeds) if key == "hacker-news" else {}
        posts.extend(
            Post(when.astimezone(KST), key, name, title, url, discussions.get(url, url))
            for url, (when, title) in _recent(conn, feeds, now)
        )
    return sorted(posts, key=lambda post: post.when, reverse=True)


def _localized_titles(conn, root, posts):
    manual = _translations(root)
    conn.execute("""CREATE TABLE IF NOT EXISTS community_translations (
        url TEXT NOT NULL, original TEXT NOT NULL, model TEXT NOT NULL, korean TEXT NOT NULL,
        PRIMARY KEY (url, original, model))""")
    titles = {}
    pending = {}
    for post in posts:
        key = (post.url, post.original)
        selected = manual.get(post.url)
        override = selected.get("ko") if isinstance(selected, dict) and selected.get("original") == post.original else ""
        if isinstance(override, str) and override.strip():
            titles[key] = override.strip()
            continue
        if not re.search(r"[A-Za-z]", post.original) or re.search(r"[가-힣]", post.original):
            continue
        cached = conn.execute("SELECT korean FROM community_translations WHERE url=? AND original=? AND model=?",
                              (*key, MODEL_REVISION)).fetchone()
        if cached:
            titles[key] = cached[0]
        else:
            pending[key] = None
    if not pending:
        return titles, ""

    try:
        result = translate_batch(root, [original for _, original in pending])
    except RuntimeError as exc:
        return titles, str(exc)
    for (url, original), korean in zip(pending, result):
        if "⁇" in korean or not re.search(r"[가-힣]", korean):
            continue
        conn.execute("INSERT OR IGNORE INTO community_translations VALUES (?, ?, ?, ?)",
                     (url, original, MODEL_REVISION, korean))
        titles[(url, original)] = korean
    missing = sum(key not in titles for key in pending)
    return titles, f"한국어 번역 대기 {missing}건" if missing else ""


def _timeline(posts, translations):
    days = []
    for day, entries in groupby(posts, key=lambda post: post.when.date()):
        rows = "".join(_post(post, translations.get((post.url, post.original), post.original)) for post in entries)
        days.append(f'<section class="community-day" data-community-day><h2>{day.month}월 {day.day}일</h2>'
                    f'<ul>{rows}</ul></section>')
    return "".join(days)


def render(conn, root, *, now=None):
    present = conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='agent_news_sources'").fetchone()
    states = {row["id"]: row for row in export_sources(conn)} if present else {}
    posts = _posts(conn, now or now_utc()) if present else []
    titles, translation_note = _localized_titles(conn, root, posts) if posts else ({}, "")
    timeline = _timeline(posts, titles)
    filter_options = (
        '<button type="button" data-community-filter="all" aria-pressed="true">전체</button>'
        + "".join(f'<button type="button" data-community-filter="{key}" aria-pressed="false">{name}</button>'
                  for key, name, _ in COMMUNITIES)
    )
    filters = (f'<div class="community-filters" role="group" aria-label="커뮤니티 선택" hidden>{filter_options}</div>'
               if timeline else "")
    status_label = "수집 오류" if any(row["error"] for row in states.values()) else "수집 상태"
    if translation_note and status_label == "수집 상태":
        status_label = "번역 상태"
    note = f'<p>{escape(translation_note)}</p>' if translation_note else ""
    statuses = "".join(_source_status(name, feeds, states) for _, name, feeds in COMMUNITIES)
    empty = ('<p class="community-empty" data-community-empty role="status"'
             f'{" hidden" if timeline else ""}>최근 7일에 표시할 글이 없습니다.</p>')
    return ('<section class="community-home" aria-labelledby="community-title">'
            '<header class="community-header"><h1 id="community-title">커뮤니티 최신 글</h1>'
            f'<details class="community-feed-state"><summary>{status_label}</summary>'
            f'<div><p>최근 7일 · 한국시간</p>{note}<ul>{statuses}</ul></div></details></header>'
            f'{filters}{empty}<div class="community-timeline">{timeline}</div></section>')
