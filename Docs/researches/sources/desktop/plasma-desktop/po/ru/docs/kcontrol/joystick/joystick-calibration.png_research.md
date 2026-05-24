# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/joystick/joystick-calibration.png

Source group: `group-012238-519a9d29dd12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/joystick/index.docbook`

- **Purpose**: Russian DocBook help page for KDE Plasma’s joystick KCM (`kcm_joystick`), focused on calibration and input-state inspection.
- **Important symbols/config**:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` ties content to KDE DocBook variant.
  - Entities: `% Russian "INCLUDE"` and `lang="&language;"` drive localization behavior.
  - Structural IDs: `article id="joystick"`, `sect1 id="kcm_joystick"`.
  - UI labels documented as `<guilabel>` entries: `Устройство`, `Положение`, `Кнопки`, `Оси`, `Калибровка`.
  - Screenshot references: `joystick-main.png`, `joystick-calibration.png`.
- **Dependencies**:
  - KDE DocBook toolchain + DTD/entity resolution.
  - Localized KDE docs build system.
  - Referenced PNG assets in same directory.
- **Integration role**:
  - End-user help content for System Settings module; complements runtime UI with procedural calibration instructions and interpretation of axis/button feedback.
- **Risks**:
  - Metadata is old (`9 апреля 2015`, `Plasma 5.3`), likely UI drift vs current Plasma.
  - Translation may diverge from current source/English docs.
  - If image files move/rename, DocBook render will lose screenshots.
- **Study notes**:
  - Compare against current upstream English joystick KCM docs for feature parity.
  - Verify that labels/flow still match modern Plasma and current joystick backend behavior.

---

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/joystick/joystick-calibration.png`

- **Purpose**: Screenshot asset for the calibration dialog, referenced by `index.docbook` (`fileref="joystick-calibration.png"`).
- **Important symbols/config**:
  - PNG binary (`\x89PNG`), includes standard chunks (`IHDR`, `pHYs`, `IDAT`, `IEND`).
  - Header bytes indicate roughly **563×306** resolution (`0x0233 x 0x0132`).
- **Dependencies**:
  - Consumed by DocBook renderers (HTML/PDF/help center outputs).
- **Integration role**:
  - Visual companion to calibration instructions (min/center/max axis movement workflow).
- **Risks**:
  - Static screenshot can become inconsistent with current UI.
  - Binary asset is opaque to text review/diff; accidental corruption is easy to miss without image validation.
- **Study notes**:
  - Validate rendering path in built docs and check screenshot freshness against actual KCM dialog.

---

## `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/joystick/joystick-main.png`

- **Purpose**: Main joystick module screenshot, referenced by `index.docbook` (`fileref="joystick-main.png"`).
- **Important symbols/config**:
  - PNG binary asset with expected chunk structure (`IHDR`/`IDAT`/`IEND`).
  - Exact dimensions are not reliably readable from this textual dump, but it is clearly a larger UI screenshot than the calibration image.
- **Dependencies**:
  - Same DocBook/help build pipeline as the article.
- **Integration role**:
  - Provides visual context for documented controls (`Устройство`, `Положение`, `Кнопки`, `Оси`, `Калибровка`).
- **Risks**:
  - Potential mismatch with current Plasma UI/terminology.
  - Binary-only review limitations (no semantic diff).
- **Study notes**:
  - Open the image directly during review to verify it still matches current KCM layout and Russian labels.

