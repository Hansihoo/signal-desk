# 2026-11-22 모델 리서치: Inkling 2 Mini

## 확인한 변화와 근거

11월20일 출시된 Inkling 2 Mini의 첫 상세 소개와 공식 비교 관찰43개를 같은 발행 작업으로 등록했다. 어제 오전 브리핑의 출시 소개와 구분되는 심층 자료다. report ID는 `inkling-2-mini-model-guide`, 분류는 개발 동향/AI 모델·API, 작성 유형은 model_introduction이다. 적용한 첫 원고와 교정판은 각각 불변 JSON과 지문이 연결된 품질 부록으로 보존한다.

- [공식 출시](https://thinkingmachines.ai/news/inkling-2-mini/), [Mini 모델 카드](https://thinkingmachines.ai/model-card/inkling-2-mini/), [가중치 설정](https://huggingface.co/thinkingmachines/Inkling-2-Mini/raw/main/config.json), [공식 파일 목록](https://huggingface.co/api/models/thinkingmachines/Inkling-2-Mini)을 11월22일 KST에 읽었다. 총26.4B/기본활성3.4B/루프유효5.4B, 고정3회, 최대1M과 정확한 설정값1,048,576을 구분했다.
- [Small 발표](https://thinkingmachines.ai/news/inkling-2-small/)의11월5일 출시와11월12일 가중치 제공 갱신, [Small 카드](https://thinkingmachines.ai/model-card/inkling-2-small/)의 반대 평가를 비교했다. 다른 Harness/판은 직접 증감에서 제외한다.
- [Tinker 표준 요금](https://tinker-docs.thinkingmachines.ai/tinker/models/models_and_pricing/)의 입력0.15/캐시0.015/출력0.50USD per1M,64K/256K 학습0.75/1.50USD, 추론1M과 별도Serverless Beta를 구분했다. Small 단가는 기존11월7일관찰과 같아 새 가격 관찰로 중복 등록하지 않았다. Qwen의 같은 호스트 단가는 공급자 직접API 요금과 구분한다.
- 공개 README의Apache2.0/공식 라이선스 연결과 별도Model AUP를 각각 읽었다. 추정LICENSE경로는404지만README의명시license_link로공식원문을확보했다. 추론 노력의 추정경로도404여서공식목차의현행경로를다시읽었다. 평가가이드의추정경로404는열람완료로처리하지않았다. 전체평가설정/분산,한국어품질,실속도/메모리/청구/지역접근은미확인이다.
- 공식발표는ComplexConstraints1.1의Mini33.4%가Qwen보다낮다고적지만카드는Qwen30.1%다. 불일치를근거와함께보존하고그항목의상대열세를확정하지않는다. 재인용AA/Vals값을독립검증이라부르지않는다.

Theo model-pages 수집은20편 동일, 실패0편이었다. ai-models 수집은856관찰 동일, 신규0/변경0이었다. OpenAI/DeepMind/Anthropic/Thinking Machines 공식 목록과 기존 후보, 신규모델 검색을 보완했으며 기존발행판과 구분했다. 목록획득은 전 제공자의 완전한 모델 사실 검토를 뜻하지 않는다. 검색의Kimi Prime 표기는공식원문으로확인되지않아 신규모델로발행하지않았다.

## 로컬 검증

제출할 index를 .git 없는 소유 scratch로 내보내 production source214시험 통과. 이후 내용 교정만 추가하고 최종index 품질 검사, publish와 research-audit 통과. 기존 적용 배치와 이전 판을 수정하지 않았다. 공개용 manifest에는 이번 입력과새report ID/지문만 추가했고 다른 사용자의 미제출 변경은 제외했다.

로컬에서 소개→전체 모델 비교표 이동, Mini검색/공식 평가와 요금 보기, DeepSWE48.2/단위%/mini-swe-agent2.4.6/11월22일/원문/최초1차기록을 확인했다. 최종 소개는4비교표와12공식 출처를 가진다. 첫 화면과 본문은 자체 검토이며 독립 에이전트나 사람 시험을 수행하지 않았다. 모바일 첫캡처는열린메뉴를보였고닫힌상태는DOM으로확인했으나후속캡처시간초과로공개판에서다시확인한다.

brief 생성과PNG시각검토를 수행했다. housing review는 활성공고0건 항목만실패했고 나머지출력검사는통과했다. 이기존주거데이터상태는모델자료의실패와구분한다.

최종보고서2판의내용지문976e3de571251063a574d16fe2ecbaa432831456da3e460ff4a18d7c62bdbf76를 로컬검토원장과 authoring record에 연결했다. 기존오전브리핑과다른문서의검토항목은보존했고 지식검색의현재본문/출처를확인한다. 이로컬색인/원장은이번공개Git제출대상이아니다.

## 공개 배포 상태

현재 source commit/push와 Pages 성공, 공개 소개와 전체표 수치/단위/조건/날짜/원문/이전판 및 모바일 검증을 진행한다. 완료 근거는 이 문서에 후속 기록한다. 생성DB/HTML/JSON/PNG와 원문은 commit하지 않는다. 원문/검증 영수증은 비추적 `data/raw/model_maintenance/2026-11-22/`에 보존한다.


## 공개 배포와 실제 화면 검증 완료

- source `8fac8ec26b9db4781f79827f71ad0faf4e3c5343`를 현재 main에 정상 push했다. [Pages44945500629](https://github.com/Hansihoo/signal-desk/actions/runs/44945500629)는 2026-11-22 05:25:06 KST에 success로 종료했다. 수집 갱신만으로 완료 판정하지 않았다.
- [공개 소개](https://hansihoo.github.io/signal-desk/preview/inkling-2-mini-model-guide.html)의 최종 원고와 [전체 비교표](https://hansihoo.github.io/signal-desk/preview/ai-models.html)의43관찰은 제출 JSON과 정확히 일치했다. 기존 current보고서154편, 보고서이력317판, 모델이력3321판, 원자료이력25판의 본문 지문을 모두 보존했다. 공개 이전 소개1판도HTTP200이었다.
- Chrome에서 소개의 실제 표와 전체표 이동, Mini검색과 공식평가/요금 보기, DeepSWE48.2와%단위/Harness, 표준 입력0.15/캐시0.015/출력0.50USD per1M 및 학습64K0.75/256K1.50USD, 정확ID, 원문, 확인일, 최초1차기록과 사양26.4B/3.4B/5.4B/1,048,576을 직접 읽었다. 이전 소개1판도 열어 전체표 상대 링크를 확인했다.
- 공개 모바일 최종 소개의 닫힌 메뉴, 제목/본문/링크를 실제 캡처로 확인했다. 요청390x844, 실제CSS폭390/루트375로 루트넘침은 없었다. 모바일 비교표의 확장학습 요금 상세를 열고 가로영역 scrollLeft80→120 이동을 확인했다. 초기 메뉴 전환 중 캡처와 일부 재캡처 시간초과는 최종검증으로 세지 않았다. 별도 새 탭에서 레이아웃이 안정된 최종화면을 확인했고 뷰포트를복원했다.
- 제출검증 scratch2개는 소유 실행기에서 정리됐고 검증용8771서버도 종료했다. 원문과필요검증영수증은 비추적 data/raw에 보존하며 다른 사용자의 변경/개인자료/생성물은 제출하지 않았다. 외부 모델 운영 일지를 완료로 연결한다. 공식문서의평가불일치와실추론/한국어/과금 미검증 한계는 유지한다.
