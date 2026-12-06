import html
import json
import re
from datetime import timedelta
from pathlib import Path

from .ai_news import categorize_ai_news, summarize_ai_news
from .db import ensure_news_schema
from .model_research import SOURCE_ID as THEO_RESEARCH
from .research_topics import public_url
from .signal_review import canonical_url
from .timeutil import iso_utc, now_utc


PAGE_DEFINITIONS = [
    ("모델/플랫폼", ["LLM 모델", "API/플랫폼"]),
    ("개발/오픈소스", ["AI 개발", "오픈소스"]),
    ("연구/흐름", ["연구", "안전", "시장/정책"]),
]


def _brief_candidates(conn, days):
    ensure_news_schema(conn)
    query = "SELECT * FROM news_items WHERE source_id GLOB 'ai_*' AND source_id != ?"
    params = [THEO_RESEARCH]
    if days:
        now = now_utc()
        # A missing publication date can only qualify on first discovery.
        query += """ AND julianday(COALESCE(NULLIF(published_at, ''), first_seen_at))
                     BETWEEN julianday(?) AND julianday(?)"""
        params.extend([(now - timedelta(days=days)).isoformat(), now.isoformat()])
    query += " ORDER BY score DESC, julianday(published_at) DESC, id DESC"
    rows = [_enrich_item(dict(row)) for row in conn.execute(query, params)]
    primary = {"official", "official/community", "open-source"}
    rows.sort(key=lambda item: (not item["published_at"], item["_payload"].get("source_tier") not in primary))
    reviews = _current_reviews(conn)
    seen = set()
    seen_events = set()
    candidates = []
    for item in rows:
        try:
            url = canonical_url(item["url"])
        except ValueError:
            continue
        if url in seen:
            continue
        seen.add(url)
        review = reviews.get(url)
        if review:
            if review["decision"] in ("duplicate", "out_of_scope"):
                continue
            event = (review["event_key"], review["event_change"])
            if review["decision"] == "important":
                if event in seen_events:
                    continue
                seen_events.add(event)
            item["_review"] = review
        if item["category"] == "에이전트 소식":
            item["category"] = ("AI 개발" if item["_payload"].get("news_kind") == "release"
                                else categorize_ai_news(item["title"]))
        candidates.append(item)
    return candidates


def render_ai_news_html(conn, output_path="site/ai-news.html", per_page=6, max_width=645, active_page=1,
                        days=None, limit=None):
    per_page = max(1, int(per_page or 1))
    active_page = min(3, max(1, int(active_page or 1)))
    days = max(1, int(days)) if days else None
    pages = build_ai_news_pages(_brief_candidates(conn, days), per_page, limit)
    output = Path(output_path)
    research = conn.execute("SELECT * FROM news_items WHERE source_id=? ORDER BY published_at DESC, title",
                            (THEO_RESEARCH,))
    research_links = _research_links(research, output.parent)
    html_text = _html_page(pages, per_page, max_width, active_page, days, research_links,
                           (output.parent / "preview/news.html").is_file())
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html_text, encoding="utf-8")
    return str(output)


def _current_reviews(conn):
    tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {"signal_candidates", "signal_reviews"} <= tables:
        return {}
    rows = conn.execute("""
        SELECT c.url, r.document FROM signal_reviews r JOIN signal_candidates c
          ON c.id=r.candidate_id AND c.fingerprint=r.fingerprint
        ORDER BY r.reviewed_at, r.id
        """)
    return {url: json.loads(document) for url, document in rows}


def format_ai_issue_summary(conn, limit=18, days=7, per_page=None):
    limit = max(1, int(limit or 1))
    days = max(1, int(days or 1))
    pages = build_ai_news_pages(_brief_candidates(conn, days), limit if per_page is None else max(1, per_page), limit)
    count = sum(len(page["items"]) for page in pages)
    lines = ["최근 %d일 AI 이슈 %d건" % (days, count)]
    for page in pages:
        selected = page["items"]
        if not selected:
            continue
        lines.append("")
        lines.append("%d. %s" % (page["number"], page["title"]))
        for item in selected:
            lines.append(
                "- [%s] %s - %s"
                % (
                    item.get("category") or "AI",
                    item.get("title_ko") or item.get("title") or "",
                    _short_text(item.get("summary_ko") or "", 120),
                )
            )
    return "\n".join(lines)


