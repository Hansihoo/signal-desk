# Signal Desk

보고서 생산에 질문별 조사 계획·원문 근거·분석·집필·별도 검토가 추가됐다.
`research-plan`, `research-run`, `research-check`, `research-audit`의 사용과 비용 상한,
기존 문서의 검토 범위는 [보고서 생산 계약](docs/RESEARCH_PIPELINE.md)을 참고한다.
일반 수집·Pages 배포는 유료 모델을 호출하지 않는다.

사업기획 영역은 공개 공식 자료와 사내 작업 자료를 분리한다.
공개 목록은 `preview/business.html`, 사내 화면은 저장소 밖
`D:/3_codex_docs/SignalDesk/BusinessPlanning/index.html`이다.
조사 항목·주간 검토·입력 명령은 [사업기획 운영](docs/BUSINESS_PLANNING.md)을 참고한다.

Signal Desk is a local-first personal signal dashboard.

It collects updates Theo cares about, stores them in a searchable local database, and turns them into concise mobile briefings that Codex can explain later.

First MVP domain: **housing subscription and public rental notices** for Seoul and Gyeonggi.

Additional MVP domains now exist for weekly big news, AI developer news, and normalized career job briefings.

Public site: [Signal Desk](https://hansihoo.github.io/signal-desk/).

For another project, use the public [collection catalog](https://hansihoo.github.io/signal-desk/library.json)
for AI, general news and housing records, or [research data](https://hansihoo.github.io/signal-desk/research-data.json)
for reports, editions and model research. The [publishing guide](docs/PUBLISHING.md#reading-data-from-another-project)
lists the related endpoints and the local path for personal research.

AI research serves developers and managers learning to use AI and assessing changes
to products, organizations and the labor market. Agents follow [research operations](docs/AI_RESEARCH_OPERATIONS.md),
[the source catalog](docs/AI_RESEARCH_SOURCES.md) and [the review log](docs/ai/AI_RESEARCH_REVIEW_LOG.md).
These define proactive topic discovery, coverage gaps, source limits and separate
collection/review/publication dates. Broad source connections, common freshness
metadata and broad recurring execution remain implementation work; see [project status](PROJECT_STATUS.md).

The [curated main](https://hansihoo.github.io/signal-desk/preview/index.html)
now uses the 2026-10-09 reinforced editions of all20 authored reports and14 separate
model reading guides. Each explains a reader question, mechanisms or conditions,
a complete case and an application exercise. Independent agents read the changed
drafts, found substantive defects and rechecked the repairs. Imported model originals
stay preserved; each guide is pinned to the original document, assets and metadata.
[Repair, individual verdicts and verification limits](docs/RESEARCH_AUTHORING_REPAIR.2026-10-09.md).
GitHub Actions refreshes public sources daily at approximately 05:00 Asia/Seoul;
accumulated data and dated briefings are retained between runs. See [publishing operations](docs/PUBLISHING.md).

The public homepage is a multi-topic research library. Each topic has its own page;
add research areas and public RSS/Atom feeds in `config/research_topics.json`.
See [research hub and free hosting scope](docs/RESEARCH_HUB.md).

The research Home at `preview/index.html` starts with reviewed news articles, compact
tool releases and newly discovered source links. Six recent report/comparison updates
and the searchable report board remain below them. New-news articles and quantitative
reports have separate reading formats; see [newsroom operations](docs/NEWSROOM.md). Shared Home links return there from
reports, model documents and earlier editions. Registration/modification times
and content-review dates remain separate; rebuilding HTML does not refresh them.
See [the Home contract](docs/BRIEFING_TEMPLATE.md). Home and the corrected DevOps
edition were published on2026-10-12 through [Pages38187510657](https://github.com/Hansihoo/signal-desk/actions/runs/38187510657).

The public Home now grows to 1,400px, with company/topic exploration and a latest-news
rail on wide screens. Article readers and quantitative reports retain their existing
widths/formats. Published on 2026-10-15; hourly changed-only source discovery is active.
See [the publication receipt](docs/NEWSROOM_PUBLICATION.2026-10-15.md) and [newsroom operations](docs/NEWSROOM.md).

The **Developer Opportunities** topic currently provides an HTML outline with eight
categories and a downloadable report template. Real opportunity collection and verification
are deferred. See [scope and requirements](docs/OPPORTUNITIES.md).

The latest product direction broadens this to **development information**, with
opportunities as a subtopic. The curated homepage -> report -> official evidence
experience is implemented. Weekly changed-only development review remains planned;
the existing daily source refresh continues. See [research delivery analysis and
plan](docs/RESEARCH_EXPERIENCE_PLAN.md).

The [research homepage](https://hansihoo.github.io/signal-desk/preview/index.html)
and authored reports use the user-selected **HTML5 UP Editorial** design.
The main shows recent findings and an accumulating, searchable topic board. New
reviewed reports appear on publication; earlier documents remain addressable in
the [report history](https://hansihoo.github.io/signal-desk/preview/history/index.html).
See the [template contract](docs/BRIEFING_TEMPLATE.md).

Research content is independent of web design. `research-data --collect` refreshes
public sources and writes `data/research.json` without rendering webpages. Authored
reports are imported into SQLite with changed-only revisions; the representative
pair renders this structured content. See [data contract and workflow](docs/RESEARCH_DATA.md).

Development reports explain definitions, processes, examples and evidence in the
primary reading path, with optional deeper exercises in disclosures. The
[MCP Apps report](https://hansihoo.github.io/signal-desk/preview/mcp-apps-workflows.html)
connects the same comparison task across input, tool result and screen interaction.
This detail is stored as report data independently of HTML/CSS; conceptual examples
and editorial recommendations are distinguished from tested integrations.

The [hackathon learning report](https://hansihoo.github.io/signal-desk/preview/hackathon-tech-roadmap.html)
is nested under hackathons and includes a practice plan, a consistent date-filtering
example and official event evidence. Further technical reports cover document RAG,
voice architectures, agent evaluation and A2A connections. Parent topic filters
include all descendants. Closed events and residency restrictions are distinguished
from learning examples; dated conditions must be rechecked before participation.

Report comprehension was reviewed on 2026-10-08. The
[content audit](docs/RESEARCH_CONTENT_REVIEW.2026-10-08.md) records concrete defects
and each report's intended reader outcome. Future authors follow the
[writing guide](docs/RESEARCH_WRITING_GUIDE.md) and
[worked explanations](docs/RESEARCH_WRITING_EXAMPLES.md): write to resolve the
reader's question before extracting summaries and tables. The audit records the
earlier defects; [the subsequent repair](docs/RESEARCH_REPAIR.2026-10-08.md) records
the 20 revised editions and verification. Comprehension self-review is complete;
actual reader testing has not been performed.

The 2026-10-09 feedback still finds the prose difficult to learn from. Authors now
apply the project [research-teaching skill](skills/research-teaching/SKILL.md),
including prerequisite concepts, missing-evidence research and separate title/summary
and full-explanation reviews. [Skill comparison and application](docs/RESEARCH_TEACHING_SKILL.2026-10-09.md).

Future domains:

- jobs and hiring notices
- stocks and disclosures
- youth housing and public policy updates

## Current Capabilities

- Publish a searchable public-source dashboard and dated briefing archive with `publish`.
- Refresh on GitHub Actions and deploy through GitHub Pages; durable state lives in release snapshots.

- Collect Seoul/Gyeonggi housing notices from official public housing pages.
- Keep raw HTML snapshots for audit and parser recovery.
- Normalize notices into SQLite.
- Enrich cards from detail pages when official HTML exposes address, area, supply, eligibility, and schedule.
- Filter housing cards with an optional local profile so clearly impossible notices can be hidden before briefing.
- Search locally from Codex-friendly commands.
- Generate Markdown reports.
- Generate mobile HTML briefings.
- Export mobile PNG briefing images with a fixed width.
- Collect weekly big-news candidates, keep Korean briefing fields, and keep the article link on each card without showing source clutter.
- Collect AI developer news from famous LLM, AI platform, and open-source release sources.
- Generate a 3-page AI Developer Brief where cards show title/summary first and expand for impact, detail, action, and source link.
- Treat "이슈 뽑아줘" as a weekly AI issue pull using the `issues` command.
- Generate a tabbed mobile desk that separates important summaries, housing notices, and weekly big news.
- Import career job candidates into a normalized jobs table and render a concise mobile jobs tab.
- Fetch senior career job candidates from the Saramin Open API when `SIGNAL_DESK_SARAMIN_KEY` is configured.
- Run a self-review command before treating output as ready.

## Quick Start

```powershell
python -m housing_watch collect
python -m housing_watch search "서울 행복주택 청년" --limit 3
python -m housing_watch context "이번 주 서울 행복주택에서 볼 만한 공고" --limit 3
python -m housing_watch report
python -m housing_watch render
python -m housing_watch export-image --width 430 --height 1200
python -m housing_watch brief --limit 5 --width 390 --height 1500
python -m housing_watch news --source auto --limit 12 --width 645 --height 1500
python -m housing_watch issues --days 7 --limit 18 --per-page 6 --width 645 --height 1500
python -m housing_watch ai-news --limit 18 --per-page 6 --width 645 --height 1500
python -m housing_watch jobs --input config/jobs.example.json --no-image
python -m housing_watch desk --tab summary --width 645 --height 1500
python -m housing_watch desk --tab summary --profile "D:\path\to\profile.md" --width 645 --height 1500
python -m housing_watch review --width 390
python -m unittest discover -s tests
```

When a Saramin API key is configured:

```powershell
$env:SIGNAL_DESK_SARAMIN_KEY="..."
python -m housing_watch jobs --fetch saramin --no-image
```

Generated local outputs:

- DB: `data/housing_watch.sqlite`
- raw snapshots: `data/raw/`
- Markdown report: `reports/latest.md`
- full mobile HTML: `site/latest.html`
- full mobile image: `reports/latest.png`
- concise mobile HTML: `site/brief.html`
- concise mobile image: `reports/brief.png`
- tabbed desk HTML: `site/desk.html`
- selected-tab desk images: `reports/desk-summary.png`, `reports/desk-housing.png`, `reports/desk-weekly-news.png`, `reports/desk-jobs.png`
- weekly news raw snapshots: `data/raw/news/`
- AI developer briefing HTML: `site/ai-news.html`
- AI developer briefing images: `reports/ai-news-page1.png`, `reports/ai-news-page2.png`, `reports/ai-news-page3.png`
- AI developer news raw snapshots: `data/raw/ai_news/`
- `python -m housing_watch publish --collect` refreshes the public sources, Theo's
  saved model documents and the linked local HTML. Open `site/ai-news.html` for the
  three weekly issue tabs and the Theo library, or `site/preview/index.html` for
  the newsroom. This command builds local files. The weekly view uses publication
  dates (first discovery for undated items) before selecting cards. The Theo
  library keeps earlier reference documents with their own source dates.
- cumulative model comparison: `site/preview/ai-models.html` and `site/research/ai/models/index.html`
- model ledger JSON: `data/ai-models.json` (`python -m housing_watch ai-models --collect`)
- imported jobs raw snapshots: `data/raw/jobs/`

Generated files are ignored by git. Recreate them with the commands above.

### 개인 조사

이 채팅에 “○○을 조사해줘”라고 요청하면 Codex가 질문에 맞는 출처를 찾아 원문을 수집하고,
근거 구절과 답변을 연결해 HTML로 저장한다. 이전 질문을 다시 요청하면 출처와 결과를 갱신할 수 있다.
**우와앙아 리서치**는 `data/personal-research/index.html`에서 연다. **홈**은 GeekNews와 Hacker News의 최근 7일 글을 날짜별 최신순으로 보여준다. 출처별로 최대 10개가 표시되고, 상단에서 출처를 고를 수 있다. 왼쪽의 **개인**, **리서치**, **사업기획**에서 기존 보고서, 이전 판과 수집 원문을 주제별로 검색할 수 있다. **조사 기록**에서 개인 요청과 기회 브리핑을 열고, 아래 **발행 기록**에서 날짜별 일일 브리핑과 주간 주거 보고서를 확인한다. 작은 화면에서는 상단 **메뉴**로 탐색한다.

`python -m housing_watch personal-research --refresh-library`는 공개 자료 목록과 발행한 보고서·모델 원문·일일 브리핑의 색인을 가져온다. 같은 원문 URL은 로컬 자료를 우선 표시한다. 로컬에 저장된 판은 파일로 열고, 공개 저장소에만 있는 판은 해당 원격 페이지로 연결한다. 갱신 실패 시 마지막으로 확보한 공개 자료 목록을 계속 사용한다.
개인 자료는 프로젝트 안의 전용 SQLite와 폴더에 보관하며 Git과 공개 사이트 백업에서 제외된다.

Codex의 **Signal Desk 개인 기회 브리핑**은 한국시간 오전 7시마다 이 저장소에서 실행된다. 개인 화면의 **조사 기록**에서 `개인 기회 브리핑 | YYYY-MM-DD`를 열면 된다. 접수 중이고 저장된 경험과 맞는 이직·외주·사업 기회를 먼저 확인할 수 있다. 상세 필수조건이 확인되지 않은 항목은 조건 확인 대상으로 표시하고, 1인 AI 수익화 사례는 뒤에서 확인할 수 있다. 채용 탐색은 개인지식베이스의 등록 프로젝트와 구현 기록을 읽기 전용으로 조회하는 데서 시작한다. 프로젝트별 기능을 검색어로 바꾸고, 공고의 실제 업무와 직접 맞는 구현 경험 및 확인할 필수조건을 함께 표시한다. 기업 공식 채용 목록과 계열사 공고를 먼저 확인하고, 기업 기술 블로그·개발자 커뮤니티에서 발견한 단서는 공식 접수 경로까지 확인한다. 채용 플랫폼은 누락을 보완하는 데 사용한다. [확인할 출처](docs/AI_RESEARCH_SOURCES.md#개인-기회-브리핑의-채용-출처) 외주 프로젝트 정보는 공개 공고의 내용을 사용한다.

개인 기회 브리핑의 날짜 화면은 항목 제목만 표시하는 목차다. 상세 페이지에서 업무, 자격, 개인 적합도, 다음 행동과 원문을 읽고 목차로 돌아갈 수 있다. 수집 범위와 실패 내역은 출처 확인 기록에서 본다. 새 브리핑을 작성할 때는 항목마다 `--finding`을 사용한다. 답변 첫 줄은 `# 항목 제목`, 둘째 줄은 `지원·제안`, `개인 프로젝트`, `프로그램·사례`, `보류·종료` 중 하나로 작성한다. 본문 절은 `## 소제목`으로 열고, 수집한 원문을 추가할 때는 한 줄에 `근거 URL`을 붙인다.

커뮤니티를 갱신하면 홈에 들어올 새 영어 제목을 로컬에서 자동 번역한다. 번역 결과는 원문 URL, 제목, 모델 버전별로 개인 SQLite에 저장한다. `data/personal-research/community-translations.json`에 있는 검토된 제목은 자동 번역보다 우선한다. 제목에 마우스를 올리면 영어 원문을 볼 수 있고, 제목 링크는 해당 커뮤니티 글을 연다.

```powershell
python -m housing_watch personal-research --question "조사할 질문" --source "출처 제목" "https://example.org/source"
python -m housing_watch personal-research --question "조사할 질문" --finding "https://example.org/source" "저장된 원문의 실제 구절" "구절이 뒷받침하는 답변"
python -m housing_watch personal-research --question "조사할 질문" --refresh
python -m housing_watch personal-research --refresh-community
python -m housing_watch personal-research
```

다른 PC에서 번역 환경을 처음 설치할 때는 Python 3.11 이상으로 `python -m housing_watch.community_translation --install`을 실행한다. Windows에서 기본 Python이 3.8이면 `py -3.11 -m housing_watch.community_translation --install`을 쓴다. 설치 후에는 기존 갱신 명령으로 번역까지 처리한다. 개인용 비상업 번역 모델 NLLB-200과 실행 환경은 개인 저장 폴더의 `translation-runtime/`에 둔다. 모델 다운로드는 약 630MB다. [Meta NLLB-200 모델](https://huggingface.co/facebook/nllb-200-distilled-600M) · [로컬 실행용 모델 배포본](https://huggingface.co/mydubber-org/nllb-200-distilled-600M-ct2-int8)

출처 탐색은 채팅에서 진행한다. CLI로 질문만 등록하면 접수 상태가 되며, `--source`가 지정한 모든 원문을 수집한다.
수집기는 공개 HTML·텍스트·Markdown·JSON을 지원한다. 실패한 출처와 근거가 바뀐 답변은 결과 화면에서 확인할 수 있다.

Natural request shortcut:

- When Theo says `이슈 뽑아줘`, run `python -m housing_watch issues --days 7 --limit 18 --per-page 6 --width 645 --height 1500`.
- Report the grouped terminal summary and point to `site/ai-news.html` plus the generated page image.

## Repository Map

```text
AGENTS.md                Codex working rules for this repo
PROJECT_STATUS.md        Current feature progress ledger
config/sources.json      Enabled sources and interest scope
config/job_sources.json  Job source adapter defaults
config/jobs.example.json Example normalized jobs input
config/job_salary_estimates.example.json Example separate salary estimate mapping
housing_watch/           Current MVP Python package
tests/                   Parser, detail extraction, render, and review tests
docs/                    Architecture, handoff, roadmap, operations, data model
data/raw/.gitkeep        Placeholder for local raw snapshots
reports/.gitkeep         Placeholder for local reports/images
site/.gitkeep            Placeholder for local HTML output
```

## Documentation Index

- [AI model research](docs/AI_MODEL_RESEARCH.md): complete accumulating model comparison, changed-only refresh, official additions, new-model discovery and review rules.

- [Publishing and continuous collection](docs/PUBLISHING.md): GitHub Pages, daily refresh, archive, privacy, and recovery.

- [Handoff](docs/HANDOFF.md): where to start when another Codex resumes work.
- [Features](docs/FEATURES.md): what exists now and how each feature behaves.
- [Roadmap](docs/ROADMAP.md): planned expansion beyond housing notices.
- [Architecture](docs/ARCHITECTURE.md): pipeline shape and module responsibilities.
- [Data Model](docs/DATA_MODEL.md): SQLite fields and output contracts.
- [Operations](docs/OPERATIONS.md): commands, verification, and automation loop.
- [Sources](docs/SOURCES.md): current official sources and candidate sources.
- [MVP Goals](docs/MVP_GOALS.md): completion criteria for the housing MVP.
- [Tabbed Briefing](docs/TABBED_BRIEFING.md): mobile tabs and selected-tab image export.
- [Weekly News Tool Research](docs/NEWS_TOOLS_RESEARCH.md): researched tools for the future big-news tab.
- [Jobs Briefing](docs/JOBS_BRIEFING.md): job card field contract, import shape, and source strategy.

## Important Product Rule

Markdown and HTML are outputs. SQLite is the source of truth.

```text
sources
-> raw snapshots
-> normalized SQLite
-> search/context
-> report/HTML/image
-> Codex explanation
```

## Current Housing MVP Notes

Signal Desk currently focuses on Seoul and Gyeonggi housing notices.

The concise card should help Theo decide whether to open the official notice without asking follow-up questions. Each card attempts to show:

- status and D-day
- title
- address
- area in square meters and pyeong
- supply count
- price or `원문/PDF 확인`
- eligibility/conditions
- agency, category, region, and schedule
- a wider desk-only visual snapshot for location, area, supply, and price

Some official pages expose price only inside PDF/HWP files. In that case, Signal Desk does not guess; it marks the field as `원문/PDF 확인`.

Optional profile filtering:

- pass a local Markdown profile with `--profile`, or set `SIGNAL_DESK_PROFILE_PATH`,
- the repo does not store the profile file,
- the filter only hides clear mismatches, such as youth-housing income/asset limits, age-only targets, and household-type-only notices,
- ambiguous cases stay visible with a `프로필` note so Theo can ask Codex for follow-up.

## Current Jobs MVP Notes

The jobs tab is ready for normalized career postings.

It can also fetch live Saramin Open API candidates when `SIGNAL_DESK_SARAMIN_KEY` is set.

Each visible card shows:

- company name
- posting title
- work summary
- requirements
- preferred qualifications
- location
- 10-year salary estimate
- deadline
- link target

Salary is stored separately from the job posting as `salary_10y`; keep the research basis in `salary_basis`.

Saramin list results do not include full detailed duties/qualifications/preferred text, so the live adapter summarizes title, job code, keywords, experience, and education, then keeps the original posting link on the card.

## Requirements

- Python 3.8+
- Windows Edge or Chrome for image export
- No Python package dependencies for the current MVP
# Development research reports

Reviewed development information is published at
[Signal Desk](https://hansihoo.github.io/signal-desk/preview/index.html).
The first collection (2026-10-04) contains ten reports across development changes,
support/participation, and market/business information. Each links summary, sourced
data, conclusions, and official references. Data remains independent of HTML/CSS;
see [the content contract](docs/RESEARCH_DATA.md) for reviewed input batches and
stable report URLs. Existing daily source collection is separate from the planned
weekly deep review.

Model documents are accumulated in full, with source table controls and immutable editions. `model-pages --collect` discovers additional Theo model documents; daily05:00 source collection adds their pages. A current-chat daily05:00 agent checks official new models and writes/publishes new detailed research pages. See [AI model operations](docs/AI_MODEL_RESEARCH.md).


중요 도구·사건은 [발견·원문 검토·알림 운영](docs/SIGNAL_DISCOVERY.md)을 따른다. 수신 후보 보존과 화면 표시를 분리하고, 발견 출처 확대·업무 영향 우선순위·이전 판 검토·중복 방지 알림을 연결했다. 후보 목록 수집은 매일08:00 KST, 큰 사건을 포함한 원문 검토·알림은09:00 일일 브리핑으로 구분하며 시간별 확인·수시 알림은 중단했다.
