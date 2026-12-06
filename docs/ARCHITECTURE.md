# Architecture

## Question-led report generation and quality gates

`research_workflow` adds optional method selection/question planning, bounded original
collection, analysis, report-v1 writing, isolated first-screen/body review and issue-based
research/analysis/writing retries. `research_provider` supplies an opt-in Responses API
adapter; ordinary collection/publish never calls it. Evidence/claim/review metadata lives
outside report v1. New publication batches may bind an immutable quality sidecar, validated
before transaction commit. Previous batches remain legacy, not retroactively approved.
See [the executable research contract](RESEARCH_PIPELINE.md) for data tables, budgets,
CLI compatibility, source dates and semantic verification limits.

## Model reading guides bound to original editions

The14 learning companions are ordinary validated report v1 documents imported by
the publication manifest into SQLite report revisions. `config/model_learning_links.json`
only maps source slug, report ID and original content hash; it does not store a second
copy of research prose. `model_pages_view` matches the same whole-document hash used by
`model_pages.upsert_pages` (HTML, shared assets and metadata) before showing an inline
companion in the original wrapper. Mismatched current originals show a stale notice
and the guide's historical original link where available. Historical wrappers only
link the matching guide, and missing guides generate no broken link. Source documents,
their dates and sandboxed iframe behavior stay intact. Additional authored guide pages
count as pages; model observations and historical editions do not. See
[the authoring repair record](RESEARCH_AUTHORING_REPAIR.2026-10-09.md).

## Personal investigations