def build_ai_news_pages(items, per_page=6, limit=None):
    pages = [{"number": index, "title": title, "categories": categories, "items": []}
             for index, (title, categories) in enumerate(PAGE_DEFINITIONS, start=1)]
    by_category = {category: page for page in pages for category in page["categories"]}
    remaining = per_page * len(pages) if limit is None else max(1, limit)
    represented = set()
    deferred = []
    for item in items:
        page = by_category.get(item.get("category"))
        if not page or len(page["items"]) >= per_page:
            continue
        source = (page["number"], item.get("source_name") or item.get("source_id"))
        if source in represented:
            deferred.append((page, item))
            continue
        represented.add(source)
        page["items"].append(item if "_payload" in item else _enrich_item(item))
        remaining -= 1
        if not remaining:
            return pages
    for page, item in deferred:
        if len(page["items"]) < per_page:
            page["items"].append(item if "_payload" in item else _enrich_item(item))
            remaining -= 1
            if not remaining:
                break
    return pages


def _research_links(rows, output_dir):
    links = []
    for row in rows:
        payload = _enrich_item(dict(row))["_payload"]
        url = public_url(row["url"])
        if not url:
            continue
        slug = row["external_id"]
        local = "preview/model-guides/%s.html" % slug
        archived = re.fullmatch(r"[a-z0-9][a-z0-9-]{0,95}", slug) and (output_dir / local).is_file()
        original = ' · <a href="%s">Theo 원문</a>' % html.escape(url, quote=True) if archived else ''
        links.append('<li><a href="%s">%s</a><small>%s · 자료 수정 %s · 원자료 기준 %s%s</small></li>' % (
            html.escape(local if archived else url, quote=True), html.escape(row["title"]),
            html.escape(payload.get("upstream_category") or "Theo 자료"),
            html.escape(payload.get("updated_at") or "미표기"),
            html.escape(payload.get("reference_date") or "미표기"), original))
    return links


