# SD-Director

[中文](./README.md) | [English](./README.en.md) | [日本語](./README.ja.md) | **한국어**

**ByteDance Seedance 2.0 / 2.5 / 2.6(Dreamina / 지멍)** 및 최신 AI 비디오 생성 모델을 위한 범용 디렉터급 Agent Skill 스위트입니다. **Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw** 등 `SKILL.md` 표준을 지원하는 모든 AI 에이전트(및 웹 채팅 프로젝트)에서 사용할 수 있습니다.

가벼운 **2-Skill 아키텍처(`sd-director` + `sd-white-model`)**로 구성되어 텍스트 투 비디오(T2V), 이미지 투 비디오(I2V), 시작/끝 프레임 전환(FLF2V), `@` 에셋 단일 매핑 멀티모달 참조(R2V/V2V), 영상 부분 편집 및 연장(Edit/Extend), 180° 시선 축을 지키는 멀티샷 스토리보드, 촬영 장비 광학 및 POV, 종합 조명·렌즈 플레어, 거장 감독 미학 레시피, 로컬 Blender 기반 화이트 모델 프리비즈 MP4 자동 렌더링까지 폭넓게 지원합니다.

## 디렉터리 구조

```text
seedance-prompt-skill/
├── .gitignore
├── LICENSE                                 # MIT 라이선스
├── plugin.json                             # "name": "sd-director"
├── README.md                               # 중국어 README (기본)
├── README.en.md                            # 영어 README
├── README.ja.md                            # 일본어 README
├── README.ko.md                            # 한국어 README
└── skills/
    ├── sd-director/                        # 메인 디렉터 Skill (프롬프트/카메라/조명/감독 스타일 통합, 온디맨드 로딩)
    │   ├── SKILL.md                        # 진입점: 모드 게이트, 7요소/스토리보드/Edit, @에셋 단일 매핑 규칙, 모듈 라우터
    │   ├── references/                     # 온디맨드 참조 매뉴얼
    │   │   ├── omni-reference.md           # @이미지/@비디오/@오디오 단일 매핑, I2V/V2V/R2V/FLF2V/Edit/Extend
    │   │   ├── pitfalls.md                 # 붕괴 방지 안정화 키워드, 4대 물리 철칙, 모호한 표현→시각 언어 변환표
    │   │   ├── storyboard.md               # 다인물 동선표, 180° 축 유지, 샷 분할 부하 가이드
    │   │   ├── camera-optics.md            # 샷 사이즈, 시작→종료 카메라 무브먼트, 장비별 광학 프리셋 및 초점거리/심도
    │   │   ├── pov-handheld.md             # 1인칭 POV, 핸드헬드 다큐멘터리, 셀피 POV, 신원 복제 방지 규칙
    │   │   ├── lighting.md                 # 자연광/영화/스튜디오 조명, 노출 전환, 렌즈 플레어, 다큐멘터리 인공조명 금지 규칙
    │   │   ├── director-styles.md          # 8대 감독·영화 미학 레시피 (릴리 슈슈/이와이 슌지/고레에다 히로카즈/왕가위/신카이 마코토/웨스 앤더슨/빌뇌브/핀처)
    │   │   └── onboarding.md               # 사용 가이드, 입력 템플릿 3종 및 제어 문구 모음
    │   └── examples/                       # 중복을 제거한 실전 예제 라이브러리
    │       ├── prompt-cases.md             # 커머스, 카메라 모션 복제, 멀티샷 서사, 감독풍, FLF2V, Edit/Extend, 진단 사례
    │       └── pov-templates.md            # POV 실전 템플릿 8종 (핸드헬드 다큐, 셀피, 신원 복제 방지)
    └── sd-white-model/                     # 독립 Blender 프로그래매틱 화이트 모델 프리비즈 Skill (로컬 Blender 필요)
        ├── SKILL.md                        # Coding Agent가 이미지/텍스트로 블록 마네킹 프리비즈 MP4를 생성하는 워크플로
        ├── scripts/
        │   ├── blocky_rig.py               # 파라메트릭 관절 블록 인형 라이브러리 (키/색상/정면 마커/동작/소품)
        │   └── render_previz.py            # JSON 기반 헤드리스 렌더링 CLI (H.264 MP4 + 3프레임 프리뷰 + .blend 출력)
        ├── references/
        │   └── blender-previz-guide.md     # JSON Spec 필드, 좌표 규칙, 레퍼런스 이미지→3D 배치 팁, Seedance @视频1 연동법
        └── examples/
            └── scene-specs.md              # 바로 실행 가능한 씬 Spec 4종 및 커스텀 Python 스크립트 예제
```

## 빠른 시작: 입력 예시

전체 입력 템플릿과 제어 문구는 [onboarding.md](./skills/sd-director/references/onboarding.md), 입출력 실전 예제는 [prompt-cases.md](./skills/sd-director/examples/prompt-cases.md)에서 확인할 수 있습니다.

### 1. 표준 6줄 입력 템플릿

```text
작업: <새 영상 (T2V/I2V/R2V) / 시작·끝 프레임 (FLF2V) / 영상 뒷부분 연장 / 부분 편집 (Edit) / 진단만>
화면비 및 길이: <예: 16:9, 8초>
에셋: <예: @图片1 캐릭터 외모와 의상 고정(배경 미상속), @视频1 카메라 무브먼트만 참조>
스타일/장비: <예: 릴리 슈슈의 모든 것 스타일 / 시네마 카메라 85mm 얕은 심도 / 일반 스마트폰 POV>
스토리 및 사운드: <시작 상태 → 핵심 변화 → 종료 상태; 환경음, 효과음, 대사 또는 무음>
출력 형식: <전체 플랜(기본) / 최종 프롬프트만 / 기존 구조 유지 미세 조정>
```

