"""Local, source-bound pages for daily personal opportunities."""

from html import escape


PREFIX = "개인 기회 브리핑 | "
GROUPS = ("지원·제안", "개인 프로젝트", "프로그램·사례", "보류·종료")


def _study(finding, sources):
    lines = finding["answer"].splitlines()
    if len(lines) < 3 or not lines[0].startswith("# ") or lines[1] not in GROUPS:
        return None
    sections = []
    references = [finding["url"]]
    for line in lines[2:]:
        if line.startswith("## "):
            sections.append((line[3:], []))
        elif line.startswith("근거 ") and line[3:] in sources:
            references.append(line[3:])
        elif line.strip() and sections:
            sections[-1][1].append(line)
    if not any(paragraphs for _, paragraphs in sections):
        return None
    return lines[0][2:].strip(), lines[1], sections, dict.fromkeys(references)


def _back(href, label):
    return f'<header class="report-back"><a href="{href}">‹ {label}</a></header>'


def _source_link(url, title):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(title)}</a>'


def render(entry, sources, findings, root, css, page, write, source_rows, good):
    name = entry["id"]
    home = name + ".html"
    audit = name + "-sources.html"
    day = entry["question"][len(PREFIX):]
    groups = {group: [] for group in GROUPS}
    studies = {}
    for key, finding in findings.items():
        study = _study(finding, sources)
        if study:
            title_key = study[0].casefold()
            first_key = studies[title_key][0] if title_key in studies else key
            studies[title_key] = (first_key, finding, study)
    for key, finding, study in studies.values():
        title, group, sections, urls = study
        href = f"{name}-{key}.html"
        groups[group].append((href, title))
        primary = sources[finding["url"]]
        fresh = primary["status"] in good and primary["document"]["content_hash"] == finding["hash"]
        revision = "" if fresh else '<p class="opportunity-note">이전 원문 기준 · 재확인 필요</p>'
        content = "".join(
            f'<section><h2>{escape(heading)}</h2>'
            + "".join(f'<p>{escape(paragraph)}</p>' for paragraph in paragraphs)
            + '</section>' for heading, paragraphs in sections if paragraphs
        )
        refs = "".join(f'<li>{_source_link(url, sources[url]["title"])}</li>' for url in urls)
        body = (
            _back(home, "브리핑 목차")
            + f'<main class="opportunity"><article><header><p class="opportunity-label">{group} · {escape(day)} 조사</p>'
            f'<h1>{escape(title)}</h1></header>{revision}{content}'
            '<section class="opportunity-evidence"><h2>공개 원문</h2>'
            f'<ul>{refs}</ul><blockquote>{escape(finding["excerpt"])}</blockquote></section></article></main>'
        )
        write(root / href, page(title, body, css, "opportunity-page"))

    if not any(groups.values()):
        return None
    notes = "".join(
        f'<p>{escape(finding["answer"])}</p>'
        for finding in findings.values()
        if finding["answer"].startswith(("출처 상태.", "발견 경로.", "사업 출처."))
    )
    scope = f'<section><h2>확인 범위</h2>{notes}</section>' if notes else ""
    audit_body = (
        _back(home, "브리핑 목차")
        + '<main class="opportunity report"><h1>출처 확인 기록</h1>'
        f'<p>{escape(day)} 조사</p>{scope}'
        f'<section><h2>수집 결과</h2><ol>{source_rows}</ol></section></main>'
    )
    write(root / audit, page("출처 확인 기록", audit_body, css, "opportunity-page"))
    navigation = "".join(
        f'<section><h2>{group}</h2><ul>'
        + "".join(f'<li><a href="{href}">{escape(title)} <span aria-hidden="true">›</span></a></li>'
                  for href, title in items)
        + '</ul></section>' for group, items in groups.items() if items
    )
    return (
        f'<main class="opportunity"><header><p class="opportunity-label">{escape(day)}</p>'
        '<h1>개인 기회 브리핑</h1></header>'
        f'<nav class="opportunity-nav" aria-label="항목별 상세 페이지">{navigation}</nav>'
        f'<p class="opportunity-note"><a href="{audit}">출처 확인 기록</a></p></main>'
    )
