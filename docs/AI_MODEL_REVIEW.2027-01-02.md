# 2027년 1월 2일 Grok 5 Beta 모델 검토

12월 31일 SpaceXSI 발표와 Grok 5 Beta 모델 ID, 선정 기업 조건 및 576k 문맥 표기를 확인했다. 글로벌 정가 및 할인 요금을 프롬프트 길이별로 분리했다. 256k에 이르면 요청 전체에 긴 문맥 단가가 적용된다. [발표](https://spacexsi.com/news/grok-5), [베타 문서](https://docs.grok.com/developers/grok-5-beta), [공식 가격표](https://docs.grok.com/developers/pricing).

발표 표의 OfficeQA Pro V2는 Grok 5 Beta max 78.9%, Grok 4.7 xhigh 51.1%, Claude Opus 5.6 max 68.9%다. Terminal-Bench 4.1에서는 Opus 5.6 max가 73.7%, Grok 5 Beta max가 67.7%다. 공급사 발표 표에서 확인한 열의 순서와 추론 강도를 기록했다.

Artificial Analysis는 AA-Briefcase v1.1에서 최고 추론 강도 기준 1,822 Elo, 종합 지수 v5.1.1에서 high와 max 각각 60점을 보고했다. 외부 시험 환경의 500k와 제품 안내의 576k를 별도로 표시했다. 실제 제품 호출, 평가 재현과 독자 시험은 수행하지 않았다. [독립 평가](https://artificialanalysis.ai/articles/grok-5), [평가판과 문맥](https://artificialanalysis.ai/models/grok-5).

Theo의 두 원본 경로는 HTTP 404를 반환해 기존 보존본을 유지했다. Aion의 해당 Hugging Face 저장소는 2026년 11월 19일 복제 이력이 있고, Microsoft의 일반 Windows 배포는 1월 일정으로 안내돼 신규 출시로 집계하지 않았다.
