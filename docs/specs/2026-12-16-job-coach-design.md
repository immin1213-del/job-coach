# job-coach 설계 문서

작성 2026-12-16 · 승인: 사용자 ("정리하고 준비되면 제작도 시작해")

## 1. 무엇을, 왜

케바케 HR 모임 회원과 취준생에게 나눠 줄 **범용 구직 도우미 플러그인**.
이력서 정리 → 7인 서류 리뷰 → 공고 매칭 → 웹 지원서 채우기를 한 저장소에서 제공한다.
GitHub에 올려 Claude(앱·Code)와 Gemini(CLI/Antigravity, Gemini 앱)에서 함께 쓴다.

참고한 재료와 가져온 것:
| 재료 | 가져온 것 |
|---|---|
| 7인 검토 프롬프트 | 규칙 7개·관점 7개·출력 6단계 — `resume-review`의 본체 |
| k-skill `job-posting-match` | 사람인·잡코리아 공고 검색은 이 스킬에 위임(설치돼 있으면) |
| greeting-application-filler | 그리팅 폼 조작 요령, "제출 금지·원본 증빙 우선·모르면 비움" 원칙. **개인정보는 전부 제거** |
| career-ops | 공고별 적합도 판정, 지원 트래커(마크다운 표) |
| job-apply-plugin | 이력서에서 사실 목록 추출 → 사용자 승인 → 재사용 답변 저장 |

## 2. 목표 / 비목표 / 실패 조건

목표
- 개인정보가 저장소에 0건. 각 사용자의 자료는 **본인 구글 드라이브**에서 읽는다.
- 한 벌의 SKILL.md가 Claude·Gemini 양쪽에서 동작(도구 이름이 아니라 행동으로 기술).
- 한국 채용 환경(사람인·잡코리아·그리팅, 자소서 글자수) 기준.

비목표
- 자동 제출, 대량 지원, 크롤링 DB 구축.
- 미국 ATS(Greenhouse·Workday 등) 전용 최적화(구조상 막지는 않음).
- 별도 웹앱/서버.

실패 조건 (동작해도 실패)
- 서류에 없는 경력·숫자·역할 확대가 결과물에 들어감.
- 제출 버튼을 누름.
- 합격 확률·점수를 단정적으로 말함(7인 프롬프트 규칙 5 계승).
- 특정인의 실제 정보·예시가 남아 있음.

## 3. 접근 방식 (검토한 것)

| 안 | 내용 | 판단 |
|---|---|---|
| A. Claude 앱 플러그인만 | 쉽지만 Gemini 불가 | 탈락 |
| B. 기존 5개를 그대로 묶기 | 개인정보·미국 기준·중복 | 탈락 |
| **C. 공용 SKILL.md + 환경별 매니페스트** | 하나의 `skills/`를 Claude 플러그인·Gemini 확장·Gemini 앱 업로드가 공유 | **채택** (사용자 승인) |

## 4. 구조

```
job-coach/
├─ .claude-plugin/plugin.json        Claude Code·Cowork
├─ .claude-plugin/marketplace.json   /plugin marketplace add <github>
├─ gemini-extension.json             gemini extensions install <github>
├─ GEMINI.md / AGENTS.md             공통 진입 안내(짧게)
├─ skills/
│   ├─ job-coach/                    안내·라우터 + 공통 원칙·환경 대응표(references/)
│   ├─ profile-builder/              드라이브 자료 → 사실 목록(profile.md) 작성·승인
│   ├─ resume-review/                7인 검토 (프롬프트 원문 + 실행 절차)
│   ├─ job-match/                    공고 확보 → 요구사항 대조 → 지원 판단 → 트래커
│   └─ application-filler/           웹 지원서 채우기, 임시저장까지
├─ gemini-app/                       Gemini 앱 "스킬"용 붙여넣기 지침 + 안내
├─ templates/                        드라이브 폴더 구조·profile·트래커 템플릿
├─ docs/                             설치 안내(비개발자용), 스펙
└─ tests/check.py                    개인정보·구조 자가 점검
```

