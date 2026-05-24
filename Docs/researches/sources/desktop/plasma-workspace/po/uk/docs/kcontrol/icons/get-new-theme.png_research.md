# Research: sources/desktop/plasma-workspace/po/uk/docs/kcontrol/icons/get-new-theme.png

Source group: `group-013086-26df52d1315c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/icons/get-new-theme.png`
- **Purpose:** Screenshot asset for the Ukrainian Icons KCM docs, specifically the “Get New Icons…” flow.
- **Important symbols/configuration:** Standard PNG chunk structure visible (`IHDR`, `PLTE`, `IDAT`, `IEND`); appears to use **indexed color** (`color type 3`) with palette data (`PLTE`), suitable for documentation screenshots.
- **Dependencies:** Consumed by DocBook via `fileref="get-new-theme.png"` in `index.docbook`.
- **Integration role:** Visual proof/reference for the section explaining online icon-theme installation.
- **Risks:** Binary asset is opaque in text review; no easy diff semantics. Potential localization drift if UI changes but screenshot is not refreshed.
- **Study notes:** Keep this synchronized with button labels and workflow text in the “Отримати нові піктограми...” section.

---

### `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/icons/index.docbook`
- **Purpose:** Ukrainian localized DocBook article for Plasma’s icon settings module (KControl/KCM Icons).
- **Important symbols/configuration:**
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` ties content to KDE DocBook toolchain.
  - Entity toggles: `%addindex "IGNORE"`, `%Ukrainian "INCLUDE"`.
  - `<article id="icons" lang="&language;">` defines document identity and language indirection.
  - Metadata: date `9 квітня 2021 року`, release `Плазма 5.20`.
  - UI screenshots referenced: `main.png`, `use-of-icons.png`, `get-new-theme.png`, plus inline icons `edit-delete.png`, `edit-undo.png`.
  - Key UI strings documented: configure icon sizes, get new icons, install from file, apply/remove behavior.
- **Dependencies:**
  - KDE DocBook DTD and entity catalog (author/email entities such as `&Mike.McBride;`).
  - Referenced image files must exist in same docs directory.
  - KDE documentation build tooling (e.g., DocBook processing pipeline).
- **Integration role:** User-facing help page for Plasma icon theme management in Ukrainian; ties textual guidance to UI screenshots.
- **Risks:**
  - **Version drift:** Text says Plasma 5.20; UI in newer Plasma may differ.
  - **Asset coupling:** Broken/missing image refs will degrade generated docs.
  - **Translation consistency:** Terminology around theme install/remove/apply must match current UI strings.
- **Study notes:** This file is the authoritative narrative; other files here are supporting visuals. Check screenshot-label alignment whenever KCM UI changes.

---

### `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/icons/main.png`
- **Purpose:** Primary screenshot for the Icons settings page overview.
- **Important symbols/configuration:** PNG binary with `IHDR/PLTE/IDAT/IEND`; indexed-color screenshot-style encoding.
- **Dependencies:** Referenced by `index.docbook` in the introductory screenshot block (`fileref="main.png"`).
- **Integration role:** Anchors the opening explanation of what the module controls and where settings appear.
- **Risks:** Screenshot can become stale relative to live Plasma UI; binary diffs are hard to review.
- **Study notes:** If updating text structure or controls list, re-validate this image still shows the same visible controls.

---

### `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/icons/use-of-icons.png`
- **Purpose:** Screenshot for the “Configure icon sizes” subsection.
- **Important symbols/configuration:** PNG with typical chunk layout; indexed/palette format (consistent with other doc screenshots).
- **Dependencies:** Referenced by `index.docbook` (`fileref="use-of-icons.png"`).
- **Integration role:** Demonstrates the component selection + slider behavior described in the size-configuration instructions.
- **Risks:** If slider layout/labels changed upstream, instructional text may no longer match screenshot affordances.
- **Study notes:** Treat this as validation artifact for that specific workflow; update together with related paragraph text.

