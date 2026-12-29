# 2026년 12월 30일 공식 모델 검토

12월 22~29일에 공개된 가중치와 엔진 7종을 12월 30일 KST에 확인했다. 상세 소개 7편과 검토된 공식 비교 관측 24행을 연결했다. 첫 비교표에서 비어 있던 공식 평가 열은 정식 필드인 평가 점수에 연결해 개정했다. 최초 관측 판은 남겼다.

| 모델 | 공식 원문에서 확인한 주요 내용 | 적용 범위 |
| --- | --- | --- |
| Marlin-4B, Marlin-9B, Marlin-4B-Dory | 4B와 9B의 Q4_K_M 가중치 파일은 각각 2.6 GB와 5.3 GB다. 4B의 공급자 여섯 평가 평균은 66.0%였다. Dory는 공개 추론 설정에서 MATH-500 70.0%를 기록했으며 IFEval은 기반판보다 낮았다. | 9B의 세 평가와 4B의 여섯 평가 평균을 한 순위로 합치지 않는다. Dory의 별도 기반판, 추론 예산과 라이선스는 상세에서 확인할 수 있다. [개발팀 원문](https://github.com/simeronAI/marlin) |
| MOBIUS-1, MOBIUS-1 Flash | Decision Arena bench-v4에서 MOBIUS-1은 1,019/1,071건(95.14%)을 기록했다. Flash의 세 정밀도 비교에서 BF16 93.1%, FP8 92.8%, INT4 92.3%였다. | 공급자의 평가다. 지연은 원문에 명시된 GPU, 배치, 자릿수와 함께 기록했다. MOBIUS 가중치는 Apache 2.0이고 비교 대상 OpenJev Flash 가중치는 CC BY-NC 4.0이다. 호스팅 표준 요금은 확인되지 않았다. [MOBIUS-1 모델 카드](https://huggingface.co/vllm-sr/mobius-1), [Flash 모델 카드](https://huggingface.co/vllm-sr/mobius-1-flash) |
| Loyal Puli 1.5 30B | 가중치 표에서 6.98 GB로 표시한다. 공급자 τ³ 평가는 248/374(66.3%)로 비교 기준판의 306/374(81.8%)보다 낮았다. | 포맷의 파일 크기, vLLM에서 복원할 때 추가 메모리, GGUF 전용 패치와 라이선스 의무를 구분했다. [Loyal 모델 카드](https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B) |
| Kanti Tiny | 번들 259,878바이트 중 가중치는 189,893바이트이며 24 kHz 영어를 생성한다. ESP32-C3 원문 측정에서 1.65초 음성의 생성에 9.96초가 걸렸다. | 실제 사용 환경의 발화 품질, 다른 언어와 호스팅 요금은 확인되지 않았다. Small은 데모를 확인했으며 가중치 공개 범위는 확인되지 않았다. [Tiny 모델 카드](https://huggingface.co/kantiml/kanti-tiny), [개발팀 저장소](https://github.com/kantiai/kanti-tts) |

Theo 원본 카탈로그와 비교 원본은 현재 두 경로가 HTTP 404를 반환해 이전 수집 판을 보존했다. 과거 원고 1편과 관측 107행의 보류 근거에는 미확인 평가판, 조건부 요금 적용 범위와 원문 접근 실패가 포함된다. 관측 14행은 중복이다. 검토된 기존 관측과 일치하는 항목을 추가하지 않았다.
