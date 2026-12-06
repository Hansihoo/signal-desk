"""Read-only navigation into existing Signal Desk exports."""

import json
import os
import re
from html import escape
from urllib.parse import quote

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


def _saved_snapshots(site):
    entries = sorted(_read_json(site / "archive/index.json", []), key=lambda item: item["date"], reverse=True)
    for item in entries:
        date = item["date"]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            yield _read_json(site / "archive" / date / "briefing.json", {})


def _source_rows(data, snapshots):
    targets = {}
    batches = [data.get("source_records", ()), *(snapshot.get("items", ()) for snapshot in snapshots)]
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


def render(root):
    """Show current and archived material under the topics used by the local reader."""
    site = root.parent.parent / "site"
    data = _read_json(site / "research-data.json", {})
    reports = sorted(data.get("reports", ()), key=lambda report: (report["checked_on"], report["id"]), reverse=True)
    snapshots = list(_saved_snapshots(site))
    rows = {key: {"reports": [], "sources": []} for _, topics in MENU for key, _ in topics}

    def local_href(path):
        target = site / path
        if target.is_file():
            return quote(os.path.relpath(target, root).replace(os.sep, "/"), safe="/")
        return ""

    def add(section, title, path, date="", editions=()):
        href = local_href(path)
        if href:
            rows[section]["reports"].append(_item(title, href, date, editions=editions))

    history = {}
    for edition in sorted(data.get("report_history", ()), key=lambda row: row["revision"], reverse=True):
        key, revision = edition["id"], edition["revision"]
        if re.fullmatch(r"[a-z0-9-]+", key) and isinstance(revision, int):
            url = local_href(f"preview/history/{key}-r{revision}.html")
            if url:
                date = edition["document"]["checked_on"]
                history.setdefault(key, []).append((f"{date} · {revision}차", url))

    add("models", "주요 LLM·코딩 모델 통합 비교", "preview/ai-models.html", "원본 통합표")
    add("models", "Theo 원문과 모델별 가이드", "preview/ai-model-guides.html", "조사 원문")
    for model in data.get("model_pages", {}).get("pages", ()):
        slug = model["slug"]
        if re.fullmatch(r"[a-z0-9-]+", slug):
            doc = model["document"]
            add("models", doc["title"], f"preview/model-guides/{slug}.html", doc.get("updated_on", "Theo 원문"))

    for report in reports:
        report_id = report["id"]
        if re.fullmatch(r"[a-z0-9-]+", report_id):
            for section in _report_sections(report):
                add(section, report["title"], f"preview/{report_id}.html", report["checked_on"],
                    history.get(report_id, ()))

    seen_articles = set()
    for snapshot in snapshots:
        for article in snapshot.get("newsroom", {}).get("articles", ()):
            article_id = article["id"]
            if article_id not in seen_articles and re.fullmatch(r"[a-z0-9-]+", article_id):
                seen_articles.add(article_id)
                add(_source_section(article), article["title"], f"preview/articles/{article_id}.html",
                    article["published_on"])

    for item in _source_rows(data, snapshots):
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
    return '<main class="catalog">' + "".join(sections) + '</main>'
