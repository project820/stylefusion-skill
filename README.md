<p align="center">
  <img src="docs/images/cover.png" width="540" alt="StyleFusion 표지. 설계 원칙과 실제 제품 사례, 구현 후보를 뜻하는 화면 세 장이 겹쳐 있다.">
</p>

# StyleFusion

**StyleFusion은 웹 화면의 문제를 찾아 고치고 실제 동작까지 확인하는 AI 코딩 도구용 스킬이다.**
Codex에서 만들었다. “스타일퓨전으로 이 대시보드를 개선해줘”라고 요청하면 된다.

[25장 안내서 PDF](docs/StyleFusion-Guide.pdf) · [도식 13개](docs/StyleFusion-Mermaid.md) · [설치](#설치)

<p align="center">
  <img src="docs/images/before-after.png" width="540" alt="매출 대시보드의 개선 전후 비교. 개선 전에는 모든 지표의 크기가 같다. 개선 후에는 매출과 필터가 먼저 보인다.">
</p>

위 대시보드와 수치는 설명을 위해 만든 가상 사례다.

## 세 도구의 역할

| 도구 | 답하는 질문 | 대시보드에서 쓰는 예 |
| --- | --- | --- |
| [StyleGallery](https://github.com/changeroa/StyleGallery) | 어떤 설계 원칙을 지켜야 하는가? | 필터 조건을 주소에 저장해 뒤로 돌아와도 유지한다. |
| [Mobbin](https://mobbin.com) | 다른 제품은 어떻게 해결했는가? | 실제 분석 화면에서 요약과 상세의 순서를 살핀다. |
| [21st.dev](https://21st.dev) | 어떤 구조로 구현할 수 있는가? | 지표 카드와 기간 선택기 후보를 비교한다. |

StyleFusion은 세 결과를 현재 제품의 문제와 연결한다.
제품에 맞지 않는 후보는 제외하고 이유를 알린다.

## 동작 흐름

```mermaid
flowchart TD
  A["스타일퓨전으로 개선 요청"] --> B["현재 화면과 문제 확인"]
  B --> C["StyleGallery<br/>설계 원칙"]
  B --> D["Mobbin<br/>실제 제품 사례"]
  B --> E["21st.dev<br/>구현 후보"]
  C --> F["제품에 맞는 방향 결정"]
  D --> F
  E --> F
  F --> G{"무엇을 요청했는가?"}
  G -->|"조사·비교"| H["추천과 근거 전달"]
  G -->|"시안"| I["비교할 시안 제작"]
  G -->|"개선·구현"| J["기존 디자인에 맞춰 구현"]
  J --> K["실제 화면에서 동작 검증"]
  K --> L["결과와 남은 문제 전달"]
```

검토만 요청하면 문제와 재현 방법을 보고하고 마친다.

## 준비

| 항목 | 필요한 것 | 비용 |
| --- | --- | --- |
| StyleGallery | Node.js 22 이상 | 공개 저장소다. 계정이 필요 없다. 첫 검색 때 약 35MB 모델을 내려받는다. |
| Mobbin | 계정 연결 | MCP는 [Pro, Team, Enterprise 요금제](https://docs.mobbin.com/mcp/introduction)에서 쓸 수 있다. |
| 21st.dev | 계정 연결 | 검색은 무료다. 코드 복사는 이용 한도를 쓰고 AI 생성은 크레딧을 쓴다. |
| [Unslop](https://github.com/heydamir/unslop) | 선택 설치 | 공개 저장소다. AI가 만든 듯한 화면을 점검할 때 쓴다. |

요금 조건은 2026년 12월 30일에 확인했다. 가입 전에 각 서비스의 안내를 다시 확인한다.
연결하지 못한 도구가 있으면 그 사실을 알리고 나머지 근거로 진행한다.

## 설치

### 1. 스킬 복사

같은 이름의 스킬이 있으면 아래 명령은 복사하지 않고 멈춘다.

```sh
git clone https://github.com/project820/stylefusion-skill.git
cd stylefusion-skill
sh install.sh codex
```

Claude Code에서는 마지막 줄을 `sh install.sh claude`로 바꾼다.
스킬은 `~/.codex/skills` 또는 `~/.claude/skills`에 들어간다.

### 2. 세 도구 연결

Codex에서는 다음 명령을 쓴다.

```sh
codex mcp add stylegallery -- npx -y --package stylegallery stylegallery-mcp
codex mcp add mobbin --url https://api.mobbin.com/mcp
codex mcp login mobbin
codex mcp add 21st --url https://21st.dev/api/mcp
codex mcp login 21st
```

Claude Code에서는 다음 명령을 쓴다. 등록한 뒤 `/mcp`에서 Mobbin과 21st.dev에 로그인한다.

```sh
claude mcp add --scope user stylegallery -- npx -y --package stylegallery stylegallery-mcp
claude mcp add --scope user --transport http mobbin https://api.mobbin.com/mcp
claude mcp add --scope user --transport http 21st https://21st.dev/api/mcp
```

StyleGallery 명령은 실행할 때 최신 npm 패키지를 받는다. 이 저장소는 0.1.20에서 확인했다.
이미 등록한 도구는 건너뛴다. 연결한 뒤 새 대화를 연다.

## 사용 예

| 원하는 결과 | 요청 예시 |
| --- | --- |
| 조사 | 스타일퓨전으로 분석 대시보드의 필터 배치를 조사해줘. |
| 시안 | 스타일퓨전으로 이 화면의 개선 시안을 세 개 만들어줘. |
| 개선 | 스타일퓨전으로 이 대시보드를 개선해줘. |
| 검토 | 스타일퓨전으로 이 화면을 검토하고 문제만 알려줘. |

대상 화면의 주소나 캡처를 함께 준다. 꼭 유지할 기능도 적는다.

## 사용자의 승인이 필요한 일

StyleFusion은 다음 일을 사용자 승인 없이 하지 않도록 지시한다.

- 21st.dev 코드 복사와 AI 생성, 취향 저장
- 원격 캔버스 생성과 공유 범위 변경
- 비공개 코드나 화면의 외부 전송. 21st.dev 코드 검사도 여기에 포함한다.
- 제품 배포와 유료 결제

검색할 때는 검색어와 짧은 작업 요약이 Mobbin과 21st.dev로 전송된다. 개인 정보와 비공개 내용은 빼도록 지시한다.

이 규칙은 스킬 지시문이다. 실제 준수 여부는 사용하는 모델에 따라 달라질 수 있다.

## 검증한 범위

- 21st.dev 캔버스 저장 전 검사기의 시험 18건이 통과했다.
- StyleGallery 문서 검색과 Mobbin 화면 검색, 21st.dev 후보 검색을 실제로 실행했다.
- 실제 제품 하나를 처음부터 끝까지 개선하는 시험은 하지 않았다.
- Claude Code에서 전체 흐름을 실행하는 시험은 하지 않았다.

시험은 저장소에서 다시 실행할 수 있다. Python 3.9 이상을 쓴다.

```sh
python3 -B -m unittest discover -s skills/stylefusion/scripts/tests
python3 -B -m unittest discover -s tests
```

## 업데이트

스킬은 실행할 때 이 저장소와 세 도구의 공식 지침이 바뀌었는지 조회한다. 확인한 변경은 그 작업에만 적용하고 사용자에게 알린다.
설치된 파일은 스스로 바꾸지 않는다. 조회를 원하지 않으면 “외부 조회 없이”라고 요청한다.

새 버전을 받으려면 기존 두 스킬 폴더를 다른 곳으로 옮긴다. 그다음 다시 설치한다.

```sh
git pull
sh install.sh codex
```

## 라이선스와 출처

이 저장소는 [MIT 라이선스](LICENSE)를 따른다. 참고한 자료의 출처와 조건은 [NOTICE.md](NOTICE.md)에 있다.
StyleGallery, Mobbin, 21st.dev, Unslop의 공식 제품이 아니며 제휴 관계도 없다.
