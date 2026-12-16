# 환경별 도구 대응

스킬 본문은 "드라이브에서 읽는다", "웹 페이지를 읽는다", "폼에 입력한다"처럼 행동으로 쓰여 있다. 지금 환경에서 그 행동을 무엇으로 하는지 아래에서 찾는다. 도구가 없으면 오른쪽 "대체"를 따른다.

| 행동 | Claude (데스크톱 앱·Cowork) | Claude Code | Gemini CLI / Antigravity | Gemini 앱 | 대체 |
|---|---|---|---|---|---|
| 드라이브 읽기·쓰기 | Google Drive 커넥터 | Google Drive 커넥터/MCP, 또는 PC의 드라이브 동기화 폴더 | Google Workspace 확장, 또는 동기화 폴더 | 기본 제공(스킬에 파일 연결) | 파일 첨부·붙여 넣기, 결과는 복사해 저장 |
| 웹 페이지 읽기 | 웹 검색·가져오기 | WebFetch | web_fetch | 링크 붙여 넣기 | 본문 붙여 넣기 |
| 브라우저 조작 | Claude in Chrome | Claude in Chrome 또는 Playwright MCP | 브라우저 MCP를 설치한 경우만 | 불가 | 붙여 넣을 답변 목록 |
| 공고 검색(k-skill) | k-skill 플러그인 설치 시 | k-skill 플러그인 또는 `npx` | `npx` 실행 가능 시 | 불가 | 공고 링크 붙여 넣기 |
| 글자수 세기 | 코드 실행 | python/node | shell | 직접 세기(대략) | 지원서 화면 카운터 |

## 메모
- **PC 동기화 폴더**: Google Drive 데스크톱 앱을 쓰면 드라이브가 `G:/내 드라이브` 같은 경로로 보인다. 파일 도구로 그 경로의 `구직자료/`를 읽으면 된다.
- **Gemini CLI**는 공식 문서 기준 2026-06-18 Antigravity CLI로 대체되었다. Antigravity 등 Agent Skills 표준을 따르는 다른 에이전트는 이 저장소의 `skills/` 아래 폴더를 그 에이전트의 스킬 폴더(예: `.agents/skills/`)에 복사해 쓴다. (경로는 에이전트마다 다를 수 있으니 해당 문서를 확인)
- 브라우저 조작 전에는 사용자가 지원 사이트에 로그인해 두었는지 확인한다.
