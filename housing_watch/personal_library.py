"""Read-only navigation into existing Signal Desk exports."""

import json
import os
import re
from html import escape
from urllib.parse import quote
from urllib.request import Request, urlopen

from .ai_news import categorize_ai_news
from .signal_review import canonical_url


MENU = (
    ("개인", (
        ("housing", "청약·주거"),
        ("news", "국내·세계 소식"),
    )),
    ("리서치", (
        ("companies", "기업·경쟁사 동향"),
        ("office", "오피스·문서 기술"),
        ("models", "LLM 모델 자료실"),
        ("agents", "에이전트·MCP"),
        ("tools", "AI·개발 도구"),
        ("open-source", "오픈소스·API"),
        ("safety", "AI 안전·정책"),
        ("enterprise", "기업의 AI 도입"),
        ("community", "기술 커뮤니티"),
    )),
    ("사업기획", (
        ("government", "국책·조달 기회"),
        ("business", "사업 기회·가설"),
        ("programs", "지원·참여 프로그램"),
    )),
)

OFFICE_REPORTS = {"ai-assisted-writing", "document-rag-grounding", "office-business-directions",
                  "polaris-sales-opportunities"}
REPORT_TOPICS = {
    "경쟁사·시장": "companies", "AI 모델·API": "models",
    "에이전트 활용 기술": "agents", "Agent·MCP": "agents", "지식과 데이터": "agents",
    "보안·AI Safety": "safety", "기업 도입·직무": "enterprise", "국책사업": "government",
    "영업 기회": "business", "OSS·패치 보상": "programs",
}
SOURCE_TITLES = (
    ("office", r"오피스|한컴|스프레드시트|문서 편집|슬라이드|\b(?:microsoft 365|word copilot|excel|powerpoint|acrobat|spreadsheet)\b"),
    ("enterprise", r"기업.{0,10}(?:도입|전환)|\b(?:enterprise adoption|forward deployed|production adoption)\b"),
    ("companies", r"인수합병|투자 유치|전략적 제휴|\b(?:acquires?|acquisition|funding round|strategic partnership)\b"),
    ("agents", r"에이전트|\b(?:agents?|agentic|a2a|mcp|rag|langgraph|langchain|langfuse)\b"),
)
LEGACY_TOPICS = {"청약·주거": "housing", "주거": "housing", "주간 뉴스": "news", "AI 개발": "ai"}
COMMUNITY_PUBLISHERS = {"GeekNews", "Hacker News", "HNRSS / Hacker News"}
PUBLIC_SITE = "https://hansihoo.github.io/signal-desk/"
PUBLIC_CACHE = "public-library.json"


def _download_json(path):
    request = Request(PUBLIC_SITE + path, headers={"User-Agent": "SignalDesk/1.0"})
    with urlopen(request, timeout=45) as response:
        return json.load(response)


def fetch_public_catalog():
    sources = _download_json("library.json")
    archives = _download_json("archive/index.json")
    data = _download_json("research-data.json")
    if (not isinstance(sources, list) or not sources or
            not isinstance(archives, list) or not archives or
            not isinstance(data, dict) or data.get("schema_version") != 1):
        raise ValueError("공개 자료의 내보내기 형식이 올바르지 않습니다.")

    def metadata(rows, fields):
        return [{field: row[field] for field in fields} for row in rows]

    def model_metadata(rows):
        return [{"slug": row["slug"], "revision": row["revision"], "document": {
            "title": row["document"]["title"], "updated_on": row["document"].get("updated_on", ""),
        }} for row in rows]

    try:
        return {
            "generated_at": data["generated_at"], "source_records": sources,
            "archives": metadata(archives, ("date",)),
            "reports": metadata(data["reports"], ("id", "title", "topic_path", "checked_on")),
            "report_versions": metadata(data["report_versions"], ("id", "revision")),
            "report_history": [{"id": row["id"], "revision": row["revision"],
                                "document": {"checked_on": row["document"]["checked_on"]}}
                               for row in data["report_history"]],
            "model_pages": {kind: model_metadata(data["model_pages"][kind]) for kind in ("pages", "history")},
        }
    except (KeyError, TypeError) as exc:
        raise ValueError("공개 자료에 필요한 발행 정보가 누락됐습니다.") from exc


def _read_json(path, default):
    try:
        return json.loads(path.read_bytes())
    except (FileNotFoundError, ValueError):
        return default


def _report_sections(report):
    area, topic, *_ = (*report["topic_path"], "", "")
    default = {"지원·참여": "programs", "시장·사업": "business", "사업": "business"}
    sections = [REPORT_TOPICS.get(topic, default.get(area, "tools"))]
    if report["id"] in OFFICE_REPORTS:
        if sections[0] == "tools":
            return ["office"]
        sections.append("office")
    return sections


