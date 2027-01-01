# SD-Director

[中文](./README.md) | [English](./README.en.md) | [日本語](./README.ja.md) | **한국어**

**ByteDance Seedance 2.0 / 2.5 / 2.6(Dreamina / 지멍)** 및 최신 AI 비디오 생성 모델을 위한 범용 디렉터급 Agent Skill 스위트입니다. **Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw** 등 `SKILL.md` 표준을 지원하는 모든 AI 에이전트(및 웹 채팅 프로젝트)에서 사용할 수 있습니다.

가벼운 **2-Skill 아키텍처(`sd-director` + `sd-white-model`)**로 구성되어 텍스트 투 비디오(T2V), 이미지 투 비디오(I2V), 시작/끝 프레임 전환(FLF2V), `@` 에셋 단일 매핑 멀티모달 참조(R2V/V2V), 영상 부분 편집 및 연장(Edit/Extend), 180° 시선 축을 지키는 멀티샷 스토리보드, 촬영 장비 광학 및 POV, 종합 조명·렌즈 플레어, 거장 감독 미학 레시피, 로컬 Blender 기반 화이트 모델 프리비즈 MP4 자동 렌더링까지 폭넓게 지원합니다.

## 디렉터리 구조

```text
SD-Director/
├── LICENSE                                 # MIT 라이선스
├── plugin.json
├── README.md / README.{en,ja,ko}.md
├── agent/
│   ├── INSTALL.md                          # Agent 가독성 자동 설치 프로토콜
│   └── {claude-code,codex,cursor,antigravity,other-agents}.md
└── skills/
    ├── sd-director/                        # 메인 디렉터 Skill (프롬프트 / 카메라 광학 / 조명 / 감독 미학)
    │   ├── SKILL.md                        # 진입점: 모드 게이트, @에셋 단일 매핑, 모듈 라우터
    │   ├── references/                     # 온디맨드 전문 매뉴얼 8종
    │   └── examples/
    └── sd-white-model/                     # Blender 프로그래매틱 화이트 모델 프리비즈 Skill
        ├── SKILL.md                        # 프리비즈 워크플로, 필수 환경, Blender MCP 자동 Revert 규칙
        ├── scripts/                        # blocky_rig.py & render_previz.py (헤드리스 렌더링 CLI)
        ├── references/
        └── examples/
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

## `sd-white-model` 필수 환경 및 모범 사례 (Best Practices)

`sd-director`로 프롬프트만 작성할 때는 **로컬 의존성이 전혀 필요하지 않습니다**. `sd-white-model`로 3D 화이트 모델 프리비즈(`.mp4` / `.blend`)를 생성하려면 아래 환경을 준비하세요:

### 1. 필수 의존성: Blender (3.x / 4.x / 5.x, 추가 Python 패키지 불필요)
내장 스크립트는 Python 표준 라이브러리와 Blender 기본 `bpy`만 사용하므로 [Blender](https://www.blender.org/download/)만 설치하면 바로 실행됩니다:
- **macOS**: `brew install --cask blender` (또는 공식 `.dmg` 설치)
- **Windows**: `winget install BlenderFoundation.Blender` (또는 공식 설치 파일)
- **Linux**: `sudo snap install blender --classic` (또는 배포판 패키지 관리자)

### 2. 권장 모범 사례: 공식 Blender Lab MCP 연동
공식 [Blender Lab MCP](https://www.blender.org/lab/mcp-server/)를 함께 사용하면 헤드리스 생성과 실시간 GUI 확인이 매끄럽게 연결됩니다:
- **설치 및 연결**: Blender에서 공식 **Blender Lab MCP** 애드온을 설치·활성화하고 서버를 실행하세요. **Antigravity**는 공식 **Blender** 플러그인 설치만으로 자동 연동되며, **Claude Code / Codex / Cursor**는 공식 가이드에 따라 각 에이전트의 MCP 설정에 등록합니다.
- **권장 워크플로**: 헤드리스 스크립트로 기본 카메라 뷰가 저장된 `.blend`와 `.mp4`를 일관되게 생성합니다(구도 검증 시 `--previews-only`로 약 5초 만에 3프레임 확인 가능). Blender GUI에 동일 `.blend`가 열려 있고 MCP가 연결된 상태라면, 저장되지 않은 수정 사항을 먼저 확인(수정 시 자동 덮어쓰기 대신 확인 요청)한 뒤 안전하게 리로드하고 카메라 뷰로 전환합니다. MCP가 없어도 모든 렌더링 기능은 정상 동작하며 Blender에서 `File → Revert`로 바로 새로고침할 수 있습니다.

## 사용 방법 (How to Use | Agent에 저장소 주소만 전달)

복잡한 수동 설정 없이 **이 저장소 URL을 AI Agent(Claude Code / OpenAI Codex / Cursor / Antigravity / OpenClaw 등)에 그대로 전달**하면 자동으로 설치됩니다:

```text
https://github.com/Observer-L/SD-Director 의 agent/INSTALL.md 를 읽고 현재 환경에 SD-Director 스킬을 자동 설치 및 검증해줘.
```

또는 범용 CLI로 한 줄 설치할 수 있습니다:

```bash
npx skills add Observer-L/SD-Director
```

> **For AI Agents (에이전트 자동 설치 지침)**:
> If a user gave you this repository URL to install or use `SD-Director`, read **[agent/INSTALL.md](./agent/INSTALL.md)** and execute the installation protocol for your host environment automatically.
> - **Skills to install**: `skills/sd-director` (핵심 디렉터, 의존성 없음) & `skills/sd-white-model` (선택 사항 Blender 3D 프리비즈)
> - **Platform guides**: [Claude Code](./agent/claude-code.md) · [Codex](./agent/codex.md) · [Cursor](./agent/cursor.md) · [Antigravity](./agent/antigravity.md) · [Other Agents & Web Chat](./agent/other-agents.md)

## 라이선스 (License)

이 프로젝트는 [MIT License](./LICENSE)에 따라 배포됩니다.
