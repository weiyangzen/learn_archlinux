# Research: sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/edit-action.png

Source group: `group-011805-12ebe790bf75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/CMakeLists.txt`
- **Purpose:** Installs/builds the Solid Actions handbook docs.
- **Important symbols/config:** `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/solid-actions)`.
- **Dependencies:** KDEDocTools CMake macro (`kdoctools_create_handbook`), `KDE_INSTALL_DOCBUNDLEDIR`.
- **Integration role:** Wires `index.docbook` into Plasma’s bundled documentation tree under `en/kcontrol/solid-actions`.
- **Risks:** Hardcoded `en` path implies English source baseline; translation handling is external. Wrong install vars/macro availability would break doc packaging.
- **Study notes:** Verify where translations are generated/installed and whether this path matches current KDE doc layout expectations.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/add-action.png`
- **Purpose:** Screenshot asset for the “Add Action” dialog.
- **Important symbols/config:** PNG binary; IHDR indicates ~`312x224`.
- **Dependencies:** Referenced by DocBook via `fileref="add-action.png"`.
- **Integration role:** Visual aid in the “Add Action” section of the handbook.
- **Risks:** Screenshot may be stale vs current UI/theme/text; inaccessible if missing during doc install.
- **Study notes:** Confirm it still matches current dialog fields and button labels.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/edit-action.png`
- **Purpose:** Screenshot asset for the “Edit Action” dialog.
- **Important symbols/config:** PNG binary; IHDR indicates ~`612x555`.
- **Dependencies:** Referenced by DocBook via `fileref="edit-action.png"`.
- **Integration role:** Supports explanation of editable action properties/parameter tree.
- **Risks:** High drift risk as configuration UIs evolve; can conflict with updated terminology.
- **Study notes:** Compare screenshot against current KCM structure (parameter types, buttons, tree layout).

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/index.docbook`
- **Purpose:** Main handbook page for Plasma “Device Actions” KCM.
- **Important symbols/config:**
  - DocBook article id: `solid-actions`.
  - Sections/anchors: `kcm_solid_actions`, `icons-intro`, `add-action`, `edit-action`, `edit-parameter`.
  - Metadata: date `2018-12-10`, release `Plasma 5.14`.
  - Entities: `&language;`, `&plasma;`, `&Anne-Marie.Mahfouf;`.
  - Screenshot refs: `main.png`, `add-action.png`, `edit-action.png`.
- **Dependencies:** `dtd/kdedbx45.dtd`, KDE entity/catalog setup, screenshot files.
- **Integration role:** User-facing help content rendered through KDE help tooling (packaged by CMake macro above).
- **Risks:** Text/UI drift likely (older release tag), especially button wording and parameter model descriptions; outdated screenshots can mislead.
- **Study notes:** Cross-check each documented control (`Add`, `Edit`, `Discard/Remove`, parameter types) against current KCM behavior and labels.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/solid-actions/main.png`
- **Purpose:** Screenshot asset for the Device Actions Manager overview.
- **Important symbols/config:** PNG binary; IHDR indicates ~`1064x752`.
- **Dependencies:** Referenced by DocBook via `fileref="main.png"`.
- **Integration role:** Introductory screenshot in “Introduction” section.
- **Risks:** Same screenshot staleness and theme/localization mismatch risk; large dimensions may not reflect current scaling/UI density.
- **Study notes:** Validate whether the listed actions/table structure still visually matches current manager UI.

