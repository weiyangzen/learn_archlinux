# Research: sources/desktop/kwin/doc/windowbehaviour/CMakeLists.txt

Source group: `group-010929-b2af88ae9423`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/doc/windowbehaviour/CMakeLists.txt`

- **Purpose**
  - Declares installation/build rule for the Window Behavior handbook documentation.

- **Important symbols/configuration**
  - `kdoctools_create_handbook(index.docbook ...)`: KDE DocTools macro that converts/installs DocBook handbook content.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs English docs into KDE’s bundled docs tree.
  - `SUBDIR kcontrol/windowbehaviour`: final doc subpath used by help lookup/navigation.

- **Dependencies**
  - KDE CMake infrastructure and KDocTools.
  - `index.docbook` as source input.
  - `KDE_INSTALL_DOCBUNDLEDIR` variable from KDE install config.

- **Integration role**
  - Connects this doc folder to the KDE build/install pipeline so KWin’s Window Behavior help is packaged and available in System Settings help viewers.

- **Risks**
  - Language hardcoded to `/en` here; translation packaging relies on external i18n flow.
  - If `SUBDIR` or destination changes elsewhere, help links/menu routing can break.

- **Study notes**
  - Verify where `kcontrol/windowbehaviour` is referenced in UI/help actions.
  - Compare with other KWin doc CMake files for consistency in destination/subdir conventions.

---

## FILE: `sources/desktop/kwin/doc/windowbehaviour/index.docbook`

- **Purpose**
  - User-facing handbook for KWin “Window Behavior” settings module (Focus, Titlebar Actions, Window Actions, Movement, Advanced).

- **Important symbols/configuration**
  - Root metadata: `<article id="windowbehaviour">`, `<date>2022-08-31</date>`, `<releaseinfo>Plasma 5.26</releaseinfo>`.
  - DocBook IDs used as anchors/intra-doc contracts: `focus`, `focus-focuspolicy`, `advanced-unshading`, `advanced-placement`, `focus-multiscreen`, etc.
  - Entities/doctype:
    - KDE DocBook variant DTD `kdedbx45.dtd`.
    - entities like `&kwin;`, `&plasma;`, `&Alt;`, `&Tab;`, language entity wiring via `&language;`.
  - Behavioral option taxonomy documented in detail:
    - Focus policies (6 modes), focus-stealing levels (`None`→`Extreme`), raising rules, multiscreen focus.
    - Titlebar/button/wheel mappings, modifier-click actions (`Meta`/`Alt`), movement snap zones.
    - Advanced placement and desktop behavior, including X11-only remembered position caveat.

- **Dependencies**
  - KDE DocBook toolchain and shared entity catalogs.
  - KWin/System Settings option names and semantics (must match actual UI strings/behavior).
  - Cross-module references (Screen Edges, Window Rules, Notifications modules).

- **Integration role**
  - Canonical explanatory layer for KWin window-management settings exposed in System Settings.
  - Provides stable anchor targets for help links and contextual navigation.

- **Risks**
  - **Doc drift risk**: settings/labels can change in KWin UI while doc remains at Plasma 5.26 metadata.
  - **Platform caveat sensitivity**: explicitly states X11-only behavior for remembered positions; Wayland behavior may evolve.
  - **Feature interaction complexity**: notes that some focus modes degrade Alt+Tab/focus-stealing prevention; easy user confusion if UI does not reinforce this.
  - Large manual action matrices increase maintenance burden and translation mismatch potential.

- **Study notes**
  - Cross-check each documented option against current KCM/QML labels and backend keys.
  - Validate whether X11/Wayland notes are still accurate in current KWin branches.
  - Map section IDs to code/help-entry points to ensure anchors are still consumed correctly.

