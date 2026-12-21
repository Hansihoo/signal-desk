# 2026년 12월 22일 Claude Opus 5.6과 Sonnet 5.6 검토

Anthropic은 12월 21일 두 모델을 공식 발표했다. 12월 22일 KST에 공식 발표·모델별 문서·가격·수명주기와 시스템 카드 표 8.1.A, 방법 부분을 대조했다.

- Opus 5.6은 전역 직접 API 표준 요금이 USD 4/20(입력/출력 100만 토큰)이고, 30일 데이터 보존과 적격 조직의 무보존 예외가 있다. FrontierCode 2.0 Main 57.6%와 Terminal-Bench 4.1 73.0%를 확인했다.
- Sonnet 5.6은 Claude 무료 플랜의 기본 모델이며 표준 API는 USD 2/10이다. FrontierCode 2.0 Main 52.1%로 전작을 앞섰고 Terminal-Bench 4.1은 67.9%로 전작 68.8%보다 낮았다.
- Cognition의 FrontierCode는 132과제에 대해 과제별 5회 평균을 사용했다. Anthropic Terminal-Bench 4.1은 Claude Code 간소화 환경에서 Max, 66과제×10회, 대체 모델이 포함될 수 있는 조건이었다. Zapier AutomationBench 1.5는 100과제에서 다섯 번 모두 성공해야 통과로 셌다.
- 모델별 소개와 공식 사실 12행을 별도 불변 배치에 연결했다. 등록된 Editorial 판을 기준으로 작성 조합 및 자체 첫 화면·본문 검토를 고정했다. 이번 작업은 실제 API 호출·청구 확인, 독립 재현과 사람 독해 시험을 포함하지 않는다.
- Theo의 공개 catalog와 통합 원문이 HTTP 404여서 두 수집 명령은 기존에 보존한 데이터에서 새로 갱신할 수 없었다.

[Anthropic 공식 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [Anthropic 공식 요금](https://platform.claude.com/docs/en/about-claude/pricing) · [시스템 카드 표](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=218)
