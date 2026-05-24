# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/splashscreen/splash-main.png

Source group: `group-012225-1ac494cc0c87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/splashscreen/index.docbook`

- **Purpose**: Brazilian Portuguese DocBook page for the Plasma Splash Screen KCM (System Settings module), explaining preview, selection, and download/install flow for splash themes.
- **Key symbols/configuration**:
  - Doc type: KDE DocBook 4.5 variant (`dtd/kdedbx45.dtd`).
  - Entities: `%addindex "IGNORE"` and `%Brazilian-Portuguese "INCLUDE"` drive localization/conditional content behavior.
  - Root metadata: `article id="splashscreen"`, `lang="&language;"`, `date 08/04/2021`, `releaseinfo Plasma 5.20`.
  - UI terms surfaced via tags like `<guilabel>` and `<guibutton>` for consistent rendering in KDE help.
  - External link: `https://store.kde.org` for “Baixar novas telas de apresentação...”.
  - Screenshot bindings: `splash-main.png` and `get-new-theme.png`.
- **Dependencies**:
  - KDE DocBook toolchain and shared entity definitions (`&language;`, `&systemsettings;`, author mail entities).
  - Image assets must exist at referenced relative paths.
- **Integration role**:
  - Localized user-facing documentation consumed by KDE help/docs packaging for `pt_BR`.
  - Tied to splashscreen KCM behavior and Get Hot New Stuff workflow.
- **Risks / maintenance concerns**:
  - Version drift: text targets Plasma 5.20 (2021); UI labels/flow may have changed.
  - Terminology drift in translation (`tela de abertura` vs `tela de apresentação`) can reduce consistency.
  - Broken entity/image references will fail doc build or render incompletely.
  - External store URL/workflow assumptions may become stale.
- **Study notes**:
  - Validate against current upstream English doc for semantic parity.
  - Run DocBook validation + rendered preview checks with entities resolved.
  - Confirm screenshots still match current UI and button labels.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/splashscreen/splash-main.png`

- **Purpose**: Screenshot asset used by the splashscreen documentation page (`fileref="splash-main.png"`), illustrating the KCM UI.
- **Important symbols/configuration (from PNG stream/metadata)**:
  - Standard PNG chunk structure present (`IHDR`, `gAMA`, `sRGB`, `cHRM`, `pHYs`, `bKGD`, `IDAT`, `IEND`).
  - Embedded `tEXt` metadata includes:
    - `date:create` and `date:modify`: `2015-04-17T22:34:48-03:00`
    - `Description`: `Classe da janela: systemsettings5`
    - `Título`: `Tela de apresentação ? Configurações do Sistema`
- **Dependencies**:
  - Referenced by the DocBook file; packaging/render pipeline must include this binary unchanged.
- **Integration role**:
  - Visual evidence for the localized help page; supports user orientation in the module.
- **Risks / maintenance concerns**:
  - Screenshot age appears old relative to doc release; likely UI mismatch risk.
  - Binary corruption risk if edited with text tools; must be handled as binary.
  - If missing or path changes, docs still build but lose visual context.
- **Study notes**:
  - Re-extract/inspect with `file`/`pngcheck`/`identify` during repo work to verify dimensions/color type and integrity.
  - Compare screenshot UI against current Plasma splash KCM before publishing docs updates.

