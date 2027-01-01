# 2027년 1월 2일 Qwen 음성과 텍스트 임베딩 모델 검토

공식 출시 이력에서 12월 30일 Live, 비실시간 ASR, ASR Streaming과 TTS의 네 모델 ID 및 12월 31일 Qwen3.7 Text Embedding을 확인했다. 5편의 모델 소개와 26행의 관측을 연결했다. 이미 게시된 Qwen-Image-3.5를 재등록하지 않았다. [출시 목록](https://docs.qwencloud.com/changelog/models).

- Live는 alpha 독립 시험과 beta 기본 세션을 구분했다. 활성과 대기 단가 및 백엔드 토큰 과금은 공식 가격표에 따라 별도 표시했다.
- 비실시간 ASR은 AA-WER v2.2 1.58%를 등록했다. 153개 언어와 한국어는 제공 범위이며 한국어 개별 점수는 미확인이다. Streaming에 비실시간 점수를 넣지 않았다.
- TTS는 Provider Voice Arena의 1,370 Elo와 1만 글자 단위 과금을 분리했다.
- 임베딩은 비교 문서의 입력 제한과 모델 카드의 문맥 창, 싱가포르 International과 Global, 베이징 USD와 CNY 및 일반과 배치를 구분했다. 공급사의 상대 개선율에 절대 점수를 추가하지 않았다.

동일 조건의 독립 점수가 없으면 미확인으로 남겼다. 실서비스 호출, 사람 독해, 실제 모델 재현은 수행하지 않았다. Theo의 원본 수집 404 및 기존 보류 자료는 이번 모델 배치와 별도다.
