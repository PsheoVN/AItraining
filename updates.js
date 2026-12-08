// AI 업데이트 기록
// 매달 자동 점검(GitHub Action) 또는 Claude Code의 /ai-update 명령이 이 목록 맨 앞에 새 항목을 추가합니다.
// 사이트의 'AI 업데이트' 탭에 표시되며, 각 항목의 연습 과제는 진도에 함께 기록됩니다.
//
// 항목 형식:
// {
//   "id": "2027-01-ai-001",          고유 ID (변경 금지)
//   "date": "2027-01-05",            추가된 날짜
//   "type": "new-feature" | "changed" | "deprecated" | "guide",
//   "importance": "high" | "medium" | "low",
//   "title": "한 줄 제목",
//   "summary": "무엇이 바뀌었는지 2~3문장",
//   "whyItMatters": "북부 영업 데이터 업무에 어떤 의미인지",
//   "affectedWeeks": [3, 18],        영향받는 주차 번호
//   "lesson": "짧은 설명 (무엇을, 어떻게 바꿔서 쓰면 되는지)",
//   "practice": ["연습 과제 1", "연습 과제 2"],
//   "sources": [{"title": "출처 제목", "url": "https://..."}]
// }
window.AI_UPDATES = [
  {
    "id": "2026-12-guide-001",
    "date": "2026-12-08",
    "type": "guide",
    "importance": "medium",
    "title": "AI 업데이트 시스템 사용법",
    "summary": "이 탭에는 AI 도구의 변화 중 이 과정에 영향을 주는 것만 모입니다. 매달 1회 자동 점검이 새 기능, 바뀐 사용법, 더 이상 권장되지 않는 방법을 찾아 제안하고, 내가 검토해서 승인(PR 병합)하면 여기에 나타납니다.",
    "whyItMatters": "AI 도구는 몇 달 단위로 바뀝니다. 6개월 전의 최선이 지금은 더 쉬운 방법으로 대체되어 있을 수 있습니다. 배운 방식을 고집하지 않고 갱신하는 습관 자체가 디지털 리더십의 핵심 역량입니다.",
    "affectedWeeks": [1, 3, 5],
    "lesson": "주차 카드에 'AI 민감' 표시가 있는 주는 도구 사용법에 크게 의존하는 내용이라 업데이트 영향을 먼저 받습니다. 업데이트 항목이 특정 주차를 가리키면, 그 주차를 다시 열어 새 방식으로 한 번 더 실습하세요.",
    "practice": [
      "README의 'AI 업데이트 자동화' 절을 읽고, 매달 점검 방식(GitHub Action 또는 Claude Code 명령) 중 하나를 고른다",
      "Claude Code에서 /ai-update 명령을 한 번 실행해 보고, 제안된 내용이 맞는지 직접 검증한다"
    ],
    "sources": []
  }
];
