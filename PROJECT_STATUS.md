| Feature Name | Feature Description | Progress Status | Notes |
| --- | --- | --- | --- |
| 공개 멀티모달 모델의 상세와 누적 비교표 | 12월 31일 공식 상세 4편과 비교 관측 26행을 연결했다. | 로컬 발행 및 검증 | MiniCPM-o 5.5, LLaDA 음성 및 비전판, Mundus Dev. [검토 기록](docs/AI_MODEL_REVIEW.2026-12-31.md). |
| LLM 모델 상세와 누적 비교표 | 12월 30일 공식 근거로 상세 7편과 비교 관측 24행을 같은 발행에 연결했다. | 로컬 발행 및 검증 | Marlin 3종, MOBIUS 2종, Loyal Puli 1.5와 Kanti Tiny. Theo 원본 404에서 기존 판을 보존했다. [검토 기록](docs/AI_MODEL_REVIEW.2026-12-30.md). |
| LLM 모델 자료실 공개 목록 | AI 모델 보고서의 분야로 공개 목록을 구성한다. | 로컬 검증, 공개 반영 검사 대상 | 파일명 접미사가 없어 목록에서 빠진 상세 12편을 포함한다. 과거 검증 원고 68편 및 12월 29일 신규 5편의 목록과 전체 비교표 링크를 대조했다. |
| 우와앙아 리서치 local library | Bring local and published Signal Desk data and records into the renamed reader. | Done | Indexed 25,979 distinct source URLs, 155 reports, 164 report editions and 64 daily archives. All 61 published archive and edition links responded. Existing databases and catalogs were preserved. |
| Remote delivery and public data access | Push verified Signal Desk changes to `origin/main` and document the public imports. | Done | Standing delivery is documented in `AGENTS.md`. Pages serves the collection, research, topic and source-health JSON with cross-origin reads enabled. The personal reader and SQLite are stored locally. |
| Daily personal opportunity briefing | Match registered implementations to opportunities and publish one local reading page per selected item. | Done | 07:00 KST schedule uses the item-page format. The dated index links to item pages and source checks. Generic investigations retain their existing layout. |
| Automatic Korean community titles | Translate new English headlines on the local CPU and cache by original title, URL and model version. | Done | Three live feeds refreshed. Ten titles translated locally. Korean titles, originals and links verified in the generated HTML. Repeat and edited-title cases verified. All 223 tests and housing review passed. |
| Personal home and research navigation | Show recent community posts at home and expose Personal, Research and Business Planning as peer groups. | Done | Date-grouped timeline with source filters and feed status. Ten English titles localized and all twenty posts verified at 320–1280 px. |
| Existing library in the personal reader | Organize current and archived materials under their subjects without separate catch-all or briefing menus. | Done | Verified 155 reports, 164 earlier editions, 19 Theo originals, nine articles and 1,482 deduplicated source URLs, including ten archive-only links. Topic search and edition links passed in the local reader. |
| Personal research navigation | Keep a muted investigation history link at the bottom. Show saved titles in the right pane after selection. | Done | Verified group order, keyboard selection, report and list return at 1280, 736, 390 and 320 px. |
| Personal research requests | Collect sources for a question and read the findings and evidence in local HTML. | Done | Local 2026-12-01. Verified live originals, offline reports, refresh failures, concurrent additions and public backup isolation. 219 tests passed. |
| Weekly issues and Theo research | Show recent issues, public review status and Theo's model references in the HTML briefing. | Done | Local 2026-12-01 build: 626 AI records fetched with no warnings, 18 weekly cards, 19 saved documents and 19 responding upstream links. All three HTML tabs and their PNGs checked. |
| AI model introductions and cumulative comparison, 2026-10-17 | Beam availability, Granite Switch, FLUX 3 Klein, Jais 3 and Jais-ASR; 131 observations and 11 immutable corrections. | Published and verified | Source 2f428d8; Pages39001450984 success. Public66 reports/184 editions; 1,134 observations/1,147 editions. Official decimal precision and mobile wrapping verified. [Evidence](docs/AI_MODEL_REVIEW.2026-10-17.md). |
| REA and Ghidra research | 처음 접하는 독자의 활용 질문, 사례 추론과 검증 범위를 설명한다. | 4판 공개 반영·검증 완료 | source6c7c4fe/Pages39005929812 성공. 질문과 입력/결과를 먼저 배치하고 DX-Ball 근거→계산, Notion 위치/채널→기록을 풀이. 7장/14원문/과정3·위치도해1. 제출·CI182시험, 공개 JSON/보존9검사·1280/390px·키보드·KB4판 연결 통과. 다른65현재글/184이전판 보존. 사람시험·바이너리재현 미수행. docs/REA_GHIDRA_READER_REPAIR.2026-10-17.md. |
| Skills as review knowledge | 여러 AI 스킬을 지식베이스로 묶어 개발 검토에 활용할 수 있는지 조사한다. | 공개 반영·검증 완료 | source64ce740/Pages38852495114 성공13:51:21KST. 2판·과정2/차트2/표2/원문12, 로컬·CI178시험·공개11보존검사·1280/390px 확인. 공개60글177판, 기존59글175판·모델1005판·원문16판 보존. 다른 미배포 작업 제외. 일반뉴스경고1·사람/새KB성과시험 미수행은 별도. docs/SKILLS_KNOWLEDGE_BASE_RESEARCH.2026-10-16.md. |
| AI model introduction genre and comparison | 모델 소개에 경쟁 비교표와 장단점을 넣고 활용 교재 규칙을 분리한다. | 공개 반영 / 검증 완료 | Oct13 Wonder/Full 소개r2+주제교정r3 불변 등록. 모델 전용 프로필·비교표/예제 거부 게이트·계획 템플릿·문서/Skill/매일05:00 지침 갱신. 첫 화면2Pass/본문2Pass/분류교정Pass; quality2/audit17+30. 관련61/전체154/발행37/모바일11시험Pass.47보고서163판, 기존159판/다른45/816관측818판/Theo14보존;232HTML19979참조Pass.390/1280px 비교표·숫자·키보드 스크롤·목록필터/PNG 확인. 기존 주거0활성review실패 별도. source43a7076/Pages38323945504 success08:49:31KST; CI154/32.265초 및 cloud review Pass. 공개9HTTP/19보존검사(원격시각포함)/5브라우저기록 Pass. 기본theo-s-han과기존사용자변경·탭·서버보존. docs/MODEL_INTRODUCTION_REPAIR.2026-10-13.md. |
| Muse Wonder daily model review | Add two Meta model guides and separate specifications, prices and evaluation conditions. | Published / verified | Oct13: official Oct12 Wonder/Full release; immutable2guides/12facts, Editorial reused. Independent first-screen/body repairs +2Pass; quality2/audit17+30.47reports159editions,816observations818revisions; prior45/157/804/806 content and Theo14/14 preserved.152tests148Pass+4Win32cleanuperrors, affected33Pass including4.228HTML19465refs,2pages×4widths/search/filters/CSV12/source/date/history/PNG pass. Local housing0active failure separate; API/billing/independent benchmark/human reader trial unperformed. source5ff5e17/Pages38306040222 success05:45:54KST; CI152/housing review pass. Live11HTTP/15preservation incl old receipts/12browser checks and PNG verified. docs/AI_MODEL_REVIEW.2026-10-13.md. |
| DevOps selective visual explanation | Add visuals where comparison, delivery and recovery are clearer than prose alone. | Published / verified | Oct12:r14/source1d17b18/Pages38214660351 success15:54:40KST. CI/CD table at1.3, same-file delivery flow at2.1, v1-v2-samev1 recovery at4.2;4chapters/12subtopics/9practice files. Local152tests166.218s, submitted gate/build/brief/review and CI152tests39.788s/cloud review pass. Public45reports/157editions, other44/all152prior/model804+806/original14+14 exact. Chrome1864px table/flow PNGs inspected; recovery/TOC/no overflow pass. ZIP9contents exact; OS metadata differs. Mobile local DOM only; example remoteCI/production/human trial unperformed. docs/DEVOPS_PUBLICATION.2026-10-12.md. |
| DevOps topic structure and practice | Rewrite for conceptual understanding and connecting a small service to tests, release files, local deployment and operations. | Published within r14 | Oct12:r13 structure and immutable history published by source1d17b18/Pages38214660351.4chapters/12numbered subtopics, points then explanation, nested TOC/current topic, file captions and9frozen downloadable files. Local downloaded12tests/failure/restoration/8001staging/8002v1-v2-originalv1 passed; public ZIP9contents exact.18source receipts and prior editions preserved. Remote exampleCI/production/human trial unperformed. docs/DEVOPS_STRUCTURE.2026-10-12.md; docs/DEVOPS_PUBLICATION.2026-10-12.md. |
| DevOps reader-facing copy | Remove editorial badges and site/review narration while retaining explanation, implementation and useful references. | Published within r14 | Oct12:r12 copy and immutable history published by source1d17b18/Pages38214660351.68kind badges/51source prefixes removed,23references rewritten for learning in r12; code and source receipts retained. Latest r14 primary path/anchors/public exact JSON and Chrome verified. Same-author review; human trial unperformed. docs/DEVOPS_READER_COPY.2026-10-12.md; docs/DEVOPS_PUBLICATION.2026-10-12.md. |
| DevOps executed development tutorial | Remove diagram-reading prose from summary and implement the sorting API through tests, version artifact, local requests and recovery. | Published within r14 | Oct12:r10/r11 immutable batches and final tutorial published by source1d17b18/Pages38214660351. Local12example tests/intentional failure/restoration, packagedv1-v2-originalv1 and PowerShell requests, checksum/version refusal and descending exercise passed. Public ZIP preserves reviewed code. Same-author review; example remoteCI/production/human trial unperformed. docs/DEVOPS_WORKED_IMPLEMENTATION.2026-10-12.md; docs/DEVOPS_PUBLICATION.2026-10-12.md. |
| FDE learning and team-sharing report | Four core questions with textbook explanations, real cases, a quote example and original vector diagrams. | Published / verified | Oct12:sourcea69379d/Pages38211478978 success15:15:40KST. Public45reports/152editions; r2 exact and prior44/150, models804/806 and originals14/14 preserved. DevOps remainsr9; pending changes excluded. Local146+affected18 tests/gate/brief-review pass. Five SVGs,390px navigation/zoom/focus and share HTTP/runtime verified; UI download-event wait timed out and is unconfirmed. Shared HTML auto-generated by publish. Same-author semantic review; no human trial/customer system or ROI test. docs/FDE_DEPLOYMENT.2026-10-12.md. |
| DevOps heading/body alignment review | Recheck every chapter and subtopic and align the revised concepts, cases, practice scope, operations and exercises. | Published / verified | Oct12 r9/sourcef35cde2/Pages38191602612 success10:24:29KST (2m31s/job2m26s). CI143tests28.883s/housing review pass. Public r9 exact; other43/all147prior/model804+806/14+14/update times preserved; three image hashes and actual Chrome updated9TOC verified.44reports/150editions. Local13tests/55answer records remain. Weekly-news warning1 separate; human learning trial/illustrative remoteCI/CD unperformed. docs/DEVOPS_HEADING_REVIEW.2026-10-12.md. |
| PolarisOffice weekly business review | Add official overseas channel conditions and compare document AI availability through invoice/contract examples. | Published / verified | Oct12 source8f64a7e/Pages38189407665 success; local+CI143tests and cloud housing review pass. Immutable2 revisions, independent first-screen/body repairs and gate2/audit14+30. Public44/147, all145 prior editions/other42reports/model804+806/14originals exact in18 checks.8HTTP routes and20live browser records/four widths/PNG pass. Private3 records updated externally. Local0-active housing failure and news warning1 kept separate. Concurrent DevOps changes preserved unstaged. docs/BUSINESS_REVIEW.2026-10-12.md. |
| DevOps concept and need before examples | Explain roles, ongoing change/reliability, information gaps and collaboration before detailed hypothetical events. | Published within r9 | Oct12 r6 user rejection; r7 overview repair, r8 restores the CI/CD example's purpose and context where used. Same-agent source/sequence review,42 research/study tests, r8 gate/render/Chrome capture; seven other chapters/code/tables/images exact. Other43/old148 rows/model804+806/14+14 exact at r8 build. Subsequently published within r9/sourcef35cde2/Pages38191602612; human learning trial unperformed. docs/DEVOPS_EXPLANATION_REPAIR.2026-10-12.md. |
| DevOps definition and diagram repair | Explain collaboration/automation/feedback and correct the summary cycle after r5 rejection. | Published / verified | Oct12 r6/sourceb031c7d/Pages38187510657 success(2m18s); CI142tests/housing review pass. Official5sources, new1PNG/4attached edges, gate1/audit12+32/five-width+no-JS6browser records/PNG pass. Public44/145, other43/all144prior/model804+806/14originals exact; new/old PNG and CSS match. Actual Chrome opens corrected summary and Home. Same-agent meaning review; human learning trial/illustrative remote CI/CD unperformed. docs/DEVOPS_DIAGRAM_REPAIR.2026-10-12.md. |
| Home menu and recent changes | Shared Home navigation and six latest report/comparison updates before the featured article. | Published / verified | Oct12 sourceb031c7d/Pages38187510657 success. Actual update timestamps/KST/check-date separation and existing board retained.142tests/50local browser records/4widths/PNG pass; public six changes and Chrome Home navigation verified. Earlier local0-active housing failure separate; cloud housing review passes. docs/BRIEFING_TEMPLATE.md; retained evidence under D:/9_codex_temp/2026-10-12/signal-desk-home/evidence/. |
| Microsoft-Decision-1 daily model review | Official Oct9 release, sufficient model guide and separate decision API specification/pricing observations. | Published / verified | Oct12: Theo14 pages/789 observations unchanged. New1 guide+2 reviewed facts;44 reports/144 editions,804 observations/806 revisions; library19. Initial139 tests had4 file errors; affected22 tests passed including all4. Quality1/audit12+32, preservation8,211HTML/14969refs, browser22 and four widths passed. source78ce32c/Pages38172786459 success(2m14s),CI139tests/housing review pass. Public8routes/13preservation/22browser and PNG verified. One earlier public390px original-iframe filter timeout remains unconfirmed; PC5filters passed. No actual API, billing, workload benchmark or human reader test. docs/AI_MODEL_REVIEW.2026-10-12.md. |
| Latest public source refresh | Refresh connected public sources and local briefing outputs. | Done | 2026-10-12 18:26–18:27 KST collection: news +106 (AI36/general70), changed3; SH8 updated; LH2 lists returned empty and prior records retained with latest-health warnings. Model789 observations/14documents unchanged; all43reports/143editions and802model observations/804revisions preserved. SQLite integrity, output review12checks, Edge5display/navigation checks and3PNG inspections pass. LH stale statuses are not current availability; GDELT429 fallback succeeded. Business/opportunities and broad original review unexecuted. Local refresh only; reports/refresh-2026-10-12.json. |
| Qwen Turbo and Gemini lifecycle additions | Add a product-image guide and accumulate official release, price and routing facts. | Published / verified | 2026-10-11: Theo14 unchanged; new guide1 and reviewed5 observations (Qwen3/Gemini2). 43reports/142editions,802observations/804revisions,18model-library pages. Independent first-screen/body/source repairs and research-check pass;11 gated/32 legacy. Prior42/141/797/799 and original14 exactly preserved. Existing Editorial selected only for this guide. 138tests(124.005s),17browser checks at4widths and original5filters pass;208HTML/9040refs and PNG verified. Local housing review0active-notice failure kept separate. source7b497f3/Pages38084103110 success(2m11s),CI138tests/housing review pass. Live12preservation/22browser checks and inspected PNG pass. CSS differs only CRLF/LF. docs/AI_MODEL_REVIEW.2026-10-11.md. |
| DevOps beginner outline | Redesign the learning sequence around definitions, CI/CD, company cases, implementation and operation. | Done | User rejected r4 information value while accepting its visual opening.9chapter outline and question/evidence map in docs/DEVOPS_BEGINNER_OUTLINE.2026-10-10.md.12official web sections reviewed; direct HTTP11success/Etsy403.9chapter mapping/12byte hashes/doc references/product preservation/diff pass. Includes current5DORA metrics and dated2025/2026 sources; PDF statistics/tutorial execution remain unreviewed. Outline only; r4/body/HTML unchanged. |
| DevOps beginner report rewrite | Replace the Jenkins-first implementation article with a complete beginner explanation and worked example. | Done | Immutable r5/source305229f/Pages38105324278 published and verified.9chapters/18official sources/3new diagrams/3tables/2graphs; local sorting5tests normal/failure/restore. Local+CI139tests, affected13, gate1/audit11+32,218HTML14729refs, local6/offline6/navigation2/public3+2 records and inspected PNG pass. Concurrent model changes preserved:43reports/143editions, other42/prior142/model originals/order/CSS exact in12live checks. Same-agent meaning/readability reviews; no human trial, remote example CI or production deployment. docs/DEVOPS_BEGINNER_REWRITE.2026-10-11.md. |
| DevOps visual study format | Put brief key points and explanatory diagrams before the full prose. | Done | Immutable r4/source8930b80 deployed in Pages38054626540.13three-point introductions/4illustrations; original prose/code/tables/69sources exact. Local/CI138tests, quality1/audit10+32,215HTML14212refs,6-width9navigation +4-width5image +offline4 +public3 records pass; PNGs inspected. Public42reports/141editions, other41/prior140/model/order/CSS/guide exact in10checks. Image enlargement/Escape/focus/reading position verified; no human trial. |
| DevOps explanatory prose | Replace compressed instructions with coherent explanations and define prerequisites. | Done | Immutable r3/source17aa01b deployed in Pages38050641346. Purpose/summary,13chapters,15tools and12cases rewritten; code/tables/evidence dates exact. Local/CI136tests, quality1,6-width9browser + offline4 + public2,214HTML/13742links pass; casing/tracking fixed and PNGs inspected. Public42reports/140editions; other41/prior139/model/order/CSS/guide exact. Same-agent reviews; no human trial. |
| Shared-page opening rule | Start new pages with a brief purpose followed by a summary; keep the remaining structure flexible. | Done | 2026-10-10 user rule saved in AGENTS.md, writing guide and template contract. Earlier fixed-body wording clarified. Documentation consistency and diff checks only; report data and renderer unchanged. |
| DevOps readable action descriptions | Rewrite middle-dot lists as sentences and readable parallel items. | Done | Immutable revision2/sourceb823d73 deployed in Pages38048519722. Local/CI136tests, quality1, local6-width9 + offline4 + public2 browser records,213HTML/13415links pass. Public42reports/139editions; other41/prior138/model/order/CSS/guide exact. Source evidence dates retained. docs/DEVOPS_IMPLEMENTATION.2026-10-10.md. |
| DevOps implementation guide | Add a practical DevOps guide with tool selection, Windows/C++ examples and agent instructions. | Done | sourceb808091/Pages38044404452 success; CI136tests/collection/review.13chapters/15tools/12tips/69sources; quality1/audit10+32. Local6-width9browser+4offline/review/public6-width9 checks and PNGs pass. Public42reports/138editions, prior41/137/model14/order/CSS/guide exact. No C++/Jenkins execution or human trial. docs/DEVOPS_IMPLEMENTATION.2026-10-10.md. |
| Future study-document presentation | Use the selected corporate study style for newly added report IDs. | Done | config/study_pages.json freezes41legacy IDs; new IDs use summary/outline/full chapters/top TOC/back navigation. Catalog bound to exact content; source report preserved for historical fallback. Local and public6-width interaction/preservation checks pass; deployed with sourceb808091. No human comprehension trial. |
| Document TOC and return navigation | Move document navigation above the article, add a mobile menu and return through page/section history. | Done | 2026-10-10: local DevOps top TOC/mobile menu/current-section highlight and history return with research-list fallback. Main text/diagrams/tables exact; previous edition saved. Edge6 widths/navigation10 records and existing document9 records pass, including exact reading-position restoration, actual previous-page return, forward/keyboard/menu controls, offline/no-JS reading. PC/mobile captures inspected; root scroll-padding focus jump fixed. Public site/global renderer unchanged. docs/DEVOPS_PAGE.2026-10-10.md. |
| Concrete DevOps explanations | Replace abstract definitions with named actors, tasks and an example; persist the writing rule. | Done | 2026-10-10: user rejected culture/practices definition. Current local summary/body explain code checks, deployment, error handling and regression checks using the delivery-threshold case. Company copy revision1 preserved; current revision2 and formal writing guideline updated. Existing-source scope rechecked; acquisition dates, chart values and source links preserved. Browser/content checks only; no human comprehension trial or publication. |
| DevOps corporate sharing copy | Use concise section labels and formal explanatory wording in the current local document. | Done | 2026-10-10: 요약/목차/적용 과제/검토 질문/해설; topic-based chapter titles and concise introduction/learning/team procedure wording. Previous edition2 saved before copy edits. Explicit wording diff, unchanged table data, offline5-width browser checks and screenshots pass; layout/numeric figures/sources preserved. No publication or new evidence acquisition. |
| Shareable DevOps learning-page prototype | Create a visual study document with summary, short outline, complete explanations and a team exercise. | Done | 2026-10-10: user selected study-document reading with slide-like diagrams. New local devops-study-v2.html: summary→4-question outline→8 full chapters→team exercise; all original primary paragraphs/tables and both earlier prototypes preserved. Offline1440/1024/768/390/320px, anchors/keyboard/table/answer/print styles/JS-disabled reading verified; actual screenshots inspected. Existing8-source acquisition dates preserved, source/meaning self-review only; no human learning trial/public publication/common-renderer migration. docs/DEVOPS_PAGE.2026-10-10.md. |
| Topic menu disclosure depth | Show two topic levels initially and reveal deeper branches on demand. | Done | 2026-10-10: source505480f/Pages38022228181 succeeded(2m6s).131tests/brief-review and24local+24public actual browser checks across6page types at320/390/1440px pass; Enter/Space, +/−, category/model navigation and PNG verified. Public41reports/137editions/model14 originals/order/featured content exact. Closed nested disclosures preserve links/counts; docs/BRIEFING_TEMPLATE.md. |
| 2026 AI hackathons and preparation | Research official domestic/global event cases, themes, submissions and a beginner study path; add one research page. | Done | 2026-10-10:20events/35sources/10chapters; separate self-reviews, no human trial. Integrated131tests/audit9gated32legacy/211localHTML12409refs/browser12/preservation8/brief-desk-review-PNG pass. sourceb7626f1/Pages38019904643 success(1m50s); public41reports/137editions,prior40/136/model originals/order/CSS exact,390px4checks/PNG pass. docs/AI_HACKATHONS.2026-10-10.md. |
| Daily official model additions | Publish Haiku5.5, MistralLarge4 and NanoBanana2.1 guides and reviewed official ledger facts. | Published / verified | 2026-10-10:14 Theo documents/789 original observations unchanged;3 guides/15 essential chapters,8 reviewed observations,797 observations/799 revisions. Remote37 reports/127 editions preserved exactly; integrated40 reports/136 editions. Independent first-screen and body/source reviews repaired terminology, cache-inclusive100K threshold, prerequisite units and previous-image state; final3 Pass against SHA fdee8b9c. Immutable revision3/quality registered;8 gated/32 legacy reports. Library17 pages excludes original-reading companions from official additions.131 full tests,19 browser checks at320/390/768/1440,201HTML/8042 references pass; brief/desk/PNGs inspected. Local housing review11Pass/1Fail for existing0 active notices; model/API execution and human reader trials unperformed. sourceccd70bb/Pages37987444452 success(3m19s); CI131tests/housing review pass. Public12 preservation/19 actual browser checks and inspected PNG pass:40reports/136editions,17library pages,797observations/799revisions. Prior37/127/Theo14/original789 exact. General GDELT429 warning separate. Scope/gaps/receipt: docs/AI_MODEL_REVIEW.2026-10-10.md. |
| Practical AI, writing and game research pages | Publish three separate beginner-oriented guides with key answers, expert cases, skills and public tools. | Done | Local37reports/127editions;55cited URLs,HTTP56/57 retained(CoAuthorSSL failure). Separate first-screen/body repairs Pass; research-check3/audit5gated32legacy/129tests.200HTML10827refs/30actual3-width browser checks/preservation8/brief-desk-review-PNG pass. source651e300/Pages37920945741 success(2m18s),public preservation8/mobile10/PNG pass; docs/AI_PRACTICAL_GUIDES.2026-10-09.md. |
| Practical AI use research | Compare expert workflows, reusable skills, open tools and a beginner path. | Done | 2026-10-09: manual primary-source review and chat analysis completed; task/context/verification example and conditional licensing explained. Acquisition scope, failed URLs and unmeasured effects: docs/ai/AI_RESEARCH_REVIEW_LOG.md. Initial chat research was followed by publication of practical-ai-workflows; no collector/automation change. |
| AI-assisted writing research | Explain evidence-led writing and human/AI collaboration with worked examples. | Done | 2026-10-09: professional writing/creativity experiments, direct novelist interview, STORM/ALCE and writing skills reviewed; evidence-led explanation and scene briefs distinguished. Published ai-assisted-writing with separate independent first-screen/body reviews. Conceptual examples; Korean human reader/tool trials unperformed. |
| AI-assisted game creation research | Compare engines, production workflows, actual game skills and a first playable project. | Done | 2026-10-09: official engine/skill originals, Ubisoft cases and community MCP bridges reviewed; zero-code/web-code/existing-engine paths and 30-second collection-game design explained. Actual Game Studio/Unity skill names verified. Published ai-game-creation with separate independent reviews; installs and gameplay execution not performed. |
| Question-led research production | Plan evidence by reader question, collect originals, analyze, draft and separately review with bounded retries. | Done | source0137f3d/Pages37898299171 success; CI129tests/housing review PASS. Application-owned check date/cache policy included; local129tests/compileall,197HTML/9838refs,24 browser checks at3 widths,96document links, brief/desk/review/PNG pass. Final public8preservation/8actual390px checks and PNG pass:34current/124editions, other32/all122prior/model14/order/CSS exact. Optional paid provider fixture-tested, no live paid call. HTTP2success/Upwork403 and news warning1/favicon404 separate. See docs/RESEARCH_PIPELINE.md. |
| Remaining corpus under substantive evidence gates | Reinvestigate the other32 configured current reports with question-specific evidence and separate review. | Needs review | research-audit now distinguishes11 gated current reports(2earlier pilots+3practical guides+4official model guides+1hackathon guide+1DevOps guide) from32 legacy editions. Previous agent/output Pass is not new evidence sufficiency or human learning approval. Regular feed summaries remain a separate legacy path. |
| Consistent Korean and Latin typography | Use one complete font with explicit weights across shared Editorial pages. | Done | source4f95635/Pages37891501551 success. Upwork title3fonts replaced with full Pretendard Variable1.3.9; all11172 modern Hangul/Latin sample select one face. Main700/subhead600/body400, no synthesis.109tests,96font/253all-report three-width checks,195HTML/9676refs, brief/desk/review/PNG pass. Public34/122documents/model14/CSS/license preserved and36actual390px font/menu/reading checks pass. Optional favicon404 separate; CSS size tradeoff/provenance documented. See docs/BRIEFING_TEMPLATE.md. |
| Complete reader-facing prose refinement | Refine all34 current articles and main excerpts around reader questions, defined terms and consistent cases. | Done | source99a5fa2/Pages37888632157 success. Final34 first screens and technical8/business12/model14 bodies independently re-read; no required changes in their bounded scopes. Batch24538da0:34current/122editions, prior88/model14 exact public rows preserved.109tests+publication5,195HTML/9676refs,253 local three-width/85 public390px checks,39public routes/CSS, brief/desk/review and inspected PNG pass. Optional favicon404 separate; human comprehension/SDK/API tests unperformed. See docs/RESEARCH_REFINEMENT.2026-10-09.md. |
| Voice article reader-facing repair | Rewrite the rejected voice introduction and compare implementation choices on one clear axis. | Done | 2026-10-09: immutable voice batch33cf73c8 published by source66b3c8b/Pages37885324722. Current34/88 editions, other33/prior87 rows/model14 exactly preserved. Independent first-screen/body and official8-source reviews found and repaired vague comparison, code-reuse and billing defects.109 tests + publication5,161HTML/7474refs,18 local three-width and6 live390px checks,6 public routes/CSS, brief/desk/review/PNG and skill checks pass. Human comprehension/SDK execution untested; other33 not reapproved. See docs/VOICE_REPORT_REPAIR.2026-10-09.md. |
| Substantive authoring agent instructions | Make reader questions, evidence gaps and task-specific acceptance decisions actionable for future agents. | Done | 2026-10-09: research-teaching/AGENTS/guide now require question-specific evidence, complete cases and type-specific review. Project and installed skills validate; separate behavior review passes. |
| Complete authored-report reinforcement | Repair all20 current authored reports with topic-specific knowledge and complete cases. | Done | Final batch17c0d1b6 preserves same20 IDs and all53 prior documents. All20 revised drafts independently re-read Pass;13 key official evidence checks completed. Reviewed explanation scope is separate from SDK execution/human learning tests. |
| Model-document learning companions | Add a distinct reading/application explanation for each of14 original model documents. | Done | Final batch9a0ae0b0 adds14 guides in report v1/SQLite. Original14 documents/assets/dates equal baseline; whole-document hash binding hides stale inline explanations and links matching history. Independent14 Pass. Actual guide pages included in counts. |
| Independent authoring review | Have separate agents read changed content and require repairs for substantive findings. | Done | Actual changed20+14 drafts reviewed, mandatory defects repaired and final bounded Pass. Official13 and connection implementation separately rechecked. Default-encoding test defect repaired/revalidated8 tests. No actual human reader trial claimed. Later user rejection of the voice first screen limits that prior verdict; see Voice article reader-facing repair and its separate first-screen/body review. |
| Authoring repair publication | Validate examples, preserve history, inspect reading paths and publish reviewed editions. | Done | source38f473b/Pages37881082742 success.109 tests/compileall,160HTML/7377refs,209 local browser checks, example/9 calculations and brief/desk/review/PNG pass. Public34 inputs/87 editions, all53 prior rows and14 original rows exactly preserved;54routes/10content checks and6 actual390px reading-path checks pass, screenshots inspected. Details in docs/RESEARCH_AUTHORING_REPAIR.2026-10-09.md. |
| Evidence-based AI writing research | Investigate substantive research writing, explanation quality and cross-lingual information loss. | Done | 2026-10-09: six primary sources reviewed in selected method/evaluation/limitation scope and connected to the educational-value audit. Analysis, question-to-evidence procedure and prompt proposal documented in docs/AI_WRITING_RESEARCH.2026-10-09.md. Translation causality not established; no report/skill/code changes or reader experiments. Six receipts/hashes/date chronology and document links checked; git diff --check passed. |
| Complete educational value audit | Read current authored reports and model documents and assess what readers can learn. | Done | 2026-10-09: all20 current reports including learning disclosures and all14 model documents including tooltip/dynamic explanations read; main/native model guidance checked. Authored verdicts:9 bounded learning materials,5 needing core additions,6 reference briefings. Model documents remain references; quota estimates and benchmark-to-role recommendations require priority review. No blanket educational approval, human reader trial, SDK execution or report/design rewrite. Evidence and34 individual assessments: docs/EDUCATIONAL_VALUE_REVIEW.2026-10-09.md. |
| Research teaching skill and representative revision | Compare writing skills, install a teaching workflow and apply it to the MCP Apps report. | Done | 2026-10-09: research-teaching installed and linked from AGENTS. New MCP revision5 explains terms and one complete case before deriving title/summary; other19 reports and prior52 hashes preserved,53 editions total. Skill checks,107 tests/compileall,126 HTML/5084 refs, actual1280/390/320px main/report/detail, search/disclosure and brief/desk/review pass. Source meaning and two reading-mode self-reviews recorded separately; human/independent reader trial and SDK execution not performed. Public source422d896/Pages37805827869 and HTTP/JSON content/hash checks succeeded; interactions were verified locally. |
| Teaching report publication and empty-section cleanup | Publish the teaching revision, omit empty data headings and keep recovery scoped. | Done | Source422d896/Pages37805827869 succeeded.107 tests,126 HTML/5084 refs and actual1280/390/320px local controls pass; public HTTP/JSON confirms20 reports/53 editions, new MCP input match, other19/prior52 hashes intact, main/title/anchors/hidden data/CSS match. Existing workflow preserved after workflow-scope denial; fresh run recovered the artifact failure. Public interactions and human comprehension were not tested. |
| Broad AI research agent policy | Define developer/manager questions, proactive discovery, source selection and acquisition/review date meanings. | Done | 2026-10-09: AGENTS routes to docs/AI_RESEARCH_OPERATIONS.md, the 23-source catalog and manual review log. Eight coverage areas include ontology, knowledge bases, FDE and workforce changes. Local document links, 23 unique source IDs, existing 10 feeds and date/schedule rules checked; 51 code/config hashes unchanged. Documentation only; implementation and execution stay separate below. |
| Common research freshness metadata | Store/export distinct original, acquisition, review and measurement/effective dates with source health. | Not started | Existing published_at/first_seen_at/last_seen_at and checked_on keep current meanings. Compatible SQLite/export/render contracts and failure-retention verification remain; manual source checks use docs/ai/AI_RESEARCH_REVIEW_LOG.md. |
| Broad AI source connections | Connect and verify additional technical, adoption and workforce sources. | Not started | 23 discovery entries documented; new adapters and per-source health tracking are not connected. Existing 10 AI_FEEDS and model paths preserved. Catalog registration is not successful collection. |
| Broad AI recurring discovery and deep review | Run cross-topic discovery and changed-only weekly review with coverage-gap recovery. | Not started | Agent procedure documented and usable manually. Broad automated execution not registered; common weekly day/time unset. Existing daily model and weekly business scopes preserved. |
| Practical AI learning authoring | Turn all authored reports into explanations readers can learn and apply. | Needs review | All 20 reports revised in research-comprehension-2026-10-08; 32 prior hashes preserved across 52 editions. Essential concepts, consistent worked cases, first steps, failures and solved exercises published. Official facts corrected. Python/arithmetic, 106 tests, internal links, actual 320/390px renders and public interactions pass; brief/desk/review PNGs inspected. Deployments 37785743562 and 37786834025 succeeded; public data and CSS match. Original model documents retained. Comprehension self-review completed; actual reader tests and paid integrations not run. Details: docs/RESEARCH_REPAIR.2026-10-08.md. 2026-10-09: user still rejects comprehension; prior technical checks are not reading approval. The earlier current-corpus audit found9 bounded learning/5 core additions/6 reference briefings. It has now informed the20-report reinforcement and14 new companions above, with separate final34 bounded agent Pass verdicts. Actual human learning approval remains untested. See docs/RESEARCH_AUTHORING_REPAIR.2026-10-09.md. |
| Model navigation page counts | Count current document pages in main links and topic navigation. | Published / verified | Comparison explorer1 page; model library14 current documents. Parent topic totals include these15 pages; observations789 and older editions stay separate.106 tests plus13 affected checks/compileall pass;67 generated navigation pages and2585 internal refs match, actual390px menu fits. Publish/brief/desk/review pass; PNGs inspected. Source7897844/Pages37769497305 succeeded (1m42s); live main/report counters and console verified. |
| Local generated site synchronization | Regenerate local pages after rebasing the latest remote source. | Done | 2026-10-08: source9858791; public model789 observations/14 full documents imported with no failures. Existing site and registered local preview rebuilt;20 reports/32 editions,468 locally stored source records.93 HTML/2585 internal references resolve; browser main/model table/library/full document/business navigation and console pass,1280px main fits; screenshots inspected. Cloud collection/deployment and private business data untouched. Generated outputs retained and ignored by Git. |
| Polaris business planning | Add public government/sales/peer analysis and isolated local confidential working data. | Published / verified | 2026-10-08: 3 public reports and government revision2 in 2 immutable batches; business board/formal route/search/category filters; external private SQLite/HTML with revisions and path/DB/backup guards. Weekly Monday09:00 heartbeat automation ACTIVE. Local106 tests+publication4,20 business/35 header browser checks,2463 links and private-export probe pass. Source6a3d9bd/Pages37745311399 succeeded: CI106 tests and housing review PASS,1100 source records/20 reports; live20 business/35 header checks,private-marker absence and CSS match pass. Business/brief/desk PNG inspected. Eligibility/live leads/shipped performance remain unverified. See docs/BUSINESS_PLANNING.md. |
| Reader-facing names | Remove the research branding from public page/navigation labels. | Published / verified | 2026-10-08: main/contents/topics/library/model-document titles use plain names; model category/source labels map only at presentation time, retaining upstream collection keys and older category URLs. 30 affected tests;12 local and12 live page/width checks, category filter/reset, no overflow/errors pass. Source5a296b1 pushed to main; Pages37740663539 succeeded, CI99 tests and housing review PASS. Names screenshot retained in ignored reports/names-live-mobile.png; owned scratch cleaned. |
| Header overlap and mobile model-library layout | Keep menu/brand hit areas separate and make document metadata readable on phones. | Published / verified | 2026-10-08: live768px icon overlap and768–1440px brand hit-area interception reproduced. In-flow44px header button, separate sidebar close/focus restoration, responsive auxiliary links; mobile document rows group category/dates instead of vertical character wrapping. 99 tests plus6 affected rerun pass;35 browser page/width checks locally and35 live, logo hit tests, keyboard/close/outside click, metadata and search/empty/reset pass. Pagesc1fc546/run37738799969 success; cloud99 tests and housing review PASS. 89 HTML/2048 internal refs and14 documentation links resolve. Evidence in ignored reports/header-fixed-*.png and reports/header-live/. |
| Full model document library and daily additions | Copy model research bodies and source controls, preserve editions, discover new models and publish detailed pages. | Published / daily review active | 2026-10-08: 14 complete documents collected, 789 native observations preserved, original comparison controls available in source copy; 99 tests and 89 HTML/2048 links pass. Existing weekly heartbeat deleted, daily05:00 Asia/Seoul replacement ai active; cloud source schedule also05:00. Immutable official fact batches support local/cloud publishing. Pages55c71fc/run37736392889 succeeded; public1041 records/17 reports/28 editions/789 model observations/14 full model documents, all18 checked routes return200 and source documents equal the local validated originals. Cloud99 tests and housing review PASS. |
| Accumulating complete model comparison | Maintain Theo’s full model information and apply only new/changed observations within research. | Earlier implementation | 2026-10-08: 789 observations (274 specs, 283 AA model, 31 Agent, 63 Cursor, 24 availability, 114 earlier evaluations); repeat real refresh 0 inserts/updates, 789 unchanged/789 revisions. Native research child page with filters/presets/columns/sort/CSV, complete evidence and record history. Officially reviewed additions survive upstream refresh; matching candidates close. 93 tests pass; source-contract cases rerun after matching upstream workload fields. 45 HTML pages/1882 internal refs, browser320/390/768/1440px, click+keyboard checkboxes, filters/CSV/history and main/library child routes pass; generated images inspected. At that earlier stage, weekly heartbeat ai ran Monday09:00; the latest daily05:00 request above replaces it. Original reports17/revisions28 preserved. Housing review fails only active notices0/8; other11 checks pass. Local source remains uncommitted; public deployment pending. |
| AI model research connection | Bring Theo's public LLM comparison materials and new-model discovery into the AI model scope. | Done locally | 2026-10-08: 13 upstream references imported as AI/LLM model records; 25 dedicated model-news candidates, 117 AI / 194 total source records. New llm-model-comparison report under development/AI models/API; 17 current reports / 28 stored revisions, prior 16 documents preserved. Source dates/hashes/provenance, canonical identity and source-failure retention tested. 83 tests; actual collection, publish/report/render/search/context/brief/desk and images. 43 HTML pages / 1782 internal references resolve; browser 320/390px, main search/navigation, model-library search and 3-page brief pass with no page errors. Housing review fails only because all 8 current notices are closed. Existing Edge CLI produced a PNG but stayed running; owned process stopped and isolated Playwright/Edge completed visual checks. Source commit/push/public deployment and weekly deep-review automation remain pending. |
| Reader purpose and research writing knowledge | Audit report comprehension and document purpose-led authoring with worked examples. | Done | 2026-10-08: all16 current reports/46 chapters and renderer/validators reviewed; three guide/audit/example docs routed from AGENTS and existing docs. Official writing and selected technical sources checked; MCP actor reversal, hackathon date mismatch and Tally causal headline identified. 39 local document links, audit IDs/revisions and conceptual sample JSON/filter/transfer results pass; current report fingerprint unchanged. No product code/schema/UI change, execution tutorial or actual reader test claimed. |
| Reader-purpose main and MCP report | Show concrete meaning on the main and a coherent explanation in one representative report. | Needs review | Deployed1c3119a/run37720532179 success(1m39s): public967 records/16 reports/27 revisions, all documents and CSS66e51886df96 equal. 74 tests, 40 pages/1693 refs; local320/390px and public1280px main/report/keyboard pass. Public390 request stayed1280, override reset. Other15 prose unchanged. User later rejected MCP3 as practical AI learning material; see the new authoring row above. |
| Purpose-led report revisions | Rewrite published reports around reader understanding, consistent examples and supported conclusions. | Published / verified | All20 current reports now have a purpose-led primary explanation and complete worked cases/solved transfer exercises. Supersedes the rejected MCP3 pilot and the earlier fifteen-report backlog. Stable IDs, new immutable batch; publication tracked in the Practical AI learning authoring row. |
| Important technical research and hackathon learning | Add reviewed key technical reports and a teachable hackathon child report. | Done | Five new reports/20 chapters, official sources checked 2026-10-07; 16 reports/26 revisions/46 chapters, previous eleven unchanged. 72 tests, compileall, publish/brief/desk/review/images, 1531 internal references, local 320/390px all new chapters, keyboard and nested parent/child navigation pass. Deployment 37639214281 succeeded (2m34s); live 855 source records, all 16 authored documents match, five new pages and CSS de2fc07102be verified. Public parent filter shows two reports; Enter disclosure, seven-day plan and console pass at actual1280px. Public viewport override stayed1280px, so narrow checks use matching local output. Captures/tabs retained; weekly deep review remains separate. |
| Reader wording and responsive type | Use reader-facing labels, compact navigation and readable Korean wrapping across reports. | Done | Reader labels, 889→622px menu, 14px links/15px body, column-based headings/Korean terms/balanced wrapping, natural-width keyboard-scrollable tables and intact dates/model names. 71 tests, compileall, brief/desk/review/images and 1067 references pass. Local main/MCP at 320/390/768/1280/1440px and all 11 reports/26 chapters at 320/390px fit; final table tokens also checked in all 11 at 320px. Deployment 37634625748 succeeded (1m29s), live CSS de2fc07102be matches source, 11 current/21 stored documents unchanged. Public main/report captured at actual1440px; narrow checks use the same generated CSS locally. Review/captures preserved. |
| Editorial research board and reports | Apply the selected HTML5 UP Editorial design to the main and every research report, with an accumulating topic board and prior report editions. | Done | 2026-10-07 actual original CSS/fonts/license and selected shell applied to all 11 reports; all-report scope confirmed. All stored reports accumulate with full-text search, top/subtopic filters and 8-post pagination; 10 previous editions linked. Independent data/26 learning chapters/citations retained. 71 tests, compileall, JS syntax, publish/brief/desk/review/images and 1067 links/assets pass; actual 390px main/all reports/all chapters no overflow, keyboard/search/pagination/history checked. Deployment 37628018293 succeeded (1m28s); live 776 source records / 11 current reports / 21 stored revisions, all authored/history documents identical, normalized CSS version 171be08edf65 matches Git, 25 public pages use it. Public main→MCP, seven learning chapters, official quickstart/back and console pass. Main/report tabs and selectable offline review retained; weekly deep research remains separate. |
| Mobile template selection | 휴대폰의 원본 템플릿 선택을 PC 작업 기록으로 이어받는다. | Blocked | 2026-10-06 공통 도구의 인증 서버/고정 JSON/지문·범위·revision 구현; 전체166/166·Skill·PC 브라우저 저장/복원/초기화/충돌/재연결·확대창 Enter 검증. 당시 bridge PID6728/port45428; 2026-10-07 프로세스 종료 확인, 파일 보존. 외부 Cloudflare 실행이 자동 승인 검토 blocked by policy로 차단되어 휴대폰 접속은 미완료. 실제 viewport1280px로 390px 확인도 미집계. 당시 시험 선호 null; 최신 PC Editorial 선택/보고서 적용은 위 행에 기록. [이어가기](docs/MOBILE_TEMPLATE_SELECTION.md). |
| Template click handoff repair | Preserve template clicks for the next Codex request and reopening the same gallery. | Done | 2026-10-06 common HTML Design Helper source, installed skill and current gallery updated. Enlarged preview can explicitly select; task/path-scoped browser persistence restores the selection URL; clear removes it. 160 tool tests, skill validation and actual click/Enter/reopen/clear/Escape/390px checks pass. Test preference remained isolated; no report template applied or public site changed. |
| Original report template selection | Choose an existing polished source template, then fit report data into its actual editing frame. | Done | User explicitly selected html5up-editorial on 2026-10-07 and requested implementation for each research item. Original gallery and 8 captures retained; original Editorial source/license downloaded and actual CSS reused. Scoped/source-hash validated selection recorded at revision 6. |
| Whole report layout comparison | Show different whole report layouts from the same MCP Apps content. | Deferred | All three custom layouts rejected by user; previous decision-first recommendation withdrawn. Content preservation, 390px and keyboard checks passed, but appearance was not accepted. Files and captures retained as negative references. Superseded by original-template selection. |
| Report HTML editing workflow | Fit report data into the selected original template through HTML Design Helper. | Done | Editorial selected and applied to the data-driven main/all reports. Baseline and pre-Editorial copy retained; new offline MCP report and selectable review produced. Original font/palette/layout/spacing preserved with documented Korean/reading adaptations. Runtime tested independently of the script-disabled review selector. |
| Expandable research explanations | Store teachable concepts, request flows, terms and examples independently of report design. | Done | Ten reports / 26 chapters, MCP Apps seven; five official teaching references. Additive v1 contract, native disclosures and immutable update batch. 66 tests, compileall, publish/brief/desk/review, images and 305 links pass. Ten expanded reports + main fit 390px; MCP also 430px, Enter/Space and independent toggles verified. Deployment 37209001838 succeeded (2m10s); public 475 records / 11 reports, ten authored documents equal, revisions 2, CSS 1916317e63ed matches Git. Live main/report, official quickstart/back and console pass. Captures, two tabs, raw evidence and local test server retained; editing guidance updated. |
| Initial development research reports | Research official development information and generate a curated main page and linked evidence reports. | Done | Ten reports / 21 distinct official or first-party URLs, checked 2026-10-04. Local 354 source records / 11 reports; public 360 / 11. Sourced tables, numeric comparisons, once-only batches, stable URLs. 63 tests, compileall, publish/brief/desk/review and images pass; 13 pages / 271 links verified. All ten reports + main fit 390px; main and demand/revenue 430px checked. Google pause notices confirmed in browser. Deployment 37133263430 succeeded (2m15s); ten public documents match inputs, CSS 22fb84de3dc9 matches Git. Main/report tabs and captures retained. Weekly automation remains pending. |
| Research data and presentation separation | Collect/export structured research independently of HTML/CSS and render the representative report from the same data. | Done | Version 1 contract, authored SQLite documents/revisions, research-data JSON-only command, data-driven preview. Actual local refresh: 325 source records and one existing report; 29 web files unchanged. 59 tests, compileall, publish/brief/desk/review, images and 40 links pass. Deployment 37126426967 succeeded; public JSON 339 records/one identical report. Main→report/back, 390/430px no overflow, proportional chart/threshold, keyboard disclosure and console checked; CSS 60797995360d matches committed source. Other layouts and weekly automation remain pending. |
| Research delivery research and plan | Compare professional briefing patterns and plan homepage, one-page reports, evidence links, and editorial selection. | Done | Official Feedly, AlphaSense, Axios HQ, Thoughtworks, CIA, NN/g, and ODNI references checked on 2026-10-03. docs/RESEARCH_EXPERIENCE_PLAN.md separates observed features from proposals. Documentation-only verification; no runtime or deployment change. |
| Development information scope | Broaden developer research beyond monetization opportunities and align existing AI information. | Done | Curated development changes, support/participation and market/business reports; broader public label applied. Existing topic IDs and archive routes preserved. Opportunity requirements remain a subtopic outline; weekly deep review remains pending. |
| Executive briefing homepage and reports | Curated cross-topic overview leading directly to concise reports and official evidence. | Needs review | Current researched main groups development changes, support/participation and market/business; ten selected reports plus earlier storage report. Subject headlines, outline summaries, source tables/charts, result and references; no prototype instructions. Implementation/public checks pass (63 tests, 390/430px, 271 links, deployment 37133263430, CSS 22fb84de3dc9). Main and representative report open for Theo's continuing design review; data remains independent. |
| Weekly development review and changed-only publishing | Review development sources once a week and publish only meaningful new or changed content. | Not started | User direction starts in the week of 2026-10-05; day/time and urgent exceptions remain open. Requires review/change records and conditional publishing. Existing daily workflow and other topics are unchanged. |
| Developer opportunity HTML outline | Additional research domain with eight categories, objective dashboard placeholders, report template, and HTML download. | Done | User selected HTML/categories/requirements only. 49 tests, JS/compileall, publish/brief/desk/review, images pass. Cloud runs 37115938414 and 37116097035 succeeded. Main/category/template navigation, corrected parent/archive links, standalone HTML, keyboard outline, 430px tables/no overflow checked. Original archive 165 records/3 topics at 12:27:29 KST preserved. Source links remain candidates; no live opportunity collection. |
| Opportunity collectors and verification | Source adapters, structured program storage, canonical deduplication, evidence checks, and change events. | Deferred | Original requirements now describe an opportunities subtopic within broad development information; see docs/RESEARCH_EXPERIENCE_PLAN.md. No new live collector, database table, or verified program has been added. |
| Opportunity daily reports and filters | Original three-stage daily workflow proposal, charts, and real-data filters for opportunities. | Deferred | Original proposed schedule is superseded by the user's weekly development review direction. Runtime daily collection remains unchanged; real filters and metrics are still pending. |
| Report tree scaffold | Main, research topic, subtopic, and source-note document views with a shared editable HTML/CSS/JS shell. | Done | 46 tests, JS syntax, publish/brief/desk/review, and image checks pass. Cloud deployment 37115050077 succeeded; desktop route chain, report/source/contents links, keyboard and 430px mobile tree, search/filter, archived report routes verified. Live 245 records; original cloud archive remains 165 at 12:27:29 KST. Review/conclusion pending. |
| Multi-topic research hub | Main research library with independently addressable topics and configurable public feeds. | Done | Topic registry and RSS/Atom collection added; 45 tests pass. Two cloud refreshes/deployments verified (37113326705, 37113583835), 230 public records. Search, three topic pages, topic-specific health, accumulated defaults, preserved archive, and 430px layout checked. |
| GitHub Pages publishing | Public dashboard with search, official links, and dated briefing snapshots. | Done | Live at https://hansihoo.github.io/signal-desk/; search, topic filters, archive navigation, and 430px mobile layout verified. |
| Daily cloud collection | GitHub Actions refreshes public sources daily and restores accumulated state from release assets. | Done | Daily 08:17 Asia/Seoul (approximate); two successful cloud runs, release restore/save verified, 165 to 177 public records, first daily briefing preserved. 39 tests pass. |
| AI developer briefing | Famous LLM, AI platform, open-source release, and research news as a 3-page expandable developer brief. | Done | Added `ai-news` and `issues`; `이슈 뽑아줘` maps to latest 7-day AI issue pull. Verified live items, page PNGs, py_compile, and unittests. |
| Housing notice MVP | 청약/공공임대 공고를 수집, 저장, 검색, 리포트화하는 첫 MVP. | Done | 서울주거포털 LH/SH 웹 소스 수집 검증 완료: LH 10건, SH 8건. |
| Searchable local store | Codex 질문 대응을 위한 SQLite 저장소와 검색 기능. | Done | FTS5 가능 시 인덱싱하고, 표준 라이브러리 기반 semantic-lite 검색을 함께 사용. `search`와 `context` 검증 완료. |
| Mobile visual briefing | 모바일 공유용 HTML 브리핑과 이미지 추출. | Done | `site/latest.html` 생성 및 Edge headless 기반 `reports/latest.png` 추출 검증 완료. |
| Automation docs | Codex/n8n/changedetection 연동을 위한 운영 문서. | Done | GitHub Actions 일일 수집과 Pages 배포가 활성화됨. 별도 Codex/n8n 분석 자동화는 후속 선택 사항. |
| MVP completion contract | 중간에 멈추지 않도록 목표, 완료 기준, 반복 검토 루프를 문서화. | Done | `docs/MVP_GOALS.md` 추가. 완료 기준 명령과 모바일 브리핑 규칙 정의. |
| Concise mobile briefing | 청약 주택 소식을 390px 폭 모바일 이미지로 전달하는 간결 브리핑. | Done | `brief` 명령 추가. `site/brief.html`, `reports/brief.png` 생성 검증 완료. |
| Automated review loop | 개발 후 문제를 찾고 수정하기 위한 자체 검토 명령. | Done | `review` 명령 추가. 데이터, HTML, 카드 수, PNG 폭 제한 PASS. |
| Seoul/Gyeonggi scoped housing cards | 서울·경기 공고만 남기고 카드에 주소, 면적, 공급, 가격, 조건을 표시. | Done | LH 서울/경기 필터 소스 분리. 상세 HTML에서 소재지, 면적, 공급, 조건, 일정 추출. 가격은 HTML에 없으면 `원문/PDF 확인`으로 표시. |
| Codex handoff documentation | 코드를 보지 않아도 다음 Codex가 프로젝트 목표, 기능, 운영, 데이터 구조를 파악할 수 있는 문서 세트. | Done | `README.md`, `docs/HANDOFF.md`, `FEATURES.md`, `ROADMAP.md`, `OPERATIONS.md`, `DATA_MODEL.md`, `DECISIONS.md` 정리. |
| Tabbed mobile desk | 여러 소식 도메인을 탭으로 분리하고 선택한 탭만 모바일 이미지로 추출하는 브리핑 화면. | Done | `desk` 명령 추가. `summary`, `housing`, `weekly-news` 탭과 `reports/desk-*.png` 출력 지원. 문서형 모바일 디자인으로 재정리하고 뉴스/청약/요약 이미지 확인 완료. |
| Weekly big-news source research | 경제, 정치, 사회, 연예 등 7일간 큰 뉴스를 수집하기 위한 기존 오픈소스/도구 조사. | Done | GDELT, Media Cloud, Miniflux, FreshRSS, Newscope 후보 정리. `docs/NEWS_TOOLS_RESEARCH.md`에 기록. |
| Weekly big-news collector | 주간 빅뉴스 후보를 실제로 수집, 중복 제거, 점수화, 요약 탭에 반영. | Done | `news --source auto` 추가. GDELT 429 시 한국어 Google News TOP+WORLD RSS 묶음으로 대체. 정치 뉴스는 비정치 뉴스 뒤로 낮추고 화면에는 최대 2개까지만 표시. unittest 13건 및 이미지 검증 완료. |
| Career jobs briefing | 경력 이직 공고를 지정 필드로 정규화하고 모바일 jobs 탭에서 표시. | Done | `job_items`, `jobs --input`, `desk --tab jobs` 추가. 회사명/공고명/하는일/자격요건/우대사항/지역/10년차 연봉/마감일/링크 표시. unittest 18건 통과. |
| Saramin jobs live adapter | 사람인 Open API에서 경력 이직 후보를 수집해 `job_items`로 저장. | Done | `jobs --fetch saramin` 추가. `SIGNAL_DESK_SARAMIN_KEY` 필요. 경력직/fit score 필터, 별도 연봉 추정 매핑 지원. 키 없는 실패 종료코드와 unittest 22건 통과. |
| Wider mobile desk design | 탭형 HTML 화면을 390px에서 645px 중심의 모바일 문서 페이지로 확장. | Done | `desk/news/jobs` 기본 폭 645px, 가운데 정렬, 카드 여백/타이포/지표 블록 개선. `brief` 390px 계약은 유지. |
| Profile-based housing filter | 로컬 프로필을 기준으로 명확히 가능성이 낮은 청약 공고를 숨긴다. | Done | `--profile`, `SIGNAL_DESK_PROFILE_PATH`, `--show-profile-excluded` 지원. unittest 27건, `collect`, `brief`, `desk --profile`, `review` PASS 및 이미지 확인 완료. |
| Detailed housing tab cards | 청약 탭을 긴 문서형 카드로 바꾸고 위치·면적·공급·가격 스냅샷을 넣는다. | Done | desk 기본 폭 645px, 청약 스냅샷 카드, 확인 포인트 추가. unittest 27건, `desk --tab housing --profile`, `brief`, `review` PASS 및 이미지 확인 완료. |


