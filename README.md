# job-coach — 한국 구직자를 위한 AI 구직 도우미

이력서 정리 → 7인 서류 리뷰 → 공고 매칭 → 웹 지원서 작성까지, Claude와 Gemini에서 쓰는 스킬 묶음입니다.

- **내 자료는 내 구글 드라이브에만** 둡니다. 이 저장소에는 누구의 개인정보도 없습니다.
- **없는 경력을 만들지 않습니다.** 모든 지적과 판단은 공고 문장과 내 서류 문장을 인용합니다.
- **제출은 내가 합니다.** 지원서는 임시저장까지만 채웁니다.
- 점수나 합격 확률은 말하지 않습니다.

## 4단계

| 단계 | 스킬 | 하는 일 |
|---|---|---|
| 1. 이력 정리 | `profile-builder` | 드라이브 `구직자료/원본/`의 이력서·자격증을 읽어 출처가 붙은 사실 목록(`profile.md`)을 만듭니다 |
| 2. 서류 검토 | `resume-review` | 채용담당자·현업 팀장·직무 전문가·성과 검토자·문장 편집자·공고 매칭 검토자·면접관 7명 관점으로 검토하고 수정본을 줍니다 |
| 3. 공고 매칭 | `job-match` | 공고 요구사항과 내 사실을 대조해 지원 권장·보류·비권장을 판단하고 지원기록에 남깁니다 |
| 4. 지원서 작성 | `application-filler` | 그리팅 등 웹 지원서를 채우고 임시저장합니다 |

처음이면 "구직 도와줘"라고만 말해도 `job-coach` 안내 스킬이 순서를 잡아 줍니다.

## 설치

단계별 안내는 [docs/설치안내.md](docs/설치안내.md)를 보세요.
처음 써 보는 분은 [시험 사용 가이드(PDF)](docs/job-coach_시험사용가이드.pdf)를 보세요. Claude 사용 시 / Gemini·GPT 사용 시로 나뉘어 있고, 설치 없이 쓰는 복사용 프롬프트 4종이 부록에 있습니다.

| 쓰는 곳 | 방법 |
|---|---|
| Claude Code | `/plugin marketplace add immin1213-del/job-coach` 후 `/plugin install job-coach@job-coach` |
| Claude 데스크톱 앱(Cowork) | 플러그인 메뉴에서 이 저장소 주소로 마켓플레이스 추가 → job-coach 설치 |
| Gemini CLI | `gemini extensions install https://github.com/immin1213-del/job-coach` |
| Antigravity 등 다른 에이전트 | `skills/` 아래 폴더를 그 에이전트의 스킬 폴더에 복사 |
| Gemini 앱 / ChatGPT | [gemini-app/resume-review.md](gemini-app/resume-review.md)의 지침을 붙여 넣기 (서류 검토만) |

## 환경별로 되는 것

| 기능 | Claude 앱·Code | Gemini CLI | Gemini 앱 |
|---|---|---|---|
| 이력 정리(드라이브) | ○ | △ 추가 설정 | ○ |
| 7인 서류 검토 | ○ | ○ | ○ |
| 공고 검색(사람인·잡코리아) | ○ k-skill 필요 | ○ k-skill 필요 | × 링크 붙여 넣기 |
| 지원서 자동 입력 | ○ Claude in Chrome | △ 브라우저 도구 필요 | × 답변 목록만 |

## 함께 쓰면 좋은 것
- [k-skill](https://github.com/NomaDamas/k-skill)의 `job-posting-match`: 사람인·잡코리아 공고 검색

## 참고
- 구조 참고: career-ops(공고 평가·트래커), job-apply-plugin(사실 목록 승인·답변 재사용) — 코드는 가져오지 않았습니다.

## 개발
`python tests/check.py` → `ALL CHECKS PASSED`가 나와야 합니다(매니페스트, 스킬 형식, 필수 내용, 개인정보 0건 검사).

라이선스: MIT
