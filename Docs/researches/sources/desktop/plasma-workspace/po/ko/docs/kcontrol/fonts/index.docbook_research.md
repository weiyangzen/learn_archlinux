# Research: sources/desktop/plasma-workspace/po/ko/docs/kcontrol/fonts/index.docbook

Source group: `group-012886-4ed0407ff570`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/ko/docs/kcontrol/fonts/index.docbook`

- **Purpose**: Korean DocBook user documentation for KDE/Plasma Fonts settings (`kcm_fonts`), explaining per-font-role selection, global adjustment, anti-aliasing options, and forced DPI behavior.
- **Important symbols/configuration**:
  - Document metadata: `article id="fonts"`, Korean language include entity, `date` = `2018-12-10`, `releaseinfo` = `Plasma 5.14`.
  - Main section IDs: `kcm_fonts`, `fonts-aa`, `fonts-dpi`.
  - UI labels captured in translation: 일반/고정폭/작음/도구 모음/메뉴/창 제목/작업 표시줄/데스크톱, plus `선택...`, `모든 글꼴 설정...`, anti-aliasing and DPI controls.
  - Assets referenced: `main.png`, `adjust-all.png`.
  - Operational note: DPI change applies only to newly started programs.
- **Dependencies**:
  - KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
  - KDE entity resolution (`&kde;`, author entities, `&Qt;`, `&language;`).
  - Screenshot assets must exist alongside this doc.
  - External informational links to Wikipedia (subpixel rendering, font hinting).
- **Integration role**:
  - Part of localized end-user help for Plasma System Settings font module.
  - Bridges UI behavior and user expectations for font rendering controls in Korean locale.
  - Serves as documentation surface for distribution-packaged KDE help content.
- **Risks / maintenance concerns**:
  - Version drift: content targets Plasma 5.14 (2018); current UI/options may differ in newer Plasma releases.
  - Platform drift: guidance references X11 command (`xdpyinfo | grep resolution`), less relevant on Wayland-first systems.
  - Link rot or external content changes in Wikipedia references.
  - Translation accuracy can drift if source English docs changed without synchronized Korean updates.
- **Study notes**:
  - Treat this as UX-contract documentation: verify each described control still exists in current `kcm_fonts`.
  - Cross-check anti-aliasing and DPI behavior against modern Qt/Plasma rendering stack (especially Wayland).
  - If auditing localization quality, compare section IDs and control names with upstream source doc to detect missing/obsolete strings.