def _source_section(item):
    category = item.get("category", "")
    topic = item.get("topic_id") or LEGACY_TOPICS.get(item.get("topic"))
    if topic in {"housing", "news"}:
        return topic
    if category in {"행복주택", "공공임대", "국민임대", "영구임대"}:
        return "housing"
    if topic == "business":
        return REPORT_TOPICS.get(category, "business")
    if topic == "opportunities":
        return "programs"
    if category == "LLM 모델":
        return "models"
    if category == "안전":
        return "safety"
    title = item.get("title", "")
    for section, pattern in SOURCE_TITLES:
        if re.search(pattern, title, re.I):
            return section
    if category in {"에이전트 소식", ""}:
        category = categorize_ai_news(title)
    if category == "AI 개발" and item.get("publisher") in COMMUNITY_PUBLISHERS:
        return "community"
    return {"LLM 모델": "models", "안전": "safety", "시장/정책": "companies",
            "오픈소스": "open-source", "API/플랫폼": "open-source"}.get(category, "tools")


def _archive_dates(entries):
    return {item["date"] for item in entries if re.fullmatch(r"\d{4}-\d{2}-\d{2}", item["date"])}


def _source_rows(*batches):
    targets = {}
    for batch in batches:
        for item in batch:
            try:
                key = canonical_url(item.get("url", ""))
            except (TypeError, ValueError):
                continue
            targets.setdefault(key, item)
    return sorted(targets.values(), key=lambda item: item.get("published_at") or item.get("first_seen_at") or "",
                  reverse=True)


def _item(title, href, meta="", external=False, editions=()):
    target = ' target="_blank" rel="noopener noreferrer"' if external else ""
    options = "".join(f'<li><a href="{escape(url, quote=True)}">{escape(name)}</a></li>' for name, url in editions)
    history = (f'<details class="catalog-editions"><summary>이전 판 {len(editions)}개</summary>'
               f'<ul>{options}</ul></details>') if editions else ""
    return (f'<li data-catalog-item><span>{escape(meta)}</span>'
            f'<div><a href="{escape(href, quote=True)}"{target}>{escape(title)}</a>{history}</div></li>')


def _edition_index(local, published, key):
    editions = {}
    for online, rows in ((False, local), (True, published)):
        for row in rows:
            if re.fullmatch(r"[a-z0-9-]+", row[key]) and isinstance(row["revision"], int):
                editions.setdefault(row[key], {})[row["revision"]] = (row["document"], online)
    return editions


