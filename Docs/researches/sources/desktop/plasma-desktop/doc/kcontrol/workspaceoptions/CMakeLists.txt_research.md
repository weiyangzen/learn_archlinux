# Research: sources/desktop/plasma-desktop/doc/kcontrol/workspaceoptions/CMakeLists.txt

Source group: `group-011809-c90e1abec725`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/workspaceoptions/CMakeLists.txt`

**Purpose**
- Registers and installs the Workspace Options handbook for KDE docs build/install.

**Important symbols/configuration**
- `kdoctools_create_handbook(...)`: KDE DocTools macro to build DocBook handbook artifacts.
- `index.docbook`: declared as the source document.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into English bundled docs path.
- `SUBDIR kcontrol/workspaceoptions`: installs under the System Settings module doc subpath.

**Dependencies**
- KDE ECM/KDocTools CMake infrastructure.
- `KDE_INSTALL_DOCBUNDLEDIR` CMake install-dir variable.
- The sibling DocBook file (`index.docbook`) must exist and be valid.

**Integration role**
- Connects this documentation unit into the repository-wide KDE docs pipeline so it is built and packaged with Plasma desktop docs.

**Risks**
- Locale hardcoded to `/en`; translation handling depends on broader docs layout/tooling.
- Any DocBook validation/build error in `index.docbook` breaks handbook generation.

**Study notes**
- Minimal file by design; most behavior is in KDocTools macro definitions and global KDE CMake config.

---

### FILE: `sources/desktop/plasma-desktop/doc/kcontrol/workspaceoptions/index.docbook`

**Purpose**
- User-facing handbook page for **General Behavior** settings in Plasma System Settings (workspace interaction defaults and toggles).

**Important symbols/configuration**
- DocBook header uses KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`.
- Root: `<article id="workspaceoptions" lang="&language;">`.
- Metadata:
  - `<title>General Behavior</title>`
  - `<date>2023-01-30</date>`
  - `<releaseinfo>&plasma; 5.27</releaseinfo>`
- Main content structure: `<variablelist>` of settings descriptions.
- Documented options include:
  - Plasma tooltips, OSD popups, animation speed
  - Single-click vs double-click file/folder behavior
  - Scrollbar track click behavior (page-step vs jump-to-click)
  - Middle-click paste behavior
  - Tablet Mode (auto/always/never)

**Dependencies**
- KDE DocBook entities/macros (`&plasma;`, author entities like `&Burkhard.Lueck;`, `&language;`).
- KDE documentation toolchain for entity resolution and rendering.

**Integration role**
- Canonical textual spec/help content for the Workspace Options KCM in System Settings.
- Consumed by KHelpCenter/installed docs through the CMake handbook macro.

**Risks**
- Potential drift versus actual UI labels/behavior as Plasma evolves (release tagged 5.27).
- Entity/DTD coupling: broken or changed shared entities can fail build/render.
- Wording ambiguity in some options (e.g., middle-click “clipboard” wording vs selection clipboard expectations on Linux) may confuse users.

**Study notes**
- This file is descriptive, not implementation logic; useful for mapping expected UX semantics and option taxonomy before tracing backing config keys in source code.

