"""
GitHub 이슈로 주차별 숙제 일정 만들기 (선택 사항)

GitHub CLI(gh)가 설치되어 로그인되어 있어야 한다:  gh auth login
사용법 (저장소 폴더에서):
    python scripts/create_issues.py 2026-12-14            # 시작일(월요일)
    python scripts/create_issues.py 2026-12-14 --breaks 2027-02-08
    python scripts/create_issues.py 2026-12-14 --dry-run  # 만들지 않고 미리보기

만드는 것:
  - 주차마다 마일스톤 1개 (마감일 = 그 주 일요일)
  - 주차마다 이슈 1개 (숙제 체크리스트, 단계 라벨)
이후 GitHub의 Issues / Milestones / Projects 화면에서 일정을 관리할 수 있다.
"""
import argparse, datetime, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_curriculum():
    text = (ROOT / "curriculum.js").read_text(encoding="utf-8")
    body = text[text.index("=") + 1:].strip().rstrip(";")
    return json.loads(body)


def monday(d):
    return d - datetime.timedelta(days=d.weekday())


def gh(args, dry):
    print("gh " + " ".join(a if " " not in a else repr(a[:60]) for a in args))
    if dry:
        return ""
    r = subprocess.run(["gh"] + args, capture_output=True, text=True)
    if r.returncode != 0 and "already_exists" not in r.stderr and "already exists" not in r.stderr:
        print(r.stderr, file=sys.stderr)
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("start")
    ap.add_argument("--breaks", nargs="*", default=["2027-02-08"])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    cur = load_curriculum()
    breaks = {monday(datetime.date.fromisoformat(b)) for b in a.breaks}
    d = monday(datetime.date.fromisoformat(a.start))

    for p in cur["phases"]:
        gh(["label", "create", p["id"], "--color", p["color"].lstrip("#"), "--description", p["name"], "--force"], a.dry_run)

    for w in cur["weeks"]:
        while d in breaks:
            d += datetime.timedelta(days=7)
        due = d + datetime.timedelta(days=6)
        ms = f'{w["n"]:02d}주차 ({d.isoformat()})'
        gh(["api", "repos/{owner}/{repo}/milestones", "-f", f"title={ms}", "-f", f"due_on={due.isoformat()}T23:59:59Z",
            "-f", f'description={w["title"]}'], a.dry_run)
        tasks = "\n".join(f'- [ ] {t["text"]} ({t["hours"]}h)' for t in w["tasks"])
        rec = "\n".join(f'- [ ] {t["text"]}' for t in cur["recurring"])
        body = (f'**목표**: {w["goal"]}\n\n**자립 단계**: Lv{w["level"]} {cur["levels"][str(w["level"])]["name"]}\n\n'
                f'## 숙제\n{tasks}\n{rec}\n\n## 산출물\n{w["deliverable"]}\n\n## 검증\n- [ ] {w["check"]}\n\n'
                f'기간: {d.isoformat()} ~ {due.isoformat()}')
        gh(["issue", "create", "--title", f'{w["n"]}주차. {w["title"]}', "--body", body,
            "--label", w["phase"], "--milestone", ms], a.dry_run)
        d += datetime.timedelta(days=7)


if __name__ == "__main__":
    main()
