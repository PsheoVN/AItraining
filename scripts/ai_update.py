"""
매달 AI 업데이트 점검 스크립트 (GitHub Action에서 실행)

하는 일:
  1. curriculum.js(과정 내용)와 updates.js(기존 업데이트 기록)를 읽는다.
  2. Claude API(웹 검색 도구 포함)에게 최근 AI 도구 변화 중
     이 과정의 배운 내용에 영향을 주는 것을 찾게 한다.
  3. 새 항목이 있으면 updates.js 맨 앞에 추가하고, PR 본문(pr_body.md)을 만든다.
     → 워크플로가 PR을 열고, 사람이 검토 후 병합해야 사이트에 반영된다.

필요한 환경 변수:
  ANTHROPIC_API_KEY  (필수, GitHub 저장소 Secrets에 등록)
  CLAUDE_MODEL       (선택, 기본값 아래 참고)
  WEB_SEARCH_TOOL    (선택, 웹 검색 도구 버전 문자열)
외부 패키지 없이 표준 라이브러리만 사용한다.
"""
import json, os, re, sys, datetime, urllib.request, urllib.error, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
SEARCH_TOOL = os.environ.get("WEB_SEARCH_TOOL", "web_search_20250305")
API_KEY = os.environ.get("ANTHROPIC_API_KEY")


def read_js_json(path, var):
    """'window.X = {...};' 형태의 파일에서 JSON 부분만 꺼낸다."""
    text = path.read_text(encoding="utf-8")
    i = text.index(f"window.{var}")
    body = text[text.index("=", i) + 1:].strip()
    if body.endswith(";"):
        body = body[:-1]
    return text[:i], json.loads(body)


def write_updates(header, updates):
    path = ROOT / "updates.js"
    path.write_text(header + "window.AI_UPDATES = " + json.dumps(updates, ensure_ascii=False, indent=2) + ";\n",
                    encoding="utf-8")


def curriculum_digest(cur):
    lines = []
    for w in cur["weeks"]:
        tag = " [AI민감]" if w.get("aiSensitive") else ""
        lines.append(f'{w["n"]}주차{tag} {w["title"]}: 개념={"; ".join(w["concepts"])} / 숙제={"; ".join(t["text"] for t in w["tasks"])}')
    return "\n".join(lines)


SYSTEM = """너는 기업 실무자를 위한 AI 교육 과정의 편집자다.
학습자는 베트남 사료회사 북부 영업총괄로, AI(Claude, Claude Code)와 Python으로 영업 데이터 분석·머신러닝·자동화를 배우는 중이다.
임무: 웹 검색으로 최근(지난 점검일 이후) AI 도구의 변화를 확인하고, 이 과정의 내용에 실제로 영향을 주는 것만 골라 학습 항목으로 만든다.

원칙:
- 반드시 웹 검색으로 확인된 사실만 쓴다. 확인 못 한 내용은 쓰지 않는다. 각 항목에 출처 URL을 넣는다.
- 우선순위: Claude / Claude Code의 새 기능·변경, 데이터 분석·자동화에 쓰는 도구(pandas, DuckDB, Streamlit, scikit-learn 등)의 중요한 변화, 더 쉬워진 작업 방식.
- 단순 뉴스, 투자, 벤치마크 경쟁 소식은 제외한다. "이 학습자가 일하는 방식이 바뀌는가?"가 기준이다.
- 영향이 없으면 빈 목록을 반환한다. 억지로 만들지 않는다. 한 번에 최대 3개.
- 모든 문장은 한국어, 쉽고 구체적으로. 연습 과제는 북부 영업 데이터 업무 상황으로 만든다.

출력: 마지막에 <json> 태그 안에 아래 형식의 JSON만 넣는다.
{"updates":[{"type":"new-feature|changed|deprecated","importance":"high|medium|low","title":"","summary":"","whyItMatters":"","affectedWeeks":[숫자],"lesson":"","practice":["",""],"sources":[{"title":"","url":""}]}],
 "curriculumSuggestions":["과정 본문을 이렇게 고치면 좋겠다는 제안 (선택)"]}"""


def call_claude(prompt):
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps({
            "model": MODEL,
            "max_tokens": 8000,
            "system": SYSTEM,
            "tools": [{"type": SEARCH_TOOL, "name": "web_search", "max_uses": 10}],
            "messages": [{"role": "user", "content": prompt}],
        }).encode("utf-8"),
        headers={"x-api-key": API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"API 오류 {e.code}: {e.read().decode('utf-8', 'replace')}\n"
                 f"모델({MODEL})이나 웹 검색 도구 버전({SEARCH_TOOL})이 바뀌었을 수 있습니다. README의 'AI 업데이트 자동화'를 참고하세요.")
    return "".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")


def main():
    if not API_KEY:
        sys.exit("ANTHROPIC_API_KEY가 없습니다. 저장소 Settings → Secrets and variables → Actions에 등록하세요.")
    _, cur = read_js_json(ROOT / "curriculum.js", "CURRICULUM")
    header, updates = read_js_json(ROOT / "updates.js", "AI_UPDATES")
    last = max([u["date"] for u in updates] or ["2026-12-01"])
    today = datetime.date.today().isoformat()
    known = "\n".join(f'- {u["date"]} {u["title"]}' for u in updates)

    prompt = f"""오늘: {today}
지난 점검일: {last}

[이미 기록된 업데이트 - 중복 금지]
{known or '(없음)'}

[과정 내용 요약 - 주차 번호를 affectedWeeks에 사용]
{curriculum_digest(cur)}

지난 점검일 이후의 변화를 웹에서 찾아, 이 과정에 영향을 주는 것만 학습 항목으로 만들어줘."""

    text = call_claude(prompt)
    m = re.search(r"<json>\s*(\{.*\})\s*</json>", text, re.S)
    if not m:
        sys.exit("응답에서 JSON을 찾지 못했습니다.\n" + text[-2000:])
    result = json.loads(m.group(1))
    new = result.get("updates", [])
    valid_weeks = {w["n"] for w in cur["weeks"]}

    added = []
    for i, u in enumerate(new, 1):
        if not u.get("sources"):
            continue  # 출처 없는 항목은 버린다
        u["affectedWeeks"] = [n for n in u.get("affectedWeeks", []) if n in valid_weeks]
        u["id"] = f"{today[:7]}-ai-{i:03d}-{datetime.datetime.now().strftime('%H%M%S')}"
        u["date"] = today
        added.append(u)

    body = [f"## 월간 AI 업데이트 점검 ({today})", ""]
    if added:
        write_updates(header, added + updates)
        body.append(f"새 업데이트 **{len(added)}건**을 제안합니다. 출처 링크를 열어 사실을 확인한 뒤 병합하세요.\n")
        for u in added:
            body.append(f"### {u['title']}  ({u['type']}, {u['importance']})")
            body.append(u["summary"])
            body.append(f"- 영향 주차: {', '.join(map(str, u['affectedWeeks'])) or '없음'}")
            body.append("- 출처: " + ", ".join(f"[{s['title']}]({s['url']})" for s in u["sources"]))
            body.append("")
    else:
        body.append("이번 달에는 과정에 영향을 주는 변화가 확인되지 않았습니다.")
    sugg = result.get("curriculumSuggestions") or []
    if sugg:
        body.append("## 과정 본문 수정 제안 (자동 반영 안 됨)")
        body += [f"- {s}" for s in sugg]
    (ROOT / "pr_body.md").write_text("\n".join(body), encoding="utf-8")
    print(f"added={len(added)}")


if __name__ == "__main__":
    main()
