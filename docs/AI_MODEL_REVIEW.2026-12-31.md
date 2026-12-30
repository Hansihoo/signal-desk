# 2026년 12월 31일 공식 모델 검토

공식 발표와 공개 가중치, 공급자 평가를 확인해 모델 소개 4편과 비교 관측 26행을 같은 발행에 연결했다. 모델 제공일과 12월 31일 한국 시각의 원문 확인일은 구분했다.

| 모델 | 발표 및 제공 | 확인한 결과와 적용 범위 |
| --- | --- | --- |
| MiniCPM-o 5.5 | OpenBMB는 12월 23일 API, 29일 공개 가중치, 30일 Apple Silicon Mac 설치 안내를 냈다. | FDB v3 60.0 대 Gemini 4 Live 59.0은 OpenBMB 비교다. M4 iPad의 7.58 GiB 측정과 Mac Q4_K_M 권장 32 GB는 다른 조건이다. ModelBest 표준 요금은 미확인이다. [OpenBMB 출시 이력](https://github.com/OpenBMB/MiniCPM-o), [Mac 설치 안내](https://github.com/OpenBMB/CPM-o-Desktop/blob/main/docs/local-o55.md) |
| LLaDA3.0-Live | 공식 저장소가 12월 28일 UTC에 생성됐다. 중국어와 영어 음성이 대상이다. | 자체 시험 FDB v1.5에서 끼어들기 시작부터 발화 중단까지 600 ms, 종료부터 재응답까지 990 ms였다. FDB v3의 53.0%는 카드에 적힌 세 백엔드의 결과다. 호스팅 정가와 실제 통화 지연은 미확인이다. [모델 카드](https://huggingface.co/inclusionAI/LLaDA3.0-Live), [저자 논문 초록](https://arxiv.org/abs/2612.44721) |
| LLaDA3.0-Air-Preview | 가중치 저장소가 12월 30일 UTC에 생성됐다. 공개 MIT 비전 언어 모델이다. | 공급자의 동일 BF16 비교에서 종단간 일반 3.27배, 비전 2.58배다. 에이전트 2.44배는 모델 단계에만 적용된다. 기본 문맥 262,144와 별도 1,048,576 확장을 구분했다. 호스팅 정가는 미확인이다. [모델 카드](https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview) |
| Mundus Dev | 12월 28일 UTC에 생성된 공식 저장소에서 두 변형의 공개 가중치를 확인했다. | 공급자 RTX 4090 24 GB 측정에서 Fast는 약 1분, Dev는 11~15분이다. 가중치를 먼저 적재한 상태이며 장면 2~5개가 기준이다. 결과물의 조건부 허용, 모델 API 재판매와 외부 배포의 별도 계약, Iris-360의 별도 약관을 구분했다. [모델 카드](https://huggingface.co/speridlabs/mundus-dev), [라이선스 원문](https://huggingface.co/speridlabs/mundus-dev/blob/main/LICENSE.md) |

Theo 원본 카탈로그와 통합 비교 공개 경로는 이번에도 HTTP 404를 반환했다. 마지막 성공 원본을 사용했다. 과거 대기 항목에는 원고 1편과 관측 121행이 있으며 이 중 앞서 대조한 중복은 14행이다. 이번 신규 발행에는 해당 대기 항목을 포함하지 않았다. 최근 목록에 다시 오른 OpenCode용 Qwen4 어댑터의 공식 저장소는 12월 21일에 생성됐고, 공개된 배포 자료도 이미 12월 25일에 확인 가능했던 가중치라 당일 신규 모델로 세지 않았다.
