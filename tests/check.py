"""job-coach 자가 점검: python tests/check.py  (표준 라이브러리만 사용)"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["job-coach", "profile-builder", "resume-review", "job-match", "application-filler"]

# 실존 인물 정보가 섞여 들어오지 않았는지: 검사할 단어는 tests/pii.local.txt(한 줄에 하나, git에 올리지 않음)에 둔다.
# 목록 자체가 개인정보라 저장소에는 넣지 않는다.
_pii_file = Path(__file__).with_name("pii.local.txt")
PII = [w.strip() for w in _pii_file.read_text(encoding="utf-8").splitlines() if w.strip()] if _pii_file.exists() else []
# 정규식: 주민번호, 휴대폰 번호
PII_RE = [re.compile(r"\d{6}-[1-4]\d{6}"), re.compile(r"01[016789]-?\d{3,4}-?\d{4}")]

fails = []


def fail(msg):
    fails.append(msg)
    print("FAIL:", msg)


def frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm


def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else None


# 1. 매니페스트 JSON
for rel in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "gemini-extension.json"]:
    t = read(rel)
    if t is None:
        fail(f"{rel} 없음")
        continue
    try:
        json.loads(t)
    except ValueError as e:
        fail(f"{rel} JSON 오류: {e}")

# 2. 스킬 frontmatter
bodies = {}
for s in SKILLS:
    t = read(f"skills/{s}/SKILL.md")
    if t is None:
        fail(f"skills/{s}/SKILL.md 없음")
        continue
    bodies[s] = t
    fm = frontmatter(t)
    if not fm:
        fail(f"{s}: frontmatter 없음")
        continue
    if fm.get("name") != s:
        fail(f"{s}: name이 폴더명과 다름 ({fm.get('name')})")
    d = fm.get("description", "")
    if not d:
        fail(f"{s}: description 없음")
    elif len(d) > 1024:
        fail(f"{s}: description {len(d)}자 > 1024")

# 3. 스킬별 필수 내용 (Review Focus)
need = {
    "profile-builder": ["증빙", "자료가 없을 때"],
    "resume-review": ["references/prompt.md", "자료가 없을 때"],
    "job-match": ["인용", "자료가 없을 때", "job-posting-match"],
    "application-filler": ["브라우저 도구가 없으면", "제출", "임시저장", "references/ats.md"],
}
for s, words in need.items():
    for w in words:
        if s in bodies and w not in bodies[s]:
            fail(f"{s}: '{w}' 내용 없음")

prompt = read("skills/resume-review/references/prompt.md") or ""
for w in ["채용담당자", "현업 팀장", "직무 전문가", "성과 검토자", "문장 편집자", "공고 매칭 검토자", "면접관",
          "{{공고}}", "{{서류}}", "확인 필요"]:
    if w not in prompt:
        fail(f"prompt.md: '{w}' 없음")
if len(re.findall(r"^\d\. ", prompt, re.M)) < 20:  # 규칙 7 + 관점 7 + 출력 6
    fail("prompt.md: 규칙·관점·출력 번호 항목이 20개 미만")

# 4. 개인정보 전수 검사 (tests/ 자신과 개발 문서는 제외)
for p in ROOT.rglob("*"):
    if not p.is_file() or ".git" in p.parts or p.parent.name == "tests":
        continue
    if p.suffix.lower() not in {".md", ".json", ".txt", ".py", ".yml", ".yaml"}:
        continue
    rel = p.relative_to(ROOT).as_posix()
    if rel.startswith("docs/specs/") or rel.startswith("docs/plans/"):
        continue  # 개발 문서는 참고 재료 이름이 나올 수 있음
    t = p.read_text(encoding="utf-8", errors="ignore")
    for w in PII:
        if w in t:
            fail(f"{rel}: 개인정보 의심 '{w}'")
    for r in PII_RE:
        if r.search(t):
            fail(f"{rel}: 개인정보 형식 의심 {r.pattern}")

if fails:
    print(f"\n{len(fails)} FAILED")
    sys.exit(1)
print("ALL CHECKS PASSED")
