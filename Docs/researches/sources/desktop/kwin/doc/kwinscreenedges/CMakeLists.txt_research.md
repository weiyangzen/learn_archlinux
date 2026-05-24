# Research: sources/desktop/kwin/doc/kwinscreenedges/CMakeLists.txt

Source group: `group-010924-22695e97e9e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/doc/kwinscreenedges/CMakeLists.txt`

- **Purpose**
  - Declares installation of the KWin “Screen Edges” handbook from `index.docbook`.

- **Important symbols/configuration**
  - `kdoctools_create_handbook(...)`: KDE Docs build/install macro.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into English doc bundle path.
  - `SUBDIR kcontrol/kwinscreenedges`: registers handbook under the expected help namespace/subtree.

- **Dependencies**
  - KDE CMake infrastructure and KDocTools.
  - `KDE_INSTALL_DOCBUNDLEDIR` must be defined by KDE install macros/toolchain.
  - Presence of `index.docbook`.

- **Integration role**
  - Connects this doc folder to the global build/install process so help lookup (`help:/...`) can resolve packaged docs.

- **Risks**
  - Hardcoded `en` destination may be correct for source language, but translation packaging depends on external i18n flow.
  - If `SUBDIR` changes or mismatches links elsewhere, in-app help navigation can break.

- **Study notes**
  - Verify where `kcontrol/kwinscreenedges` is referenced in System Settings metadata/help buttons.
  - Check broader docs CMake patterns for localization handling consistency.

---

### FILE: `sources/desktop/kwin/doc/kwinscreenedges/index.docbook`

- **Purpose**
  - User-facing handbook article describing Screen Edges behavior and settings in KWin/System Settings.

- **Important symbols/configuration**
  - DocBook header: KDE DTD (`kdedbx45.dtd`), language entity setup (`&language;` via `% English` include).
  - Metadata:
    - `<date>2023-01-30</date>`
    - `<releaseinfo>Plasma 5.27</releaseinfo>`
    - Keywords for indexing/search.
  - Internal help cross-link:
    - `help:/kcontrol/kwineffects/index.html` (Desktop Effects module).

- **Dependencies**
  - KDE DocBook toolchain/entity catalog (`&Mike.McBride;`, `&eg;`, `&language;`).
  - KHelpCenter/help URI resolution.
  - UI labels and option names from KWin settings modules (must stay in sync with actual UI text).

- **Integration role**
  - Acts as authoritative help content for the Screen Edges settings module.
  - Explains how settings relate to other modules (Desktop Effects, Window Behavior/Movement).

- **Risks**
  - **Version drift**: text targets Plasma 5.27; option names/locations may have changed in Plasma 6+.
  - **UI-string coupling**: hardcoded labels can become stale after UI/wording refactors.
  - **Potential conceptual ambiguity**: wording around “Present Windows” for desktop switching may confuse if behavior changed.

- **Study notes**
  - Compare documented options against current KWin UI and defaults.
  - Validate all `help:/...` links resolve in current help center.
  - If this repo tracks newer Plasma, prioritize a doc refresh for renamed/moved settings.