def render(root, public):
    """Index original pages and saved public records without changing their contents."""
    site = root.parent.parent / "site"
    data = _read_json(site / "research-data.json", {})
    local_dates = _archive_dates(_read_json(site / "archive/index.json", []))
    remote_dates = _archive_dates(public.get("archives", ()))
    snapshots = [_read_json(site / "archive" / day / "briefing.json", {}) for day in sorted(local_dates, reverse=True)]
    rows = {key: {"reports": [], "sources": []} for _, topics in MENU for key, _ in topics}

    def href_for(path, online=False, prefer_online=False):
        target = site / path
        if not prefer_online and target.is_file():
            return quote(os.path.relpath(target, root).replace(os.sep, "/"), safe="/")
        return PUBLIC_SITE + path if online else ""

    def add(section, title, path, date="", editions=(), online=False, prefer_online=False):
        href = href_for(path, online, prefer_online)
        if href:
            rows[section]["reports"].append(_item(title, href, date, editions=editions))

    def earlier(editions, revision, local_revision, current_path, edition_path, date_key):
        links = []
        for number, (document, online) in sorted(editions.items(), reverse=True):
            if number == revision:
                continue
            path = current_path if number == local_revision else edition_path.format(number)
            url = href_for(path) or href_for(edition_path.format(number), online)
            if url:
                date = document.get(date_key)
                links.append((f"{date} · {number}차" if date else f"{number}차", url))
        return links

    add("models", "주요 LLM·코딩 모델 통합 비교", "preview/ai-models.html", "원본 통합표", online=bool(public))
    add("models", "Theo 원문과 모델별 가이드", "preview/ai-model-guides.html", "조사 원문", online=bool(public))
    add("tools", "주간 AI 이슈", "ai-news.html", "브리핑", online=bool(public))
    add("tools", "AI 뉴스룸", "preview/news.html", "기사 목록", online=bool(public))
    add("housing", "청약 주택 요약", "brief.html", "브리핑", online=bool(public))
    add("housing", "청약·임대 공고 상세", "latest.html", "공고 자료")
    add("business", "사업기획 조사 모음", "preview/business.html", "사업기획", online=bool(public))
    add("programs", "개발 기회·지원 프로그램", "research/opportunities/index.html", "지원 자료", online=bool(public))

    local_models, public_models = data.get("model_pages", {}), public.get("model_pages", {})
    local_pages = {row["slug"]: row for row in local_models.get("pages", ())}
    public_pages = {row["slug"]: row for row in public_models.get("pages", ())}
    model_history = _edition_index(local_models.get("history", ()), public_models.get("history", ()), "slug")
    for slug in dict.fromkeys([*local_pages, *public_pages]):
        if re.fullmatch(r"[a-z0-9-]+", slug):
            original = local_pages.get(slug, {})
            published = public_pages.get(slug, {})
            local_revision = original.get("revision", 0)
            newer = not original or published.get("revision", 0) > local_revision
            model = published if newer else original
            doc = model["document"]
            path = f"preview/model-guides/{slug}.html"
            editions = earlier(model_history.get(slug, {}), model.get("revision"), local_revision, path,
                               f"preview/model-guides/{slug}-r{{}}.html", "updated_on")
            add("models", doc["title"], path, doc.get("updated_on") or "Theo 원문", editions, slug in public_pages, newer)

    local_reports = {row["id"]: row for row in data.get("reports", ())}
    public_reports = {row["id"]: row for row in public.get("reports", ())}
    local_versions = {row["id"]: row["revision"] for row in data.get("report_versions", ())}
    public_versions = {row["id"]: row["revision"] for row in public.get("report_versions", ())}
    newer_reports = {key for key in public_reports
                     if key not in local_reports or public_versions.get(key, 0) > local_versions.get(key, 0)}
    reports = {**local_reports, **{key: public_reports[key] for key in newer_reports}}
    history = _edition_index(data.get("report_history", ()), public.get("report_history", ()), "id")
    for report_id in sorted(reports, key=lambda key: (reports[key]["checked_on"], key), reverse=True):
        if re.fullmatch(r"[a-z0-9-]+", report_id):
            report = reports[report_id]
            local_revision = local_versions.get(report_id)
            revision = public_versions.get(report_id) if report_id in newer_reports else local_revision
            path = f"preview/{report_id}.html"
            editions = earlier(history.get(report_id, {}), revision, local_revision, path,
                               f"preview/history/{report_id}-r{{}}.html", "checked_on")
            for section in _report_sections(report):
                add(section, report["title"], path, report["checked_on"], editions,
                    report_id in public_reports, report_id in newer_reports)

    seen_articles = set()
    for snapshot in snapshots:
        for article in snapshot.get("newsroom", {}).get("articles", ()):
            article_id = article["id"]
            if article_id not in seen_articles and re.fullmatch(r"[a-z0-9-]+", article_id):
                seen_articles.add(article_id)
                add(_source_section(article), article["title"], f"preview/articles/{article_id}.html",
                    article["published_on"])

    local_sources = _read_json(site / "library.json", [])
    for item in _source_rows(local_sources, data.get("source_records", ()), public.get("source_records", ()),
                             *(snapshot.get("items", ()) for snapshot in snapshots)):
        date = item.get("published_at")
        basis = date[:10] if date else "발행일 미기재"
        source = item.get("publisher") or item.get("source")
        meta = f"{basis} · {source}" if source else basis
        rows[_source_section(item)]["sources"].append(_item(item["title"], item["url"], meta, external=True))

    sections = ['<p class="catalog-start">왼쪽 메뉴에서 주제를 선택하세요.</p>']
    for _, topics in MENU:
        for key, label in topics:
            groups = "".join(
                f'<section data-catalog-group><h2>{title}</h2><ul>{"".join(rows[key][kind])}</ul></section>'
                for kind, title in (("reports", "보고서·정리 자료"), ("sources", "수집한 원문")) if rows[key][kind]
            )
            search = ('<label class="catalog-search">이 주제에서 검색'
                      '<input type="search" placeholder="제목 또는 출처" data-catalog-search></label>'
                      '<p data-catalog-empty role="status" hidden>검색 결과가 없습니다.</p>')
            content = search + groups if groups else '<p>저장된 자료가 없습니다.</p>'
            sections.append(f'<section id="{key}" class="catalog-panel"><h1>{label}</h1>{content}</section>')
    publications = []
    for day in sorted(local_dates | remote_dates, reverse=True):
        href = href_for(f"archive/{day}/index.html", day in remote_dates)
        if href:
            publications.append((day + " 일일 브리핑", href))
    for report in sorted((site.parent / "reports").glob("????-W??.md"), reverse=True):
        if re.fullmatch(r"\d{4}-W\d{2}", report.stem) and report.is_file():
            href = quote(os.path.relpath(report, root).replace(os.sep, "/"), safe="/")
            publications.append((report.stem + " 주간 주거 보고서", href))
    return '<main class="catalog">' + "".join(sections) + '</main>', publications