### 2. 자주 쓰는 자연어 요청 예시 (5가지)

- **모호한 요청을 시각 언어로 변환**: `16:9, 8초 Seedance 프롬프트 써줘. 비 온 뒤 밤거리를 걷는 남자와 길가에 세워진 검은색 클래식 스포츠카. 고급스럽고 질감이 살아 있으며 바닥에 딱 붙은 접지감 있는 영화적 화면으로 만들어줘. 최종 프롬프트만 출력해줘.`
- **감독 스타일 지정**: `@图片1 의 흰 셔츠 소년을 사용해 『릴리 슈슈의 모든 것』 스타일로 16:9 한여름 논밭 영상 프롬프트를 만들어줘. 유선 헤드폰을 쓰고 거센 바람 속에 서 있으며 매미 소리, 바람 소리, 희미한 피아노만 넣어줘.`
- **Blender 화이트 모델 프리비즈 MP4 생성**: `이 레퍼런스 이미지를 바탕으로 Blender로 16:9, 5초 간단 화이트 모델 프리비즈 영상을 렌더링해줘. 키 1.80m 빨간 블록 인형이 앞으로 두 걸음 걷고 오른쪽 앞의 1.63m 흰 인형이 손을 흔들며 카메라가 천천히 푸시인. 지멍 @视频1 용 MP4로 출력해줘.`
- **신원 복제 방지 POV 인터랙션**: `@图片1 은 카페 맞은편에 앉아 있는 여자야. 일반 스마트폰 1인칭 POV로 따뜻한 라떼를 앞에 내려놓는 장면을 써줘. 전경 손은 짙은 차콜색 소매로 지정해서 맞은편 인물과 복제되지 않게 하고 자연 창광만 써줘.`
- **원문 유지 충돌 진단**: `내 스토리는 바꾸지 말고 아래 프롬프트의 충돌 지점만 진단해줘: "일반 스마트폰 핸드헬드 촬영, 85mm 크리미 보케, 고정 카메라로 360도 오빗하며 주인공이 뛰다가 실수로 미끄러져 넘어짐."`

## 다양한 Agent에서 사용하는 방법 (How to Use)

먼저 저장소를 로컬에 클론합니다(또는 아래 범용 CLI로 한 줄 설치 가능):

```bash
git clone https://github.com/Observer-L/seedance-prompt-skill.git ~/sd-director
```

### 방법 1: Agent Skills 범용 CLI 원라인 설치 (Claude Code / Codex / Cursor / Windsurf 등 지원)

```bash
npx skills add Observer-L/seedance-prompt-skill
```

### 방법 2: Claude Code

전역 `~/.claude/skills/` 또는 프로젝트의 `.claude/skills/`에 심볼릭 링크(또는 복사)합니다:

```bash
mkdir -p ~/.claude/skills
ln -s ~/sd-director/skills/sd-director ~/.claude/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.claude/skills/sd-white-model
```

새 Claude Code 세션을 시작해 자연어로 요청하거나 `/sd-director`로 직접 호출할 수 있습니다.

### 방법 3: OpenAI Codex CLI

Codex는 전역 `~/.codex/skills/` 및 프로젝트의 `.agents/skills/`를 자동으로 인식합니다:

```bash
mkdir -p ~/.codex/skills
ln -s ~/sd-director/skills/sd-director ~/.codex/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.codex/skills/sd-white-model
```

### 방법 4: Cursor

Cursor는 전역 `~/.cursor/skills/` 및 프로젝트의 `.cursor/skills/`(또는 `.agents/skills/`)를 지원합니다:

```bash
mkdir -p ~/.cursor/skills
ln -s ~/sd-director/skills/sd-director ~/.cursor/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.cursor/skills/sd-white-model
```

### 방법 5: Antigravity

`~/.gemini/config/skills.json`에 상위 `skills` 디렉터리를 등록하면 두 Skill이 자동으로 로드됩니다:

```json
{
  "entries": [
    {
      "path": "~/sd-director/skills"
    }
  ]
}
```

또는 `~/.gemini/config/skills/`에 개별 심볼릭 링크를 생성할 수 있습니다:

```bash
mkdir -p ~/.gemini/config/skills
ln -s ~/sd-director/skills/sd-director ~/.gemini/config/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.gemini/config/skills/sd-white-model
```

### 방법 6: 기타 Agent (OpenClaw / Windsurf / Cline / Copilot) 및 웹 채팅

- **Agent Skills 표준 호환 도구**: `skills/sd-director`와 `skills/sd-white-model`을 해당 도구의 스킬 디렉터리(보통 `.agents/skills/` 또는 도구 기본 `skills/` 폴더)에 복사하거나 심볼릭 링크합니다.
- **웹 LLM (ChatGPT Projects / Claude Projects / Gemini Gems)**: [skills/sd-director/SKILL.md](./skills/sd-director/SKILL.md)를 시스템 지침으로 설정하고 필요한 `skills/sd-director/references/` 문서를 프로젝트 지식 파일로 업로드해 사용할 수 있습니다.

> **Blender 요구 사항**: `sd-director`로 프롬프트만 작성할 때는 로컬 의존성이 전혀 필요하지 않습니다. `sd-white-model`로 3D 화이트 모델 프리비즈 MP4를 렌더링할 경우에만 로컬에 [Blender](https://www.blender.org/)(3.x / 4.x / 5.x 호환)를 설치하세요.

## 라이선스 (License)

이 프로젝트는 [MIT License](./LICENSE)에 따라 배포됩니다.
