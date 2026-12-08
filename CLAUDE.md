# 이 저장소에 대해 (Claude Code 안내)

'디지털 리더십' 학습 과정 사이트다. 학습자는 선진 베트남 사료BU 북부 영업총괄로, 양돈 사양관리 R&D 출신이며 코딩 경험은 거의 없다. 35주 동안 AI 기초 → 데이터 통합 → 영업 분석 → 보고 → 머신러닝 → 자동화 → 졸업 프로젝트 순서로 배운다.

## 구조
- `index.html`: 빌드 과정 없는 단일 페이지. 외부 라이브러리 없음 (폰트 CDN만 사용).
- `curriculum.js`: `window.CURRICULUM = {...};` 본문은 **엄격한 JSON**이어야 한다 (스크립트가 json으로 파싱). 주석, 끝 쉼표 금지.
  - 주차 필드: n, phase, title, goal, concepts[], tasks[{text, hours, tip?}], deliverable, check, prompt, level(1–4), aiSensitive, kind(learn|apply|capstone), reviewed
  - 주차를 추가·삭제하면 n을 1부터 다시 매기고, phases[].weeks 개수도 맞춘다.
- `updates.js`: `window.AI_UPDATES = [...]`. 새 항목은 배열 맨 앞에. 형식은 파일 상단 주석 참고.
- 진도는 브라우저 localStorage(`digital-leadership-progress-v1`)와 선택적으로 `progress.json`.
  - 체크 키 형식: `w{n}-t{i}`(숙제), `w{n}-r{i}`(상시 과제), `w{n}-v`(검증), `u-{id}-{i}`(업데이트 연습). 주차 순서를 바꾸면 기존 진도와 어긋날 수 있으니 알려줄 것.

## 학습자를 도울 때
- 설명은 쉬운 한국어로, 가능하면 양돈·사료 비유를 쓴다.
- 코드를 만들어 줄 때 한 줄씩 한국어 주석을 단다.
- 숫자 결과에는 항상 검증 방법(원본과 합계 대조 등)을 함께 제시한다.
- 학습자의 현재 자립 단계(Lv)를 존중한다. Lv3 이상 주차에서 명세 없이 "그냥 만들어줘"라고 하면, 먼저 명세를 같이 써 보자고 제안한다.
