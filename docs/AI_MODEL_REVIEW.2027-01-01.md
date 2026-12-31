# 2027년 1월 1일 공식 모델 검토

Qwen-Image-3.5, Agnes 3.1 Pro, Agnes 3.1 Flash, TinyASR과 SeedWorld 1.0 Preview의 모델 소개를 같은 비교표 입력에 연결했다. TinyASR은 기준 판의 공개와 최신 라이선스 변경을 구분했다. 제목과 첫 화면, 본문을 따로 검토하고 공식 사양, 알려진 가격과 비교 결과를 현재 보고서 지문에 연결했다.

| 모델 | 확인한 핵심 근거 | 남은 제한 |
| --- | --- | --- |
| Qwen-Image-3.5 | Alibaba Cloud의 Model Studio 표에서 싱가포르 International 입력 USD 0.008/장, 1K 출력 USD 0.012/장, 2K 출력 USD 0.024/장. Global과 베이징을 별도 관측으로 보존했다. | 같은 추론 조건으로 비교한 독립 편집 품질과 지연은 미확인이다. [공식 모델 문서](https://docs.modelstudio.console.alibabacloud.com/en/model-studio/qwen-image-3-5) |
| Agnes 3.1 Pro | 약 198B 공개 BF16, 자체 OfficeQA Pro v2 64.44%, Terminal-Bench 4.1 50.8%. 저장소의 LICENSE 원문은 Qwen Community License 1.0이다. | 호스팅 정가는 미확인이다. 공급자 하네스와 비교 대상 조건이 같은 것으로 보지 않았다. [공식 카드](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro) |
| Agnes 3.1 Flash | 약 127.2 GB의 공개 BF16, DeepSWE 1.1 73.45%, τ³-Banking 28.90%. 하네스와 설정, Apache 2.0 라이선스를 Pro와 분리했다. | 긴 문맥 상한과 실행 시 실제 성능은 별도다. [공식 카드](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash) |
| TinyASR | 12월 17일 첫 공개의 GPLv3 판과 12월 29일 Apache 2.0 변경을 각각 보존했다. 한국어 가중치 36.0 MiB, 공급자 FLEURS 한국어 5.5, Common Voice 17 한국어 5.1. | 두 오류율을 별도 지표로 중복 입력하지 않았다. 호스팅 정가는 미확인이다. [공식 카드](https://huggingface.co/TelegramMessenger/TinyASR) |
| SeedWorld 1.0 Preview | 12월 29일 기업 초대 제공, 12월 15일 기준 발표 그래프에서 WBench 87.64와 AV-Phys Bench 82.46%. 그래프의 다섯 평가를 원문 단위로 분리했다. | 표준 가격, 공개 가중치와 모든 하네스 조건은 미확인이다. [공식 발표](https://seed.bytedance.com/en/blog/world-model-seedworld-launch) |

Theo의 카탈로그와 비교 원문 수집은 HTTP 404였다. 기존 수집 판을 유지했고 공급사의 공식 자료를 별도로 확인했다. 이전 발행 대기에서 제외된 원고 1편과 보류 관측 107행, 중복 14행은 이번 배치와 별도다. 실제 모델 성능을 실행 재현하거나 사람 독해 시험을 수행하지 않았다.
