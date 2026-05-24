# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/joystick/index.docbook

Source group: `group-012194-9eb1b5bcb941`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/joystick/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook article documenting the KDE/Plasma System Settings joystick module (`kcm_joystick`).
- User-facing help content: device selection, axis position visualization, button-state checks, axis numeric values, and calibration workflow.

**Important Symbols / Configuration**
- DocBook root and metadata:
  - `<article id="joystick" lang="&language;">`
  - `<!DOCTYPE ... kdedbx45.dtd ...>` (KDE DocBook variant)
  - Entities: `% addindex "IGNORE"`, `% Portuguese "INCLUDE"` (localization/build behavior)
- Versioning metadata:
  - `<date>2015-04-09</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- Main section anchor:
  - `<sect1 id="kcm_joystick">`
- UI terms documented (Portuguese labels):
  - `Dispositivo`, `Posição`, `Botões`, `Eixos`, `Calibrar`, `Mostrar o seguimento`, `CARREGADO`
- Screenshot assets referenced:
  - `joystick-main.png`
  - `joystick-calibration.png`

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- Localization entity setup (`Portuguese`, `language` entity resolution from build context).
- Image assets must exist at referenced relative paths for complete rendered docs.
- KDE documentation toolchain that transforms DocBook to end-user help output.

**Integration Role**
- Part of `plasma-desktop` translated documentation tree (`po/pt/...`), likely consumed by KDE Help Center or packaged localized docs.
- Provides localized guidance aligned to joystick KCM UI and behavior, reducing configuration friction for Portuguese-speaking users.

**Risks / Maintenance Concerns**
- Potential drift against current UI: metadata indicates Plasma 5.3-era text; modern UI labels/flows may differ.
- Hardcoded terms like `CARREGADO` may become inconsistent if runtime UI strings changed.
- Broken-doc risk if screenshot files move/rename.
- Translation freshness risk: calibration instructions may lag backend/input-stack behavior changes.

**Study Notes**
- Treat this file as localization/content, not executable logic.
- For research, cross-check with:
  - source English DocBook for semantic parity,
  - current joystick KCM UI labels/workflow,
  - screenshot asset existence and relevance.
- Useful anchors for indexing/document mapping: `article id="joystick"` and `sect1 id="kcm_joystick"`.

