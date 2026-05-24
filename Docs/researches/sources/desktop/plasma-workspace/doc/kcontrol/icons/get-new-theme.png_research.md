# Research: sources/desktop/plasma-workspace/doc/kcontrol/icons/get-new-theme.png

Source group: `group-012530-2c8b4335b334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/CMakeLists.txt`
- **Purpose:** Registers this DocBook page as a KDE handbook install target.
- **Important symbols/config:** `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/icons)`.
- **Dependencies:** KDEDocTools/CMake macro availability; `index.docbook` must parse; image assets must exist for referenced `fileref`s.
- **Integration role:** Connects this docs folder into the global Plasma docs install tree under `.../en/kcontrol/icons`.
- **Risks:** Any missing/renamed referenced media or DocBook syntax issue can fail/skip doc generation.
- **Study notes:** This file is intentionally minimal; all content logic is in `index.docbook`.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/edit-delete.png`
- **Purpose:** Inline UI icon shown in docs for “remove theme” action.
- **Important symbols/config:** PNG, **22x22**, RGBA, non-interlaced.
- **Dependencies:** Referenced by `index.docbook` via `fileref="edit-delete.png"`.
- **Integration role:** Used inside explanatory paragraph as an inline visual cue.
- **Risks:** If replaced with different size/style, inline flow/readability in generated handbook may degrade.
- **Study notes:** Small RGBA icon indicates it is likely a UI overlay glyph rather than a screenshot.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/edit-undo.png`
- **Purpose:** Inline UI icon for undoing marked theme removal.
- **Important symbols/config:** PNG, **22x22**, RGBA, non-interlaced.
- **Dependencies:** Referenced by `index.docbook` via `fileref="edit-undo.png"`.
- **Integration role:** Paired with `edit-delete.png` to document delete/undo workflow.
- **Risks:** Mismatch between text semantics and icon meaning would mislead users.
- **Study notes:** Same dimensions/type as delete icon, consistent with UI action-pair styling.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/get-new-theme.png`
- **Purpose:** Screenshot for “Get New Icons...” workflow.
- **Important symbols/config:** PNG, **838x703**, 8-bit indexed colormap, non-interlaced.
- **Dependencies:** Referenced by `index.docbook` screenshot block (`fileref="get-new-theme.png"`).
- **Integration role:** Visual evidence of online installer dialog described in text.
- **Risks:** Screenshot can become stale versus current Plasma UI; doc accuracy drift.
- **Study notes:** Indexed color suggests optimized/static screenshot asset rather than icon art.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/index.docbook`
- **Purpose:** Main handbook article for Plasma Icons KCM (`article id="icons"`).
- **Important symbols/config:**
  - DocBook 4.5 KDE variant doctype (`dtd/kdedbx45.dtd`).
  - Metadata: `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - Screenshot/image refs: `main.png`, `use-of-icons.png`, `get-new-theme.png`, inline `edit-delete.png`, `edit-undo.png`.
  - Key UI terms: **Configure Icon Sizes**, **Get New Icons...**, **Install from File...**.
- **Dependencies:** KDE entity set (`&plasma;`, author entities, etc.), DocBook toolchain, local PNG assets, external link `https://store.kde.org/`.
- **Integration role:** User-facing documentation for icon theme selection/removal/sizing/install flows.
- **Risks:**
  - Release/version staleness (text targets Plasma 5.20 era).
  - UI wording and screenshots may diverge from runtime KCM.
  - External store URL or workflow assumptions may change.
- **Study notes:** Good source for behavioral intent (delete is deferred until Apply; undo available before apply).

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/main.png`
- **Purpose:** Primary screenshot of icon theme manager.
- **Important symbols/config:** PNG, **1162x863**, 8-bit indexed colormap, non-interlaced.
- **Dependencies:** Referenced as first major screenshot in `index.docbook`.
- **Integration role:** Establishes top-level UI context for the article.
- **Risks:** High chance of UI staleness across Plasma releases.
- **Study notes:** Large dimensions indicate full-window capture used for orientation.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/icons/use-of-icons.png`
- **Purpose:** Screenshot for icon size configuration section.
- **Important symbols/config:** PNG, **402x213**, RGBA, non-interlaced.
- **Dependencies:** Referenced by `index.docbook` under “Configure Icon Sizes”.
- **Integration role:** Supports step describing component selection + slider adjustment.
- **Risks:** If KCM layout changes, this image can become misleading.
- **Study notes:** Smaller cropped asset suggests focused detail view, not full window.

