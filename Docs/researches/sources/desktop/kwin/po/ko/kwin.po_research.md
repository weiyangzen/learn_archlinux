# Research: sources/desktop/kwin/po/ko/kwin.po

Source group: `group-011069-6e6c3b4a1f44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ko/kwin.po`

### Purpose
KWin의 한국어 번역 카탈로그(`.po`)입니다. 코어 윈도우 매니저, Wayland/X11 백엔드, 디버그 콘솔, 플러그인 UI, 규칙 설정(`.kcfg`), 단축키/메뉴 문자열 전반을 한국어로 현지화합니다.

### Important symbols and configuration
- PO 헤더 메타데이터:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-04-26`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Lokalize 25.08.1`
- 핵심 필드:
  - `msgid`/`msgstr`: 원문/번역
  - `msgctxt`: 동음이의 구분(버튼/액션/레이블 의미 분리)
  - `#, kde-format`, `#, kde-kuit-format`: KDE 포맷 문자열/마크업 처리
  - `#: path:line`: 원문 소스 위치 추적
- 상태 플래그:
  - `#, fuzzy` 항목 존재(검토 필요)
  - `msgstr ""` 빈 번역 항목 존재(미번역)
  - `#~` obsolete 항목 다수(과거 문자열 보존)

### Dependencies
- KDE i18n 파이프라인(소스 문자열 추출 + PO 병합)
- gettext 계열 포맷 규칙
- 런타임에서 KWin/KF 번역 로더가 카탈로그 사용
- 소스 측 모듈 의존:
  - `backends/*`, `debug_console.*`, `main_wayland.cpp`, `plugins/*`, `useractions.cpp`, `rulesettings.kcfg` 등

### Integration role
이 파일은 KWin 사용자 표면 대부분(설정 UI, 경고/오류, 단축키 이름, 디버그 이벤트, 플러그인 옵션)의 한국어 UX 품질을 직접 결정합니다. 특히 `%1/%2` 같은 동적 치환 문자열과 `msgctxt` 구분이 기능 정확도에 중요합니다.

### Risks
- 신규 문자열 일부 미번역/퍼지:
  - 예: `Remote Control`, EIS 입력 제어 허용/거부 관련 문구, `Built-in Screen` 등
- 보안/권한 관련 문자열(EIS remote control, screenshot/screen recording 숨김 규칙)의 번역 누락은 사용자 판단 오류를 유발할 수 있음.
- `%1` 자리표시자 순서/의미 오번역 시 런타임 문장 깨짐 위험.
- `#~` obsolete가 많아 유지보수 시 실제 사용 문자열과 혼동 가능.

### Study notes
- 우선 검토 대상:
  - `fuzzy` + `msgstr ""` 항목
  - 권한/보안/출력 설정 관련 문구(EIS, output management, capture exclusion)
- 이 파일만으로도 KWin 기능 표면(입력 이벤트, 가상 데스크톱, 창 규칙, 화면 출력 정책, 효과 플러그인)을 빠르게 인덱싱할 수 있음.
- 추후 분석 시 소스 파일 라인 참조(`#: ...`)를 따라가면 문자열이 어떤 실행 경로에서 노출되는지 정확히 추적 가능.