## 5. 데이터: 사용자 드라이브 폴더 규약

```
내 드라이브/구직자료/            (이름은 사용자가 바꿀 수 있음, 처음에 묻는다)
├─ 원본/          이력서·경력기술서·자격증 PDF·성적표 (사용자가 넣음)
├─ profile.md     profile-builder가 만들고 사용자가 승인한 사실 목록
├─ answers.md     자주 쓰는 지원서 답변(지원동기 등) 재사용
└─ 지원기록.md    job-match / application-filler가 갱신하는 트래커
```
- profile.md 각 사실에는 **출처 파일명**을 붙인다. 원본 증빙과 이력서가 다르면 증빙 우선, 사용자에게 알림.
- 드라이브에 쓰기가 안 되는 환경이면 결과를 대화에 출력하고 "이 내용을 profile.md로 저장하세요"로 안내.
- 주민번호·주소·생년월일 등 민감 정보는 기본적으로 profile.md에 넣지 않고 지원서 입력 시점에 묻는다. 사용자가 원하면 넣을 수 있음.

## 6. 각 스킬의 동작

**profile-builder**: 폴더 확인 → 원본 목록 → 학력/경력/자격/어학/성과/기술을 표로 추출(출처·확실도) → 빈칸·충돌 목록 → 사용자 승인 → 저장.

**resume-review**: 공고(텍스트/URL)와 서류(profile 또는 파일) 확보 → 개인 식별정보 가리기 안내 → 7인 프롬프트 규칙·관점·출력 순서 그대로 실행. 프롬프트 원문은 `references/prompt.md`로 보관(Gemini 앱·ChatGPT에 그대로 붙여 쓸 수 있게).

**job-match**: 공고 확보(① URL/본문 붙여넣기 ② k-skill `job-posting-match`가 있으면 위임해 검색) → 요구사항 대조표(있음/약함/없음, 근거 인용) → 지원 권장/보류/비권장 + 이유(점수·확률 아님) → 지원기록.md에 행 추가.

**application-filler**: 브라우저 도구가 있는 환경에서만. 폼 텍스트·필드 추출 → profile/answers로 매핑 → 없는 값은 한 번에 묻기 → 입력 → 단계별 임시저장 → 전체 필드 덤프로 누락 점검 → **제출은 사용자**. 그리팅 요령은 `references/greeting.md`. 자소서는 글자수 확인(코드 실행 가능하면 코드로).

## 7. 환경 대응

| 행동 | Claude Code/앱 | Gemini CLI·Antigravity | Gemini 앱 |
|---|---|---|---|
| 드라이브 읽기 | Google Drive 커넥터/MCP | Workspace 확장 또는 로컬 동기화 폴더 | 기본 |
| 웹 공고 읽기 | fetch/브라우저 | web_fetch | 붙여넣기 |
| 폼 채우기 | Claude in Chrome / Playwright | 브라우저 MCP 설치 시 | 불가 |
| 공고 검색 | k-skill(npx) | k-skill(npx) | 불가 |

Gemini CLI는 2026-06-18 Antigravity CLI로 대체됨(공식 문서 배너). `gemini-extension.json`은 유지하고, 그 외 에이전트는 `skills/` 폴더를 `.agents/skills/`에 복사하는 방법을 안내(미검증, 문서에 그렇게 표기).

## 8. 빌더에게 남긴 것 (내가 정한 것)
- 저장소 이름 `job-coach`, 라이선스 MIT.
- 스킬 본문은 한국어, description은 한국어+영어 키워드.
- 자동 점검은 `tests/check.py` 하나: 개인정보 패턴 0건, 모든 SKILL.md에 name/description, 매니페스트 JSON 유효.
- GitHub 원격 저장소 생성·push는 사용자 확인 후.