def _html_page(pages, per_page, max_width, active_page, days, research, newsroom):
    page_buttons = "\n".join(_page_button(page, active_page) for page in pages)
    page_sections = "\n".join(_page_section(page, active_page) for page in pages)
    total = sum(len(page["items"]) for page in pages)
    generated_at = iso_utc()
    return """<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AI Developer Brief</title>
  <style>
    :root {{
      --ink: #101828;
      --muted: #667085;
      --bg: #f5f7fb;
      --panel: #ffffff;
      --line: #d8e0ea;
      --blue: #1d4ed8;
      --green: #047857;
      --amber: #b45309;
      --red: #b42318;
      --chip: #eef4ff;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans KR", sans-serif;
      letter-spacing: 0;
    }}
    .frame {{
      width: min(100%, {max_width}px);
      max-width: {max_width}px;
      min-height: 100vh;
      margin: 0;
      padding: 18px 16px 22px;
      overflow: hidden;
    }}
    header {{
      padding: 2px 0 14px;
    }}
    .kicker {{
      color: var(--blue);
      font-size: 12px;
      font-weight: 850;
    }}
    h1 {{
      margin: 5px 0 8px;
      font-size: 27px;
      line-height: 1.16;
      letter-spacing: 0;
    }}
    .lead {{
      margin: 0;
      color: var(--muted);
      font-size: 12px;
      line-height: 1.5;
      overflow-wrap: anywhere;
    }}
    .metrics {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
      margin: 14px 0 12px;
    }}
    .metric {{
      min-height: 58px;
      padding: 10px 8px;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
    }}
    .metric b {{
      display: block;
      font-size: 21px;
      line-height: 1;
    }}
    .metric span {{
      display: block;
      margin-top: 6px;
      color: var(--muted);
      font-size: 11px;
      white-space: nowrap;
    }}
    .page-nav {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 7px;
      margin: 0 0 13px;
    }}
    .page-nav button {{
      min-height: 38px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--panel);
      color: var(--muted);
      font: inherit;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}
    .page-nav button.is-active {{
      border-color: #b7cdfc;
      background: var(--chip);
      color: var(--blue);
    }}
    .page {{
      display: none;
    }}
    .page.is-active {{
      display: block;
    }}
    .page-title {{
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px;
      margin: 0 0 9px;
    }}
    .page-title h2 {{
      margin: 0;
      font-size: 16px;
      line-height: 1.3;
      letter-spacing: 0;
    }}
    .page-title span {{
      color: var(--muted);
      font-size: 11px;
      white-space: nowrap;
    }}
    details.news-card {{
      margin: 0 0 9px;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
    }}
    details.news-card[open] {{
      border-color: #b7cdfc;
    }}
    summary {{
      display: block;
      padding: 12px;
      cursor: pointer;
      list-style: none;
    }}
    summary::-webkit-details-marker {{
      display: none;
    }}
    .headline-row {{
      display: flex;
      align-items: center;
      gap: 7px;
      margin-bottom: 8px;
    }}
    .category {{
      display: inline-block;
      max-width: 120px;
      padding: 4px 7px;
      border-radius: 999px;
      background: #ecfdf3;
      color: var(--green);
      font-size: 11px;
      font-weight: 850;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}
    .source {{
      color: var(--muted);
      font-size: 11px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }}
    h3 {{
      margin: 0;
      font-size: 15px;
      line-height: 1.35;
      letter-spacing: 0;
      overflow-wrap: anywhere;
      word-break: normal;
    }}
    .summary-text {{
      margin: 8px 0 0;
      color: #344054;
      font-size: 12px;
      line-height: 1.48;
      overflow-wrap: anywhere;
    }}
    .detail {{
      padding: 0 12px 12px;
      border-top: 1px solid #edf2f7;
    }}
    .detail-row {{
      display: grid;
      grid-template-columns: 74px 1fr;
      gap: 9px;
      padding-top: 10px;
      font-size: 12px;
      line-height: 1.45;
    }}
    .detail-row b {{
      color: var(--muted);
      font-weight: 800;
    }}
    .detail-row span {{
      overflow-wrap: anywhere;
    }}
    .source-link {{
      display: inline-flex;
      align-items: center;
      min-height: 30px;
      margin-top: 11px;
      color: var(--blue);
      font-size: 12px;
      font-weight: 850;
      text-decoration: none;
    }}
    .empty {{
      margin: 0;
      padding: 14px 12px;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      color: var(--muted);
      font-size: 12px;
      line-height: 1.5;
    }}
    .reading-nav {{ display: flex; flex-wrap: wrap; gap: 6px 18px; margin: 10px 0; }}
    .reading-nav a, .research a {{ color: var(--blue); }}
    .reading-nav a {{ font-size: 13px; }}
    .research {{ margin: 20px 0 12px; border-top: 1px solid var(--line); }}
    .research h2 {{ font-size: 16px; margin: 14px 0; }}
    .research ul {{ padding-left: 20px; margin: 0; }}
    .research li {{ margin-bottom: 14px; overflow-wrap: anywhere; }}
    .research small {{ display: block; color: var(--muted); margin-top: 3px; }}
    footer {{
      margin-top: 12px;
      color: var(--muted);
      font-size: 10px;
      line-height: 1.45;
      overflow-wrap: anywhere;
    }}
  </style>
</head>
<body>
  <main class="frame">
    <header>
      <div class="kicker">Signal Desk</div>
      <h1>AI Developer Brief</h1>
      <p class="lead">{range_label} · 모델 발표, 개발 도구 업데이트와 연구 소식</p>
      <nav class="reading-nav" aria-label="관련 자료">{reading_links}</nav>
    </header>
    <div class="metrics">
      <div class="metric"><b>3</b><span>페이지</span></div>
      <div class="metric"><b>{per_page}</b><span>페이지당</span></div>
      <div class="metric"><b>{total}</b><span>표시 항목</span></div>
    </div>
    <nav class="page-nav" aria-label="AI news pages">
      {page_buttons}
    </nav>
    {page_sections}
    <section class="research" id="theo-research"><h2>Theo 모델·벤치마크 자료</h2>{research_section}</section>
    <footer>{range_label}<br>생성시각: {generated_at}</footer>
  </main>
  <script>
    (function () {{
      var buttons = document.querySelectorAll("[data-page-button]");
      var pages = document.querySelectorAll("[data-page]");
      function activate(page) {{
        buttons.forEach(function (button) {{
          var selected = button.getAttribute("data-page-button") === page;
          button.classList.toggle("is-active", selected);
          button.setAttribute("aria-selected", selected ? "true" : "false");
        }});
        pages.forEach(function (section) {{
          section.classList.toggle("is-active", section.getAttribute("data-page") === page);
        }});
      }}
      buttons.forEach(function (button) {{
        button.addEventListener("click", function () {{
          activate(button.getAttribute("data-page-button"));
        }});
      }});
    }})();
  </script>
</body>
</html>
""".format(
        max_width=max_width,
        per_page=per_page,
        total=total,
        page_buttons=page_buttons,
        page_sections=page_sections,
        range_label=html.escape("최근 %d일" % days if days else "저장된 AI 이슈"),
        reading_links=('<a href="#theo-research">Theo 자료 %d건</a>' % len(research))
                      + ('<a href="preview/news.html">한국어 뉴스룸</a>' if newsroom else ''),
        research_section=("<ul>%s</ul>" % "".join(research) if research else '<p class="empty">저장된 Theo 자료가 없습니다.</p>'),
        generated_at=html.escape(generated_at),
    )


