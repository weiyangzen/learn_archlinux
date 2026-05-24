# Research: sources/desktop/kwin/doc/kwintabbox/taskswitcher.png

Source group: `group-010925-542ef8b9373d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/desktop/kwin/doc/kwintabbox/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/doc/kwintabbox/CMakeLists.txt)
- **Purpose**: Declares handbook build/install for KWin Task Switcher docs.
- **Important symbols/config**:
  - `kdoctools_create_handbook(index.docbook ...)`
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - `SUBDIR kcontrol/kwintabbox`
- **Dependencies**:
  - KDE DocTools/CMake macros (`kdoctools_create_handbook`)
  - `index.docbook` content file
- **Integration role**:
  - Hooks this doc set into KDE help installation tree under `kcontrol/kwintabbox`.
- **Risks**:
  - English-only destination in this rule (`/en`) can hide missing/non-wired translations.
  - Path coupling: if `SUBDIR` changes, help URLs/bookmark anchors may break.
- **Study notes**:
  - Check macro expansion output (generated targets/install rules) and confirm installed help path matches runtime `help:/kcontrol/kwintabbox/...` usage.

### FILE 2: [sources/desktop/kwin/doc/kwintabbox/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/doc/kwintabbox/index.docbook)
- **Purpose**: User handbook article for KWin Task Switcher configuration and behavior.
- **Important symbols/config**:
  - Article identity: `id="kwintabbox"`, title `Task Switcher`
  - Metadata: `<date>2023-01-30</date>`, `<releaseinfo>&plasma; 5.27</releaseinfo>`
  - Section anchors: `windows-navigating`, `visualization`, `shortcuts`, `content`, `filter-windows-by`
  - Image binding: `<imagedata fileref="taskswitcher.png" format="PNG" />`
  - Cross-module help link: `help:/kcontrol/kwinscreenedges/index.html`
- **Dependencies**:
  - KDE DocBook DTD/entity setup (`kdedbx45.dtd`, KDE entities like `&plasma;`, `&dolphin;`, `&Alt;`, etc.)
  - Local screenshot asset `taskswitcher.png`
- **Integration role**:
  - Canonical end-user documentation shipped with KWin/System Settings; likely rendered by KHelpCenter and linked from settings UI/help actions.
- **Risks**:
  - Version drift: content is explicitly tied to Plasma `5.27`; UI names/options may differ in newer releases.
  - Screenshot drift: visuals/options described may no longer match current UI.
  - Entity/link fragility: broken entities or changed `help:/` targets will fail doc build or in-app linking.
- **Study notes**:
  - Map each section to actual current UI tabs/options to identify stale terms.
  - Validate all anchors and `help:/` links after build/install.
  - If updating, keep `sect` ids stable to preserve deep links.

### FILE 3: [sources/desktop/kwin/doc/kwintabbox/taskswitcher.png](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/doc/kwintabbox/taskswitcher.png)
- **Purpose**: Screenshot asset used in the Task Switcher handbook.
- **Important symbols/config**:
  - Binary PNG file (referenced by `index.docbook` via `fileref="taskswitcher.png"`).
- **Dependencies**:
  - Must be present and correctly installed with the handbook for image rendering.
- **Integration role**:
  - Provides visual context in the “Navigating through Windows” section of the doc.
- **Risks**:
  - Stale UI capture can mislead users.
  - Large/unoptimized image can increase documentation package size.
  - Missing install/packaging of the asset breaks image display in rendered help.
- **Study notes**:
  - Open the PNG visually (not possible from raw byte dump alone) to verify accuracy vs current Task Switcher UI.
  - Confirm install artifacts include this image beside rendered doc content.