## 에이전트 활용 기술 7개 조사 계획 페이지 — 2026-10-13

사용자가 지정한7개 기술을 각1페이지로 등록: 새7ID, 총28큰목차/84세부질문. 현재목차·조사계획 단계이며 상세리서치·환경별설정·실행사례는후속작성이다. 로컬54보고서/170판, 기존47/163·모델·원문보존,154시험/7품질검사·실제390/1280px14페이지 검증. 공개반영은완료기록을따른다. [기술별페이지와운영계약](docs/AGENT_TECH_PAGES_PLAN.2026-10-13.md).

공개등록완료: source5aadc78/[Pages38353077798](https://github.com/Hansihoo/signal-desk/actions/runs/38353077798) success14:48:21KST. 공개새7계획및54/170,이전47/163·공개모델820/822·원문15/16보존과9HTTP/실제목록7편·390px확인. 상세본문·실습은후속범위다.


## 2026-10-14 모델 일일 검토

Gemini4Argon은 기존 모델의 공개 확대다. 공식 사양·8평가·기간요금의3비교표와 장단점 소개 및 facts11행을 새 불변배치로 등록했다. 모델 소개 형식과Editorial을 재사용했다. quality1편·독립내용검토·154시험·246HTML/23011참조 및1280/390px화면/필터/이력 검사 통과. 55보고서/171판,831관측/833판,15원문/16판; 이전 공개54/170,820/822,15/16내용 보존. 주거review는 기존 활성0으로11Pass1Fail이며 모델 실패와 분리한다. 원격/공개는 후속 확인. 상세: docs/AI_MODEL_REVIEW.2026-10-14.md.


공개확인: sourcee3fbb32/Pages38466300945 success05:55:45KST,9HTTP200,검토입력동일/이전판저장시각보존. 공개1280/390px소개와390px11기록필터/오류0확인. 상세와필수근거보존범위는위검토문서.


## 2026-10-14 전체 모델 비교표 연결

별도 전체표 preview/ai-models.html에서 공식 평가값과 원문 단위 요금을 열로 표시하고 공식 평가와 요금 보기·모델 소개 이동 링크를 추가했다. 소개와 전체표를 함께 발행하는 완료 기준은 docs/AI_MODEL_RESEARCH.md에 명시했다. 전체154시험·JS·publish/brief·1280/390px 필터/정렬/CSV/출처/이력/내부이동 검증 통과. 55/171보고서·831/833관측·15/16원문 내용 보존; 원문 확인일 갱신이나 새 사실 입력은 아니다. 주거 활성공고0은 별도 제한. 원격/공개 확인은 후속 기록. 상세 docs/AI_MODEL_REVIEW.2026-10-14.md.


전체표 공개확인: source4f74e1d/Pages38483167790 success08:18:50KST,4HTTP200. 공개55/171·831/833·15/16의내용/저장시각기준선동일,1280/390px공식11행의수치/열선택·소개이동·넘침/오류0 확인. 필수근거는위검토문서와D:/9_codex_temp/2026-10-14/signal-model-table.


## 2026-10-14 뉴스룸과 에이전트 기업 탐지 — 로컬 구현

기사 중심 Home, AI 소식 검색/기업/종류/페이지 이동, 기사와 원문 미리보기, 탐지 현황을 구현했다. 원문을 확인해 쓴 기사3편과 기존 수치 보고서55편의 읽기 형식을 분리했다. 공식13+AI Witness1 경로의 실제 목록 수집, 변경 시 저장과 실패 보존, 1시간 주기 로컬 워크플로를 준비했다. 기존 일일 모델 유지와 보고서/모델 판을 보존한다. 세부 검증·부분 확인 범위는 docs/NEWSROOM.md. 원격 commit/push/배포·시간별 예약 활성화는 수행하지 않았다.


## 2026-10-15 LFM2.5 모델 소개와 전체 비교표

10월 13일 신규 출시된 LFM2.5-24B-A2B 및 Base를 처음 등록했다. 소개 1편과 검토된 사양, API 요금 및 16평가의 4모델 facts 67개를 새 불변 publication 배치로 연결했다. 새 소개판의 작성 목적을 제목 아래 표시하고 기존 판 화면은 보존한다. 품질 게이트, 독립 에이전트 내용 검토, 영향 47시험, 31,653개 내부 링크와 1280/390px 필터 및 출처 검증 통과. 로컬 56보고서/172판, 898관측/900판, 원문 15개/16판이며 이전 내용과 저장 시각 보존. 원격과 공개는 후속 기록으로 확인한다. 상세 docs/AI_MODEL_REVIEW.2026-10-15.md.


LFM2.5 공개 확인 완료: source a6f645f / Pages38634858381 success 2026년 10월 15일 05:49:06 KST. CI154시험과 클라우드 주거 review 통과. 공개 소개와 전체표 등 4HTTP200 및 검토 입력/67facts 일치, 이전 공개 55/171과 831/833 및 15/16 보존. 실제 공개 1280/390px 소개와 전체표의 수치, 요금, 출처 및 판 기록 확인. 상세 docs/AI_MODEL_REVIEW.2026-10-15.md.

## 2026-10-15 Home 1,400px와 기업·주제 탐색 — 로컬

요청된 홈 폭과 넓은 화면의 좌측 기업·주제 / 가운데 기사 / 우측 최신 소식 배치를 구현했다. 작은 화면은 접기 메뉴와 한 열 기사로 전환한다. 기사740px, 기존 수치 보고서 형식과56/172보고서·898/900관측·15/16원본을 보존했다. 관련33시험,7화면폭, 기업/주제/검색 이동과255참조 누락0 확인. 기존 주거 활성0과 내보내기 프로세스 종료 지연은 별도 제한이다. 세부 docs/NEWSROOM.md. commit/push/공개배포와 예약 변경 없음.


## 2026-10-15 뉴스룸과 넓은 Home 공개 배포

source91dc2ed/98b5d59, Pages38673609116 success11:59:03KST. 1,400px Home/기업·주제/최신 소식/기사3편과 공식13+AI Witness1경로를 공개했다. CI170시험·cloud housing review 통과, gzip 전송 해제 결함 재현/수정 후14/14성공. 매시23분 목표 workflow 활성, Watch38673913846 success12:00:13KST:122후보/신규0·수정0·실패0/changed=false 및 상태저장·배포 생략 검증. 기존 일일05:00KST 유지. 공개56/172보고서·898/900모델·15/16원본/시각과13과거 브리핑SHA 보존,24HTTP200/실제4폭·기업·주제·검색·기사740px·모델표 확인. 미발행7기술MD/활용/FDE입력6파일SHA 유지·배포제외. [결과와 제약](docs/NEWSROOM_PUBLICATION.2026-10-15.md).


## 2026-10-15 빈 최신 소식과 한국어 본문 수정

수집 목록을 읽을 기사처럼 연결한 결함을 수정했다. 신규 한국어6편/기존3편, 홈·AI 소식은 검토 본문에서 선택하고 원어 탐지는 news-sources.html에서 원문으로 직접 연결한다. news-420과 중복 source ID는 같은 원문의 한국어 본문을 제공하고 미집필 옛 링크는 원문으로 이동한다. 수집 단계의 누락 설명 안내와 export 대체를 제거했다. 변경 전3시험 실패/전체174시험 통과, 실제390px 본문·홈·검색·원문 직결과25개 다른 DB테이블/기존3기사 정확 보존. 최종 영향 시험과 공개 상태는 docs/NEWS_CONTENT_REPAIR.2026-10-15.md의 후속 기록. 시간별 탐지는 집필 자동화가 아니며 유료 API를 켜지 않았다.


## 2026-10-15 한국어 소식 내용 수정 공개 확인

source225790a/Pages38676984996 success12:37:22KST, CI175시험33.744초와 cloud review 통과. 공개 한국어9기사 입력·본문·출처 일치,440원문 직접 연결과 LFM옛 숫자링크news-2286의 전체본문 확인. 실제 공개 홈·기사와 로컬390/770/1920px, 원고/검색/이동 검증. 공개56/172·898/900·15/16·저장시각 및13과거 브리핑SHA exact. Home 캡처 helper는 PNG후timeout/소유프로세스정리, LFM exit0; 두PNG 직접검토. 미발행 파일6개와 기존 사용자 변경 보존. 정본 docs/NEWS_CONTENT_REPAIR.2026-10-15.md.


## 2026-10-16 AI 모델 증분 발행

공식 10월 15일 공개를 16일에 확인한 Super VL·Bolt 74B·Spark Open 소개 3편과 전체 비교표의 105사실을 같은 불변 배치로 준비했다. Spark는 기존 모델의 공개 가중치 판이며 E4B 예정·Apertus 후속 글·기존 제공 확대는 신규에서 제외했다. 작성자 자체 내용 검토/스키마/quality3/로컬 검색 갱신과 390px 소개·표 필터·요금·출처·이력을 확인했다. 주거 활성0과 Windows 시험 HTML 잠금은 별도 기록. 배포 검증 상태와 제한의 정본: [검토 기록](docs/AI_MODEL_REVIEW.2026-10-16.md).


2026-10-16 모델 공개 확인 완료: source0fec284 / [Pages38803860087](https://github.com/Hansihoo/signal-desk/actions/runs/38803860087) success05:43:59KST. CI175/47.412초와 cloud review Pass. 공개59보고서175판/1003관측1005판, 새3소개·105사실 및 기존56/172/898/900/Theo15/16의 11보존·일치검사 통과. 공개 모바일 소개/전체표 검색·요금·출처·이력 및 목록 필터 확인. 임시 생성물 정리는 자동 승인 정책 차단으로 보존; [상세](docs/AI_MODEL_REVIEW.2026-10-16.md).


### 2026-10-18 AI 모델 갱신

DeepSeek V4.1 Flash1017 기존계열갱신의소개1편과전체표68관측/63표시필드정정판을동시등록. Theo15/793동일/실패0. 자체원문검토/품질/검색/로컬publish완료,제출/공개검증결과는 docs/AI_MODEL_REVIEW.2026-10-18.md에누적한다.


### 2026-10-18 AI 모델 공개 완료

DeepSeek V4.1 Flash1017은기존가중치갱신으로소개1편/누적표68최종관측을동시반영했다. source d8b7770/Pages39065753514 성공,182CI시험/공개17보존검사/PC·모바일9검사통과. 공개67보고서187판/모델1202관측1278판과기존전체이력보존. 상세 docs/AI_MODEL_REVIEW.2026-10-18.md.


### 2026-10-19 Live 후속 모델 보완

10월15일 발표된GPT-Live-1.1/Quip 누락을소개1편과전체표78관측으로함께보완했다. 오늘신규출시로표시하지않는다. 품질/검색/로컬publish완료,제출/공개결과는 docs/AI_MODEL_REVIEW.2026-10-19.md에누적한다.


### 2026-10-19 Live 소개와 전체표 공개 완료

소스b060934/Pages39162773584 성공(05:22:47KST). 공개68문서/188판·모델1280관측/1356판, 이전자료 exact 보존. 제출/CI 각182시험·공개17검사·브라우저15검사 통과. 15일 발표 누락 보완이며 오늘 신규 출시로 재집계하지 않는다. [검증 기록](docs/AI_MODEL_REVIEW.2026-10-19.md).


## 2026-10-19 사업기획 주간 검토

사업3편을 같은ID6판으로 누적: 충주 제조AI 실증 연장과 첨부 날짜 충돌, 종료/하노이·조달 일정, 한컴 전시 데모·예정 베타와 MS/Adobe 제공 조건. 공식 선택 원문·첨부의 실제 범위와 실패를 구분했고 사내3건은 외부에만 갱신했다. 상세는 [주간 검토](docs/BUSINESS_REVIEW.2026-10-19.md). 검증·배포 결과는 해당 기록에 연결한다.


2026-10-19 사업 주간 공개 완료: 소스a5ff714 / Pages39180322501 성공, 제출182시험과 실제 공개26검사·7주소, 사업3편6판의 원고 일치·기존188판 보존. 공개 화면390/1280px와 필터/검색/이전 판을 확인했다. 실제 자격·첨부 불일치/미독·제품 실행은 미확인으로 유지한다. [완료 근거](docs/BUSINESS_REVIEW.2026-10-19.md#2026-10-19-공개-검증-완료).


### 2026-10-20 MiniMax M3.1 Flash 정식 공개 반영

19일공개된정식모델을Preview와구분해소개1편/전체표113관측으로함께등록했다. 공급사/AA의장단점·측정차이와표준요금,가중치문구충돌/미확인,기존M2.5/M2.7의전환을보존한다. 품질/로컬publish·지식검토/검색반영을마쳤으며 제출·공개 결과는 docs/AI_MODEL_REVIEW.2026-10-20.md에 누적한다.


2026-10-20 모델 공개 완료: 소스762c102 / Pages39318316081 성공. 제출·CI182시험, 공개18검사/3주소, 소개·요금상세390/1280px와 검색/개발사·추론 필터/출처·확인일/기존2판 이력을 확인했다. 새소개1편과113관측은 원고와 일치하고 기존191보고서판·1356모델판·Theo16판을 보존했다. [완료 근거](docs/AI_MODEL_REVIEW.2026-10-20.md#2026-10-20-공개-검증-완료).


### 2026-10-21 모델 증분 검토

Mercury3(19일),Sugar Glider120B(20일)와기존Maxwell의19일LTX적용을소개3편/전체표90관측으로함께등록했다. 비교의열세·설정·정상/할인·예시요금및접근한계를보존했다. 품질/로컬publish/지식검토·검색반영완료. 제출·공개결과는 [당일기록](docs/AI_MODEL_REVIEW.2026-10-21.md)에누적한다.


2026-10-21 모델 공개 완료: 소스0e7a26f / Pages39491661716 성공. 제출·CI182시험,
공개25검사/5주소와 실제390/1280px·검색·필터·출처·단위·이전 판을 확인했다.
소개3편과90관측을 함께 발행하고 기존192보고서판/1469모델판/Theo16판을 보존했다.
[완료 근거](docs/AI_MODEL_REVIEW.2026-10-21.md#2026-10-21-공개-검증-완료).


### 2026-10-21 중요 도구·사건 발견 보강

수신 후보 저장과 표시 제한 분리,21개 발견 경로,업무 영향·대기 공정성,판별 원문/후보 판/보류 재확인/알림 outbox와 공개 backlog 복구를 구현했다. 과거 raw91후보 복구와 REA 기존 소개/6.7.0 후속 변경의 실제 원문 검토를 완료했다. 테스트·예약·원격 운영 결과는 [검증 기록](docs/SIGNAL_DISCOVERY.2026-10-21.md)에 누적한다.


2026-10-21 발견 보강 공개 완료: db1d0f6 정상 push / Pages39517474446 전체196시험·배포 성공.
시간별 수집/상태 저장/Pages와 실제 HNRSS 실패 보존→복구39518634421을 확인했다.
공개24검사·5주소,기존 보고서/모델/Theo판과 뉴스 최초발견일 보존,실제 검색/출처 선택 및
모바일/데스크톱을 확인했다.이 채팅의 중요 원문 검토 automation-2를 ACTIVE·매시간45분으로
연결했고 기존 모델/사업 예약은 유지했다.PC/앱 중단 중 후보는 클라우드에서 누적하며
미검토1401건은 전수 독해 완료가 아니다.[범위·실패·복구·예약 근거](docs/SIGNAL_DISCOVERY.2026-10-21.md#2026-10-21-원격예약공개-검증-완료).


### 2026-10-21 09:47 중요 원문 검토 예약 첫 실행

자동화 automation-2의 첫 실행에서 공개 backlog를 복구하고 현재33경로 수집을 확인했다.
24후보의 제목/발췌와 별도 목록·위클리를 선별해19결정/중요5알림을 현재 후보 판에 등록했다.
OpenCode17일사건은 늦은 보완,DeepInfer는20일코드,TorchTPU는19일0.2.0제공,
Claude Code305는권한변경,Vercel은19일도구소개로 구분했다.검토·검증·원격 결과는
[첫 실행 기록](docs/SIGNAL_DISCOVERY.2026-10-21.md#첫-예약-실행--2026-10-21-0947-kst)에 누적한다.


첫 시간별 검토 공개 완료:56a7c0b/Pages39525627478 성공.196CI시험·21공개검사/4주소와
19결정(총21검토)/새중요5건·수신확인총6알림,이전문서/모델/원문판보존을확인했다.
확인당시출처실패0,공개미검토1438이며실제도구실행·기사집필·전수검토는아니다.
[공개결과와근거](docs/SIGNAL_DISCOVERY.2026-10-21.md#첫-예약-실행--2026-10-21-0947-kst).


### 2026-10-21 주요 이슈 일일 브리핑과 큰 사건 별도 알림

사용자 요청에 따라 전 후보 개별 결정 기록·매 실행 공개 배포 의무를 없앴다.
일일 브리핑 ai-2는 매일09:00 KST, 기존 automation-2는 매시간45분에 큰 사건만 확인한다.
두 예약의 ACTIVE 상태·동일 채팅 연결·프롬프트/주기를 실제 설정에서 확인했고,
매일05:00 모델 및 월요일09:00 사업 예약은 변경하지 않았다.
선정·원문 확인·중복 방지·최소 기록·전달 형식의 정본은 [발견 운영](docs/SIGNAL_DISCOVERY.md)이다.
이번 변경은 예약/운영 문서이며 수집기·화면·공개 콘텐츠를 수정하거나 새로운 일일 실행을 완료한 것은 아니다.


### 2026-10-21 국책사업·유사 기업 방향을 핵심 관심으로 반영

국책사업 소식과 유사 기업 방향을 일일 주요 이슈 및 큰 사건 별도 알림의 핵심 관심으로 명시했다.
기존 ai-2/automation-2 예약의 이름·프롬프트만 변경하고 주기·채팅·기존 모델/주간 사업 예약은 보존했다.
사업은 AI 대기열 외 공식 공고·기업 발표를 직접 탐색하며 적합성·준비 시점·방향 변화로 선정한다.
사업 기준은 docs/BUSINESS_PLANNING.md, 전달 주기/최소 기록은 docs/SIGNAL_DISCOVERY.md를 따른다.
이번 작업은 운영 기준·예약 변경이다. 신규 사업 자동 수집기 구현이나 실제 공고/기업 원문 재검토·공개 콘텐츠 갱신은 수행하지 않았다.


### 2026-10-21 일일 확인 항목·공식 목록 사전 조사와 빠른 취합

매일 답할5개 질문과 국책/유사 기업의 공식11경로를 준비했다.7경로는 로컬 목록 취합,4경로는 브라우저 보완이다.
새 daily_research 모듈/카탈로그는 기존 보고서·모델 DB와 분리한 SQLite/raw에 첫 기준선·변경·출처 상태를 보존한다.
실제 첫 취합172관측을 baseline으로 저장했고 캐시7재사용/강제 재확인 새·변경0을 확인했다. 원문/첨부·전수 공고 검토는 아니다.
일일/큰 사건 예약에 준비 명령·검증된 출발점·브라우저 공백과5개 질문을 연결하고 기존 주기/모델/주간 사업 예약은 보존했다.
[실행 절차·범위·검증](docs/DAILY_RESEARCH.md). GitHub 사업 전수 수집/공개 화면 연동이나 신규 소식 알림을 완료했다고 보고하지 않는다.
제출 대상만 분리한 전체209시험이160.821초에 통과했다. 이전의 다른 작업 변경은 제출에 포함하지 않는다.


일일 준비 보강: 기존/미변경/baseline 공고도 KST 기준7일 안의 목록상 마감을 별도 후보로 출력한다.
실제 로컬 대기열에서 변경0이어도 마감 후보5건(하노이 포함)과 날짜 미정2건을 구분했다. 이는 원문 자격/마감 확정이 아니다.
관련53시험 통과. 두 알림 예약에도 deadline_hints 원문 재확인·중복 방지를 연결했다.


일일 조사 준비 공개 검증 완료: 기능 최종4b6516c / Pages39532828828 성공,CI212시험·brief/review·배포 통과.
공개72보고서/195이전판·1483모델관측/1559이전판·Theo15/16판·기존 알림 보존과 사업/모델/가이드3주소HTTP200을 확인했다.
로컬 준비 캐시는 공개 데이터에 포함하지 않는다. 일반 뉴스 동일 원문1건의 ID/최초수집시각 변경은 별도 기존 현상으로 기록했고 해결/전량 보존 성공으로 보고하지 않는다.


회사 프로필 국책사업 선별 연결(2026-10-21): 조사한 회사 기준으로 일일/시간별/주간 예약3개가 신청 판정·참여 역할·적합 이유·추가 확인 조건·KST 마감과 공식 근거를 함께 준비하도록 변경했다.
운영 정본은 docs/BUSINESS_PLANNING.md이며 회사별 사실·현재 프로필 포인터·위키 근거는 외부 사내 작업 공간에만 둔다. 기존 예약 주기/대상 채팅과 매일05:00 모델 예약은 보존했다.
포인터 해시/판/법인, 예약 저장 필드와 기존 경북 공고의 확인 필요 판정 유지, 사내 프로필/DB 불변을 확인했다. 이번 작업은 운영 지침 변경이며 수집 코드·사이트·신청 제출은 변경하지 않았다.


오전 일일 확인으로 통합(2026-10-21 최신 사용자 요청): 시간별 원문 확인·수시 별도 알림을 중단하고 큰 기술·사업 사건을 ai-2 매일09:00 KST 브리핑에 통합했다. automation-2는 PAUSED이며 시간별 주기도 제거했다.
GitHub agent-news 후보 수집은08:00 KST 하루 한 번으로 변경했다. 모델05:00·사업 월요일09:00 주기는 유지한다. 회사 기준 신청 판정/역할/확인 조건은 일일·주간에서 이어받는다.
저장된 예약 상태/주기/채팅·프로필 연결, workflow의 일정 이외 내용 불변과 관련40시험을 확인했다. 이전 시간별 운영 기록은 당시 이력이며 현행 정본은 docs/SIGNAL_DISCOVERY.md다.


### 2026-10-22 모델 증분 검토

Granite Speech와Nemotron Retriever소개2편/전체표109관측을동시등록했다. 카드출시일/기존모델갱신,상반된평가와원문모집단/단위/가격미확인을보존했다. Kumo9월출시와Nano Banana기존판은신규로추가하지않았다. [원문범위·검증](docs/AI_MODEL_REVIEW.2026-10-22.md).


2026-10-22 모델 공개 완료: 소스275303a / Pages39669203075 성공.
CI212시험과 공개22검사, 실제 데스크톱/390px 화면·검색·필터·단위·출처·이전 판을 확인했다.
소개2편과109관측을 함께 발행하고 이전195보고서판/1559모델판/Theo16판을 보존했다.
[배포·검증·미수행 범위](docs/AI_MODEL_REVIEW.2026-10-22.md#2026-10-22-공개-검증-완료).


## 2026-10-23 모델 소개와 전체표

Flint21일공식체크포인트의누락보완과OlmoEarth22일모델/데이터발표를소개2편/전체표87관측에함께반영했다. 날짜·평가조건·반대결과·무료경로와표준미확인요금·이전판과라이선스제약을보존한다. 관련품질/검색/로컬출력을확인했고공개검증은후속기록한다. 미공개PHP/KB변경은제출하지않는다. [실제범위와결과](docs/AI_MODEL_REVIEW.2026-10-23.md).


2026-10-23 공개 확인: 최종45025d3/Pages39850038921 성공05:38:37KST. CI212시험/공개22검사와 실제 PC·390px/필터/출처/이력 검증 통과. 공개76보고서/199판·1679관측/1759판, 이전74/197·1592/1668·Theo15/16 정확 보존. [근거와 한계](docs/AI_MODEL_REVIEW.2026-10-23.md#2026-10-23-공개-검증-완료).


## 2026-10-23 문서 AI 기능의 일일 조사 범위

MS Office Copilot 같은 문서 AI의 새 작성·실제 편집·분석·검색·구조화·협업 기능을 핵심 관심으로 추가했다. [조사 정본](docs/DOCUMENT_AI_RESEARCH.md)과 일일 출처에 제품별 공식 원문 2경로를 연결했으며 기존 자동 목록 7개를 유지하고 수동 확인은 6경로가 됐다. 발표·미리보기·실제 배포와 앱/요금제·한국어/지역·파일/권한 조건을 구분한다.

기존 ai-2 오전 09:00 KST 브리핑의 지침을 갱신하고 일정·채팅·상태를 다시 확인했다. 모델·주간 사업·중지된 시간별 예약 파일은 변경하지 않았다. 관련 16시험 통과, plan과 collect의 7캐시/6 browser_required 구분을 확인했다. 원문 연결과 선택한 절의 독해이며 전수 기능/실행 검증이나 새 기사·HTML 발행은 아니다.


### 2026-10-24 AI 모델 검토

신규 Kimi K3.1 Pro·Bolt E4B·Canva Craft 소개와 전체표 공식 관측145건, 기존 MiniMax 가중치 제공 확대판을 추가했다. 출시/늦은 확인/기존 모델 제공 확대를 구분하고 사양 표의 혼합 확인일을 불변3판으로 보완했다. 관련61시험과 품질 검사를 통과했다. 공개 배포·모바일/필터/이력 확인은 진행 중이다. [검토 기록](docs/AI_MODEL_REVIEW.2026-10-24.md).


2026-10-24 모델 공개 검증 완료: Pages40021238734 성공. 소개3편·MiniMax 제공 확대3판과 전체표145관측을 공개 화면/모바일/필터/출처/이력에서 확인했고 기존 공개 이력을 정확히 보존했다. [완료 기록](docs/AI_MODEL_REVIEW.2026-10-24.md#공개-배포와-실제-화면-검증-완료).


### 2026-10-25 모델 누락 보완

Baseten 판별 모델2종과Voxtral3 음성 모델4종의20/21일공개를 소개2편/전체표70관측으로함께보완했다. 출시/현재재평가판,상대열세,한시무료/분/문자요금과공식설명충돌을보존한다. 품질/로컬출력/현재본문지식검토와검색완료이며 제출·공개 결과는 [당일 기록](docs/AI_MODEL_REVIEW.2026-10-25.md)에누적한다.


2026-10-25 모델 공개 완료: 소스3da86b7/Pages40129706912 성공, CI212시험과공개24검사 및실제PC/390px필터/요금/이력검증통과. 소개2편/70관측을함께발행하고이전79현재/204보고서판/1824관측/1904모델판/Theo15/16을정확보존했다. [완료범위와한계](docs/AI_MODEL_REVIEW.2026-10-25.md#2026-10-25-공개-검증-완료).


## 2026-10-26 AI 모델 누락 보완

LightOn의19일 SlideOn/mSlideOn 발표를26일 뒤늦게 소개1편/6표와전체표20공식관측으로함께보완한다. 생성형LLM/신규당일출시로표시하지않고희소검색모델의상대장단점과언어/가지치기/비용지표조건을보존했다. 새불변품질/사실배치와두manifest,현재본문의지식검토연결을갱신했다. 기존다른dirty작업은제출에서제외한다. 검증/공개완료결과는 [모델검토](docs/AI_MODEL_REVIEW.2026-10-26.md)에남긴다.


모델전체표평가값의명시적필드계약을r2불변배치로보완했다. 기존16평가관측의대표점수를연결하고별도지표36관측을더해최종1950관측/2046판,이번현행사실56관측을보존한다. 상세표시와기본평가셀표시를별도검증하며정본AI_MODEL_RESEARCH에완료조건을추가했다.


2026-10-26모델공개완료:c515aa7/Pages40230618786 success. 소개1편과현재사실56관측,공개82/207보고서·판과1950/2046모델관측·판을검증했다. 기존81/206/1894/1974와Theo15/16정확보존. PC1280/모바일390에서공식수치/필터/출처/이전판/요금미확인확인완료. 상세근거는 [모델검토](docs/AI_MODEL_REVIEW.2026-10-26.md).


## 2026-10-26 사업기획 주간 갱신

기존3편을 같은 ID의7판으로 갱신했다. 사이냅 이미지 의미 추출/MCP, GPU 베타의 이용 제한, 점프업 선행 과제·프로토타입, 하노이 접수 종료, 실제 명판VLM 공고의 전문 과업·계약 충돌을 반영한다. 회사별 증빙과 사내 과제는 외부 전용 저장소에만 보존했다. [검토 범위·검증](docs/BUSINESS_REVIEW.2026-10-26.md). 원격 배포·공개 검증은 해당 기록의 완료 절을 따른다.


## 2026-10-27 AI 모델 증분 검토

GPT-6.1 Terra26일신규와Rerank521일출시누락을소개2편/전체표77공식관측으로함께등록한다. 가격설명차이/상반된평가/기본잘림과제공조건을보존한다. 원문/자체검토와로컬품질검사를마쳤으며공개완료는 [당일검토](docs/AI_MODEL_REVIEW.2026-10-27.md)에추가기록한다.


## 2026-10-27 AI 모델 공개 검증 완료

GPT-6.1 Terra 신규 소개와 21일 발표된 Cohere Rerank 5 누락 보완을 전체 비교표와 함께 배포했다. 소스 `77983a1`, Pages [40395495440](https://github.com/Hansihoo/signal-desk/actions/runs/40395495440) 성공. CI 212개, 공개 검증 24항목, 브라우저 9항목과 실제 수치/모바일/이전 판 검증 통과. 공개 보고서 84개/214판, 모델 관측 2,027개/2,123판이며 기존 값과 이력을 보존했다. 상세 범위와 미확인 조건은 [검토 기록](docs/AI_MODEL_REVIEW.2026-10-27.md)에 있다. 다른 작업 변경은 제출하지 않았다.


## 2026-10-28 신규 모델과 원자료 날짜 보존

LFM3 모델군과 Genie 4 연구 미리보기의 27일 발표를 소개 2편과 전체표 73관측으로 함께 등록했다. 새 소개는 모델 비교/장단점/현재 제공과 요금 미확인을 보존한다. Theo의 기존 Terra 분석 원자료도 추가 수집했다. 행별 verifiedAt을 무시하던 정규화 원인을 고쳐 다른 행을 재확인한 것으로 바꾸지 않고 새 판으로 정정한다. 원문 단위 K는 임의 이진 환산 없이 새 facts 보완판으로 유지했다. 품질/로컬 검증과 실제 공개 결과는 [당일 모델 검토](docs/AI_MODEL_REVIEW.2026-10-28.md)를 따른다.


2026-10-28 05:42 KST: 모델 소개2편과 누적표의 실제 공개 검증을 완료했다. Pages40579396056 success, 기존 보고서/모델/원자료 판을 보존했다. [공개 검증 근거](docs/AI_MODEL_REVIEW.2026-10-28.md#원격-및-실제-공개-확인--2026-10-28-0542-kst).


## 2026-10-29 Carbon 모델 소개와 전체 비교표

28일공식발표Carbon을소개1편/5표와전체표62검토관측으로함께등록했다. 상대장단점과평가판/Harness,할인/표준요금과제한제공을보존했다. 품질/로컬출력/지식검토와검색을확인했으며제출·실제공개결과는 [당일검토](docs/AI_MODEL_REVIEW.2026-10-29.md)에기록한다.


Carbon공개완료:78acacf/Pages40762896056 success. 소개1편/전체표62관측과현재87보고서/217판·2169관측/2275판,기존모든모델/문서/Theo이력보존및실제PC/390px·필터·수치·요금·출처/이전판을확인했다. [검증기록](docs/AI_MODEL_REVIEW.2026-10-29.md).


2026-10-30 모델 상세 보완:27일Unlimited OCR2와28일Nemotron3.5Transcribe 소개2편/41사실을동시입력했고TheoCarbon원본1편을누적수집했다. 원문판차이·상대퇴보·정확단위와미확인을보존한다. 로컬품질/지식연결완료,제출소스/공개검증진행중. [현재검토](docs/AI_MODEL_REVIEW.2026-10-30.md).

2026-10-30 제출 소스 검증: 관련 입력만 분리한 소스에서 214개 테스트, 수집/publish/brief/review와 실제 Edge PC/모바일 검사를 통과했다. OCR 점수·Transcribe 분당 요금·원문·날짜·이전 판·Carbon 원본 표 기능을 확인했다. 공개 배포는 진행 중이며 완료 근거는 당일 모델 검토 문서에 추가한다.

2026-10-30 모델 공개 완료: b830d17 / [Pages 40949183564](https://github.com/Hansihoo/signal-desk/actions/runs/40949183564) 성공. 공개 소개 2편과 비교 사실 41건, Theo Carbon 원본 1편을 확인했고 기존 보고서/모델/원본 이력을 정확히 보존했다. 실제 공개 PC·모바일/필터·점수·분당 요금·이전 판 확인 완료. [최종 근거](docs/AI_MODEL_REVIEW.2026-10-30.md).


2026-10-31 모델 변경: Mistral Large 4의29일 개선 가중치 공개를 기존 소개4판과 전체표60검토관측으로 동시 보완했다. 상대열세/평가판·양자화/표준요금/라이선스·API미리보기조건을 보존한다. 로컬 품질·지식연결완료, 제출/공개검증진행중. [현재 검토](docs/AI_MODEL_REVIEW.2026-10-31.md).

2026-10-31 제출소스 검증: 214개테스트와수집/publish/brief/review 및Edge PC/390px통과. Mistral4판/정확단가·Cyber수치·출처/날짜·이전판을확인했고다른작업은제외했다. 공개배포진행중. [실제범위](docs/AI_MODEL_REVIEW.2026-10-31.md).

2026-10-31 Mistral 공개완료: bb0031c / [Pages41122671918](https://github.com/Hansihoo/signal-desk/actions/runs/41122671918) 성공. 소개4판과전체표60사실의실제공개값/단위·조건/출처·날짜·이전판과기존누적이력을검증했다. [최종범위](docs/AI_MODEL_REVIEW.2026-10-31.md).


2026-11-01 모델 추가: Mage-VL-Cowork 신규소개1판과40개공식관측을동시에등록했다.최종RL/SFT웹·상대열세/32K운용·표준API미확인과공개가중치조건을보존한다.로컬품질/지식연결완료,제출/공개검증진행중. [검토범위](docs/AI_MODEL_REVIEW.2026-11-01.md).

2026-11-01 제출소스검증: 214시험과품질/publish/brief/review·Edge PC/390px통과.소개/전체표의정확값·원문·날짜/판조건과기존사양·소개이력보존을확인했다.공개검증진행중. [검증범위](docs/AI_MODEL_REVIEW.2026-11-01.md).

2026-11-01 Mage 공개완료: c99b19a/[Pages41238839569](https://github.com/Hansihoo/signal-desk/actions/runs/41238839569) 성공.신규소개1판과전체표40사실을함께공개했고정확값/단위·조건/원문/날짜·기존이력과실제PC/모바일을검증했다. [최종범위](docs/AI_MODEL_REVIEW.2026-11-01.md).


2026-11-02 모델 추가: Surya2.5/SenseNovaLoop 신규소개2편과86공식관측 동시반영. 이전/경쟁평가 반대결과,표좌표/상업제한 및반복계산/차트조건/TBD를보존. 로컬품질/지식연결완료,선택소스/공개검증진행중. [범위](docs/AI_MODEL_REVIEW.2026-11-02.md).


2026-11-02 모델 공개 완료: source3cfb80e/Pages41346862726 성공. Surya2.5/Loop 소개2편과86관측 동시반영,공개정확값/단위/출처/날짜/모바일/기존이력보존확인.214제출소스시험/품질/brief-review통과;실제추론·회사문서·실청구·사람시험없음. [완료근거](docs/AI_MODEL_REVIEW.2026-11-02.md#공개-완료--2026-11-02-0533-kst).


## 2026-11-02 사업 주간 자료8판 준비

문서 AI의 참조 생성·전체 발표 편집·서식 구축 비교와 기존 국책/명판 VLM 조달의
모집 종료/개찰 상태를3편8판에 반영했다. 실질 참여 기준을 통과한 새 추천은 없으며
중요 미확인은 외부 사내 보류로 유지한다. 소스 분리214시험·publish·현재 지문 검색
통과. 로컬 주거 모집중0건의 review 실패는 사업 실패와 분리한다.
[원문 범위·한계·공개 후속 검증](docs/BUSINESS_REVIEW.2026-11-02.md).


## 2026-11-02 사업 자료9판 공개 검증 완료

소스ebf1492/Pages41369618360 성공. 공개3편은9판이며 모집 종료·개찰 완료와
문서 AI 참조 생성/실제 편집/서식 구축을 구분한다.8판의 scope 날짜 승계는 새
불변 정정판으로 바로잡았으며 원문 확인일/사실 본문과 과거 판은 보존했다.
현재92편/229판, 다른89편·기존223판·모델2395/2502·Theo17/19 보존과 실제
모바일/PC·분야/검색/이전 판·공개 경계 검증 완료. 새 추천 공고는 없고 중요한
미확인은 외부 사내 보류다. [근거와 한계](docs/BUSINESS_REVIEW.2026-11-02.md).

## 2026-11-03 모델 소개/비교표 유지보수

LongCat-2.5의 공식 API 제공과 이전/경쟁 평가, 한시 할인 및 출력 문서 충돌을 새 소개와 37개 불변 사실로 연결했다. 로컬 품질/검색 완료, 제출 소스와 공개 검증 진행 중. 실제 범위와 한계는 [원문 검토](docs/AI_MODEL_REVIEW.2026-11-03.md)에 기록한다.

정확한 제출 소스의 214시험/품질/publish/audit/brief/review와 소개 PC/모바일/비교표 수치·원문·날짜·첫 판 검증을 마쳤다. 공개 배포 확인은 진행 중이다.


2026-11-03 모델 공개 완료: source0bf2c37/[Pages 41521632311](https://github.com/Hansihoo/signal-desk/actions/runs/41521632311) 성공. LongCat-2.5 소개와 전체표 37사실 동시 반영, 공개 정확값/조건/날짜/모바일/기존 이력 보존 확인. [완료 근거](docs/AI_MODEL_REVIEW.2026-11-03.md).


## 2026-11-04 VR-1.1 모델 자료

공식 신규 보안 수정 모델의 소개와6개 누적 관측을 함께 등록했다.4비교표/조건/가격 공백을 설명하고 기존 이력과 로컬 지식 연결을 보존했다. 정확한 제출 소스와 공개 배포는 후속 확인 대상이며, Work 브라우저 비활성화로 실제 공개 필터/상세/모바일 검증은 미완료다. [현재 범위와 결과](docs/AI_MODEL_REVIEW.2026-11-04.md).


2026-11-04 후속: source0830e64/Pages41712734403 성공 및 공개 소개와 전체표6관측의HTTP/JSON 일치를 확인했다.94/231보고서와2438/2545모델·이력,Theo17/19보존. 실제 공개 필터/상세/390px화면 검증은 Work 브라우저 비활성화로 남아 있어 전체 발행 검증은 미완료다. [정확한 범위](docs/AI_MODEL_REVIEW.2026-11-04.md).

## 2026-11-05 모델 증분과 원문 통화

공식신규5소개(Hy4/Prism/Hydrogen/Ripple/homi)와Kimi가중치개정판/60facts를등록했고CNY/INR가격을표·상세·이력에표시했다.선정소스214시험/품질6/publish/audit/기존판보존·링크와로컬필터/상세/모바일DOM을확인했다.로컬이미지와이번판공개검증은대기이며완료로처리하지않는다.전일VR1.1의실제공개필터/상세/모바일/링크검증은브라우저활성화후완료했다.6편의로컬지식검토/검색연결과미발행자료분리를유지한다.[상태와근거](docs/AI_MODEL_REVIEW.2026-11-05.md).

### 2026-11-05 공개 반영 / 시각 검증 일부 미완료

source aea2b3e의 [Pages41909996607](https://github.com/Hansihoo/signal-desk/actions/runs/41909996607)이 성공했고 클라우드 brief PNG/review도 통과했다. 실제 공개 소개6편/22표와 전체표60개 입력 원본,2,496관측/2,605이력이 일치했다. 공개 필터·CNY/INR/USD·평가 단위/조건·출처/날짜·Kimi2판/1판과 이전 소개 목적지,390/1280px DOM 및 내부 참조를 확인했다. Prism 모바일 첫 화면 이미지는 확인했으나 다른 신규 화면/비교표 상세 캡처가5000ms 시간초과해 전체 시각 검증은 미완료다. 브라우저 비활성화나 인증 실패로 단정하지 않는다. 기존 페이지의 남은 이미지 검증만 이어가며 중복 신규 발행하지 않는다. [최종 범위](docs/AI_MODEL_REVIEW.2026-11-05.md#공개-배포-결과와-남은-시각-검증).

## 2026-11-06 모델 소개5편과45공식 관측

신규6모델의5소개와전체누적표facts를함께등록했다. 선정소스214시험/품질5/publish/audit/brief/review,15표651내부참조와기존99/237보고서,2496/2605모델/Theo17/19판보존을확인했다. 새104/242와2541/2650이며다른dirty와생성출력은제출하지않는다. 공개배포/화면검증은후속이다.[검토](docs/AI_MODEL_REVIEW.2026-11-06.md).

### 2026-11-06 모델 발행 검증 완료

sourcee8e348d/Pages42104478094성공.실제공개5소개와최신45facts/2541관측2652이력,기존2605이력보존과필터/단위/출처/날짜/첫판/보완이력,390/1280px이미지/표/연결/상세닫기와오류0을확인했다.전일이미지잔여도완료했다.클라우드와로컬저장시각및독립/실행/사람검증한계를보존한다.[최종범위](docs/AI_MODEL_REVIEW.2026-11-06.md#2026-11-06-공개-반영과-화면-검증-완료).

## 2026-11-09 사업 주간 검토

[문서 AI 사업 방향 10판](https://hansihoo.github.io/signal-desk/preview/office-business-directions.html)을 [Pages 실행](https://github.com/Hansihoo/signal-desk/actions/runs/42538532896)으로 공개했다. 전자서식 재사용과 외부 AI의 읽기·쓰기 권한, 파일 암호화의 적용 조건을 비교했다. 기존 국책·영업 보고서 및 경쟁사 이전 판은 보존했다. 국책사업 참여 추천 기준을 통과한 건은 없었으며 검토 상태는 사내에서만 갱신했다. [조사와 공개 검증](docs/BUSINESS_REVIEW.2026-11-09.md).


## 2026-11-15 모델 소개와 비교표 보완

Decider v1.3/Flash 및 Ling3.2 누락 소개2편과21공식/파트너 관측을 함께 등록했다. 실제 발표일, 조건별평가·역전과 표준/무료요금, 원문 접근 한계를 보존한다. 기존 미제출변경은 제외하고 동일 제출코드214시험·품질/로컬지식 연결을 확인했다. 표현·확인일 문구는 같은ID의새3판으로 정정하고 앞선판을 보존한다. 공개배포·화면완료는 [당일 검토](docs/AI_MODEL_REVIEW.2026-11-15.md)에 후속 기록한다.


2026-11-15 모델 공개완료:3f2548e/[Pages43637854478](https://github.com/Hansihoo/signal-desk/actions/runs/43637854478)성공. 소개2편과21관측동시공개·기존전체판보존·공개필터/실제수치/출처/날짜·모바일/이전판검증완료. Ant관련미확인과독립추론/청구/사람시험한계를유지한다. 로컬임시정리정책거부는발행과별개다. [최종근거](docs/AI_MODEL_REVIEW.2026-11-15.md).