def _page_button(page, active_page):
    active = page["number"] == active_page
    return '<button class="%s" type="button" data-page-button="%d" aria-selected="%s">%d. %s</button>' % (
        "is-active" if active else "",
        page["number"],
        "true" if active else "false",
        page["number"],
        html.escape(page["title"]),
    )


def _page_section(page, active_page):
    cards = "\n".join(_news_card(item) for item in page["items"])
    if not cards:
        cards = '<p class="empty">아직 이 페이지에 표시할 AI 소식이 없습니다.</p>'
    active = " is-active" if page["number"] == active_page else ""
    return """<section class="page{active}" data-page="{number}">
  <div class="page-title">
    <h2>{title}</h2>
    <span>{count}개</span>
  </div>
  {cards}
</section>""".format(
        active=active,
        number=page["number"],
        title=html.escape(page["title"]),
        count=len(page["items"]),
        cards=cards,
    )


def _news_card(item):
    payload = item.get("_payload", {})
    review = item.get("_review", {})
    review_labels = {"important": "중요", "already_known": "기존 소식", "duplicate": "중복",
                     "out_of_scope": "범위 밖", "follow_up": "후속 확인", "unconfirmed": "미확인"}
    status = ("원문 검토 · %s · %s" % (review_labels[review["decision"]], _date_label(review["reviewed_at"]))
              if review else "원문 검토 기록 없음")
    detail = payload.get("detail") or "원문을 열어 자세한 변경 범위를 확인하세요."
    summary = item.get("summary_ko") or ""
    if summary == summarize_ai_news(item["title"], detail, item["category"], item.get("source_name")):
        summary = payload.get("detail") or ""
    if summary.startswith("원문 요약이 짧습니다."):
        summary = ""
    impact = payload.get("developer_impact") or "개발 흐름과 기술 선택에 참고할 만한 신호입니다."
    action = payload.get("action_needed") or "원문과 관련 릴리스 노트를 확인하세요."
    source = item.get("source_name") or "-"
    date = _date_label(item["published_at"]) if item.get("published_at") else "발표일 미상 · 최초 수집 " + _date_label(item.get("first_seen_at"))
    return """<details class="news-card">
  <summary>
    <div class="headline-row"><span class="category">{category}</span><span class="source">{source} · {date}</span></div>
    <h3>{title}</h3>
    {summary}
  </summary>
  <div class="detail">
    <div class="detail-row"><b>검토 상태</b><span>{status}</span></div>
    <div class="detail-row"><b>영향</b><span>{impact}</span></div>
    <div class="detail-row"><b>상세</b><span>{detail}</span></div>
    <div class="detail-row"><b>확인</b><span>{action}</span></div>
    <a class="source-link" href="{url}">원문 보기</a>
  </div>
</details>""".format(
        category=html.escape(item.get("category") or "AI"),
        source=html.escape(source),
        date=html.escape(date),
        title=html.escape(item.get("title_ko") or item.get("title") or ""),
        summary=('<p class="summary-text">%s</p>' % html.escape(_short_text(review.get("summary") or summary, 180))
                 if review.get("summary") or summary else ''),
        status=html.escape(status),
        impact=html.escape(review.get("impact") or impact),
        detail=html.escape(_short_text(detail, 520)),
        action=html.escape(action),
        url=html.escape(item.get("url") or "#", quote=True),
    )


def _enrich_item(item):
    enriched = dict(item)
    try:
        payload = json.loads(item.get("raw_payload") or "{}")
    except (TypeError, ValueError):
        payload = {}
    enriched["_payload"] = payload if isinstance(payload, dict) else {}
    return enriched


def _date_label(value):
    value = value or ""
    if not value:
        return "-"
    return value[:10]


def _short_text(value, max_len):
    value = value or ""
    if len(value) <= max_len:
        return value
    return value[: max_len - 3].rstrip() + "..."