Personal investigations use the `personal-research` CLI before public configuration or
database initialization. Source discovery is performed for the named question in the
Codex chat. The command reuses `research_workflow.collect_originals`. The dark shell
follows the [Signal Desk capture in Theo Git](https://github.com/theo-s-han/research-analysis/blob/993d22166c36a4f0123c314eaaba52f1111166ef/content/agent-work-system/assets/media/signal-desk-model-library.png).
The sidebar exposes Personal, Research, and Business Planning as peer groups.
Investigation history is a secondary link at the bottom. Saved question titles
appear in the right-hand investigation index.
The home uses the configured GeekNews, Hacker News RSS and HNRSS newest feeds.
Explicit `--refresh-community` reuses the agent-news collector against the private
database and raw folder. Rendering merges dated posts from the last seven days into
one newest-first timeline, grouped by Korean calendar day. It takes up to ten posts
per community and filters that list by source. Failed feeds retain saved entries.
The collection status disclosure shows the last successful fetch and any failure.
Before writing the home, the renderer translates uncached English titles that will
appear in the timeline. A subprocess runs the installed NLLB-200 model on CPU inside
the personal store, independent of the main Python environment. Its SQLite cache
keys translations by canonical source URL, exact title and model revision. Matching reviewed
titles in `community-translations.json` take precedence. If translation fails,
the home displays the original title and a status. Links still open the original
discussion or post.
우와앙아 리서치 indexes local `site/library.json`, `site/research-data.json` and dated
briefings. `--refresh-library` fetches the existing Pages collection catalog, archive index,
and report/model metadata into `data/personal-research/public-library.json`. A successful
refresh replaces that cache under the reader's write lock. A failed refresh keeps the saved
catalog in use. The view merges sources by canonical URL, prefers current local metadata
for duplicate sources, and links to the exact local or published edition. Earlier report
and model editions open from the parent row. Topic search matches titles and source labels.
The `#investigations` route lists personal records and links to dated public or locally
saved briefings in a publication section. Embedded and standalone investigations return there.
Its SQLite database, source snapshots, index and offline result pages
reside in the Git-ignored `data/personal-research/` directory. Daily opportunity briefings with structured findings render a title-only index, standalone item pages, and a source-check page. Findings link to source
excerpts and acquisition hashes. A failed refresh retains the last successful text and
marks earlier findings for rechecking. Public snapshots select other paths and refuse a
database containing `personal_requests`.

## Business working-data boundary

Public business reports follow the existing validated report → SQLite revisions →
Editorial Pages pipeline. `business-private` branches before public config/DB setup,
using an external non-Git workspace, separate `business.sqlite3` and local HTML.
Confidential records have a different schema, changed-only revisions, and no public
export integration. Public state backup refuses private business tables. See
[BUSINESS_PLANNING.md](BUSINESS_PLANNING.md) for the operational source of truth.

## Intent

Broad AI research scope, source discovery and provenance meanings are defined in
[research operations](AI_RESEARCH_OPERATIONS.md) and [the source catalog](AI_RESEARCH_SOURCES.md).
These are agent documentation, not collector configuration. Existing normalized
SQLite storage and report v1 remain unchanged. Common per-source collection/review
metadata requires a compatible storage/export/render change before implementation;
manual checks currently belong in [the review log](ai/AI_RESEARCH_REVIEW_LOG.md).

Signal Desk is a local-first research pipeline. It prepares important updates before Theo asks Codex questions.

The first implemented domain is housing notices. The architecture should stay broad enough for jobs, IT news, stocks, and policy updates.

The source of truth is SQLite, not Markdown.

```text
Official sources / fixed watches / future APIs
  -> source adapters
  -> raw snapshots
  -> normalized SQLite items
  -> search/context commands
  -> Markdown report
  -> mobile HTML briefing
  -> optional PNG export
```

## Core Design

### Source Adapters

Each source adapter fetches one source and normalizes rows into a shared item shape.

Current adapter:

- `seoul_housing_table`: parses Seoul Housing Portal table pages for LH/SH notices.
- `weekly_news`: tries GDELT DOC 2.0, then falls back to Korean Google News RSS for weekly big-news candidates.
- `ai_news`: collects AI developer news from RSS/Atom feeds and a Google News AI search fallback.
- `model_research`: imports Theo's public model catalog into AI source records, preserving source dates/hashes and canonical slugs. Collection is separate from authored-report review; see `AI_MODEL_RESEARCH.md`.
- `model_ledger`: imports the full comparison table and seven shared data assets into current observations, immutable revisions and sync runs. Independent suites/settings stay separate; changed-only upserts retain absent records. Officially reviewed additions survive upstream refreshes. `model_ledger_view` renders the native research explorer from SQLite exports.
- `manual_jobs_json`: imports normalized career job candidates from JSON until API/company adapters are added.
- `jobs_saramin`: fetches senior career job candidates from Saramin Open API when `SIGNAL_DESK_SARAMIN_KEY` is configured.

Future adapters:

- `lh_openapi`: public data API for LH notices.
- `myhome_openapi`: public housing recruitment notices from MyHome.
- `changedetection_webhook`: changes detected from pages without stable APIs.
- `n8n_webhook`: records pushed from n8n workflows.
- `rss_reader_import`: entries imported from Miniflux/FreshRSS/Newscope-style source managers.
- `jobs_worknet`, `jobs_company_careers`: future job source adapters that should emit the existing `job_items` shape.
- `news_rss`: future IT/news RSS source adapter.
- `opendart`: future Korean disclosure source adapter.

### Storage

`data/housing_watch.sqlite` stores the current MVP data:

- `items`: normalized notices.
- `news_items`: normalized weekly big-news candidates.
- `news_items` rows with `ai_` source ids: normalized AI developer news candidates.
- `job_items`: normalized career job candidates with Theo-facing card fields and salary estimate fields.
- `raw_snapshots`: fetch metadata and raw snapshot paths.
- `items_fts`: optional FTS5 search index when SQLite supports it.

Markdown and HTML are regenerated from the database.

### Search

Search is hybrid:

- SQLite FTS5 when available.
- Lightweight semantic scoring based on token overlap and Korean character n-grams.

The semantic-lite scorer is intentionally dependency-free. Later, it can be replaced or supplemented with embeddings.

### Reporting

Reports are derived outputs:

- `reports/YYYY-WW.md`: weekly Markdown report.
- `reports/latest.md`: latest Markdown report copy.
- `site/latest.html`: mobile-first visual briefing.
- `reports/latest.png`: optional screenshot output.
- `site/brief.html`: concise mobile briefing for sharing.
- `reports/brief.png`: concise mobile image capped to the requested width.
- `site/desk.html`: tabbed mobile desk with important summary, housing, and future weekly news tabs.
- `reports/desk-*.png`: selected-tab screenshots for mobile sharing, including `desk-jobs.png`.
- `site/ai-news.html`: 3-page expandable AI Developer Brief.
- `reports/ai-news-page*.png`: selected AI briefing page screenshots.

### Review Loop

`python -m housing_watch review --width 390` checks whether the generated data and concise briefing are ready to share.

The review command intentionally focuses on operational quality:

- local DB has items,
- active notices exist,
- official links are present,
- concise HTML has a mobile viewport and max-width,
- long text has wrapping protection,
- concise card count stays small,
- PNG width does not exceed the mobile delivery width.

## Why This Shape

This follows the same broad pattern used by RSS readers, monitoring systems, and AI news curators:

```text
fetch -> normalize -> persist -> classify/search -> render/deliver
```

It keeps each piece replaceable. For example, n8n can later handle collection while this project keeps storage, search, and reporting.

## Public publishing and persistence

`research_topics.py` loads the topic registry from `config/research_topics.json` and
dispatches existing collectors or generic RSS/Atom feeds. The homepage is an all-topic
library; `research/<id>/index.html` provides independent topic pages. Public export uses
stable topic IDs and labels. Generic feeds store excerpts without AI-specific interpretation.
News deduplication uses explicit source groups to preserve repeated titles across topics.
Daily snapshots retain their original catalog as well as records; older JSON stays unchanged.

The public shell is split into `public_site.html`, `public_site.css`, and `public_site.js`.
Its left outline navigates main, topic, category, and source-note document views. Categories
and report IDs use query parameters on existing topic pages, avoiding an HTML file per record.
Archived query routes render only saved items. Shared assets use relative root paths and
content-hash cache keys. Review/conclusion document sections are pending placeholders.

Topics may use `collector: planned` for an explicitly requested UI/requirements phase;
public collection skips them. The opportunities outline is separate catalog metadata
from `config/opportunity_outline.json`, never a collected `news_items` record. Its category
and template query views retain the shared research tree. `opportunity_report.html` renders
a standalone HTML download with inline shared CSS. Dedicated program storage, verification,
deduplication, and events are deferred; see `OPPORTUNITIES.md` for the original scope.

`public_site.py` adds public-source refresh and a static searchable dashboard. Only
selected AI/news/housing fields enter the public library; local job/profile data is excluded.
Daily JSON briefing snapshots under `site/archive/` preserve the first successful briefing
for each Korean date. Historical HTML is rebuilt from those saved snapshots.

GitHub Actions restores accumulated state from monthly GitHub Release assets, refreshes
public sources, runs validation, saves a new immutable state asset, and deploys a Pages artifact.
`cloud_state.py` validates restore paths, backs up SQLite consistently, and records monthly
successful operations. Generated data never enters source commits. See `PUBLISHING.md`.

## Research content and presentation

`research_data.py` adds an independent content layer: authored report validation,
SQLite current documents/revisions, and versioned JSON export. `research-data`
collects/imports/exports without rendering or dated archive generation. Publishing
writes `site/research-data.json` and renders the curated main and every stored report
at `/preview/<report-id>.html`; templates/CSS own presentation. Numeric datasets and
optional sourced comparison tables stay independent of layout. Collected records
remain distinct from reviewed conclusions.

Optional learning chapters store plain-text paragraphs, steps, terms and code
examples with evidence IDs and fact/example/judgment labels. The report view uses
independent native details/summary sections, initially collapsed, with no script or
database schema migration. Earlier reports render without an empty learning section.

The publication manifest orders reports and lists immutable reviewed input batches.
Each batch and its SQLite receipt are applied atomically once, preserving later DB
edits. New reviewed changes need a new batch ID. This deploys authored public content
without uploading or replacing local/cloud DBs. Full cloud backups preserve report
revisions and batch receipts. See `RESEARCH_DATA.md`.

The user-selected Editorial presentation (`editorial.py`, `.css`, `.js`, and HTML
templates) reuses actual HTML5 UP vendor CSS, packaged font subsets and required
license notices. It builds an accumulating board from **all** stored authored
reports, with search/topic filters and client-side pagination. The publication
manifest controls the featured report independently of the board.

The additive JSON `report_history` exports existing immutable SQLite revisions.
The renderer validates them before writing and generates addressable prior-edition
pages under `preview/history/`; each uses its own content rather than the latest
document. Rendering never imports or mutates a revision. Native learning
disclosures retain their independent state and citations across current editions.

## Naming Note

The repo is `signal-desk`, but the current Python package is still `housing_watch` because the first MVP domain was housing. Jobs, weekly news, and AI news now share that package. Rename or generalize it only when the import/CLI churn is worth the cleanup.

`model_pages` imports full hash-verified source documents and same-directory dependencies into model_pages/model_page_revisions/model_page_runs. Independent sandboxed source renderings preserve original interactive tables; the native Editorial library and edition pages own navigation. `model_publication` applies immutable reviewed official fact batches on local/cloud builds, without seeding a generated DB.


## Important-signal discovery and review

`signal_review` separates received candidate preservation, transparent impact triage, edition-bound original review and an acknowledged alert outbox. The hourly cloud collector stores the public backlog; the chat heartbeat reads originals and records immutable review batches. Public export adds `signal_review` without changing report-v1 or historical reports. See [contracts and limitations](SIGNAL_DISCOVERY.md).
