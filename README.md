[README.md](https://github.com/user-attachments/files/36020966/README.md)
# 디지털 리더십: AI 기반 데이터 분석 과정

선진 베트남 사료BU 북부 영업총괄을 위한 **35주(약 9개월) 숙제형 학습 사이트**입니다.
AI 기초부터 시작해 데이터 통합, 영업 분석, 보고 체계, 머신러닝, 자동화 파이프라인, 졸업 프로젝트까지 진행합니다.

## 과정 구조

| 단계 | 주차 | 자립 단계 | 핵심 결과물 |
|---|---|---|---|
| A. AI와 친해지기 | 1–4 | Lv1 따라하기 | AI 사용 규칙, 프롬프트 라이브러리, 첫 자작 도구 |
| P0. 환경 구축과 데이터 지도 | 5–6 | Lv1 | 개발 환경, 데이터 카탈로그 |
| P1. 데이터 기초와 통합 | 7–11 | Lv1→2 | 북부 판매 마스터 DB |
| P2. 데이터로 영업을 배운다 | 12–16 | Lv2 고쳐쓰기 | KPI 정의서, 자동 주간 리포트 |
| P3. 시각화와 보고 대응 | 17–21 | Lv2→3 | 대시보드, 30분 즉답 체계 |
| P4. 머신러닝 | 22–28 | Lv3 명세 직접 | 판매 예측, 이탈 예측, 고객 세분화 |
| P5. 자동화 파이프라인 | 29–32 | Lv3→4 | 무인 주간 파이프라인 |
| G. 졸업 프로젝트 | 33–35 | Lv4 혼자 설계 | 상부 발표 |

- 각 단계 끝에 **실전 적용 주간**이 있습니다. 새로운 내용 없이 밀린 숙제와 실무 적용에 집중합니다.
- **자립 단계**에 따라 AI 프롬프트 지원이 줄어듭니다. Lv1은 프롬프트 전체 제공, Lv2는 고쳐 쓰기 필수, Lv3는 힌트로 숨김, Lv4는 제공하지 않습니다.
- 주당 약 5–6시간을 기준으로 합니다. 휴식 주(기본값: 2027 뗏 주간)는 설정에서 추가할 수 있습니다.

## 파일 구성

```
index.html                  사이트 본체 (이번 주 / 전체 일정 / AI 업데이트 / 학습 도구 / 설정)
curriculum.js               과정 내용 (주차, 숙제, 개념, 프롬프트). 이 파일을 고치면 사이트가 바뀝니다
updates.js                  AI 업데이트 기록
progress.json               (선택) 내 진도 백업. 올려두면 다른 기기에서 이어서 할 수 있음
scripts/ai_update.py        월간 AI 업데이트 자동 점검
scripts/create_issues.py    (선택) 주차별 GitHub 이슈와 마일스톤 생성
.github/workflows/ai-update.yml   매월 1일 자동 점검 → 검토용 PR 생성
.claude/commands/ai-update.md     Claude Code에서 /ai-update 로 수동 점검
CLAUDE.md                   Claude Code가 이 저장소를 이해하기 위한 안내
```

## 배포 방법 (GitHub Pages)

1. GitHub에서 새 저장소 생성 (예: `digital-leadership`). 비공개(Private)로 만들어도 됩니다.
2. 이 폴더의 파일을 모두 올립니다. `.github`, `.claude` 숨김 폴더도 포함해야 합니다.
   ```bash
   git init && git add . && git commit -m "학습 사이트 시작"
   git branch -M main
   git remote add origin https://github.com/<내계정>/digital-leadership.git
   git push -u origin main
   ```
   Git 명령이 낯설면 Claude Code에게 "이 폴더를 내 GitHub 새 저장소에 올려줘"라고 하면 됩니다.
3. 저장소 **Settings → Pages → Source: Deploy from a branch → main / (root)** 선택.
4. 1–2분 후 `https://<내계정>.github.io/digital-leadership/` 에서 열립니다.
   - 비공개 저장소의 Pages는 유료 플랜이 필요할 수 있습니다. 무료로 쓰려면 PC에서 `index.html`을 더블클릭해 열어도 모든 기능이 작동합니다.

## 진도 관리

- 체크박스와 학습 일지는 **브라우저에 자동 저장**됩니다.
- 다른 기기에서 이어서 하려면: **설정·백업 → 진도 내보내기**로 받은 `progress.json`을 저장소에 커밋하세요. 기록이 없는 브라우저는 이 파일을 자동으로 불러옵니다.
- GitHub 이슈로도 일정을 관리하려면:
  ```bash
  gh auth login
  python scripts/create_issues.py 2026-12-14 --dry-run   # 미리보기
  python scripts/create_issues.py 2026-12-14             # 생성
  ```
  주차마다 마일스톤(마감일)과 숙제 체크리스트 이슈가 생깁니다. 각 주차 화면의 **GitHub 이슈용 복사** 버튼으로 한 주씩 만들 수도 있습니다.

## AI 업데이트 자동화

AI 도구는 몇 달 단위로 바뀝니다. 이 과정은 두 가지 방법으로 변화를 따라갑니다.

**방법 1. Claude Code로 직접 점검 (추가 비용 없음, 권장 시작점)**
저장소 폴더에서 Claude Code를 열고 `/ai-update` 를 입력합니다. Claude가 최근 변화를 검색해 `updates.js`에 항목을 제안합니다. 내용을 확인하고 커밋하면 사이트의 **AI 업데이트** 탭에 나타납니다. 매달 1일에 한 번 실행하는 것을 습관으로 만드세요.

**방법 2. GitHub Action으로 매달 자동 점검 (API 사용료 발생, 사용량에 따라 1회 수백~수천 원 수준)**
1. [Claude Console](https://console.anthropic.com)에서 API 키 발급
2. 저장소 **Settings → Secrets and variables → Actions → New repository secret**: 이름 `ANTHROPIC_API_KEY`
3. **Settings → Actions → General → Workflow permissions**에서 "Read and write permissions"와 "Allow GitHub Actions to create and approve pull requests" 체크
4. 매월 1일 자동 실행되며, 변화가 있으면 **검토용 PR**이 열립니다. 출처를 확인하고 병합하면 사이트에 반영됩니다. Actions 탭에서 수동 실행도 가능합니다.

> 스크립트 기본 모델은 `claude-sonnet-5-5`, 웹 검색 도구 버전은 `web_search_20250305`입니다. API 문서(https://docs.claude.com)에서 현재 값을 확인하고, 다르면 **Settings → Secrets and variables → Actions → Variables**에 `CLAUDE_MODEL`, `WEB_SEARCH_TOOL`을 등록하세요. 코드를 고칠 필요는 없습니다.

어느 방법이든 **사람이 검토한 뒤에만 반영**됩니다. AI가 찾아온 정보도 검증하는 것, 그것이 이 과정에서 배우는 핵심 습관입니다.

## 과정 내용 고치기

`curriculum.js`는 JSON 형식입니다. 직접 고쳐도 되지만, Claude Code에게 맡기는 것이 안전합니다.
예: "15주차 숙제에 '영업사원별 리포트 분리'를 추가해줘", "P4를 8주로 늘리고 시계열 개념 주차를 하나 넣어줘"
