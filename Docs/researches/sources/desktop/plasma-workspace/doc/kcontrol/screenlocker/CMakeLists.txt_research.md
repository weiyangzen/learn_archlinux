# Research: sources/desktop/plasma-workspace/doc/kcontrol/screenlocker/CMakeLists.txt

Source group: `group-012536-7a5ec7d39c68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/doc/kcontrol/screenlocker/CMakeLists.txt`
- **Purpose:** Registers and installs the Screen Locker handbook from `index.docbook`.
- **Important symbols/configuration:**  
  - `kdoctools_create_handbook(...)` is the core build macro.  
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en` sets English doc install root.  
  - `SUBDIR kcontrol/screenlocker` places docs under the module-specific path.
- **Dependencies:** KDE doc tooling (`kdoctools` CMake macros), `KDE_INSTALL_DOCBUNDLEDIR`, and presence of `index.docbook`.
- **Integration role:** Build-time link between source docs and packaged KDE help content for the Screen Locker KCM.
- **Risks:** Path/module renames can silently desync docs from UI module; hardcoded `en` relies on translation/install flow handled elsewhere.
- **Study notes:** Check where `kdoctools_create_handbook` is defined and how localized DocBook variants are discovered/installed in this repo.

### FILE: `sources/desktop/plasma-workspace/doc/kcontrol/screenlocker/index.docbook`
- **Purpose:** User-facing manual page for Screen Locking settings in System Settings.
- **Important symbols/configuration:**  
  - `<article id="screenlocker" lang="&language;">` identifies topic and language indirection.  
  - KDE DocBook doctype + entities (`kdedbx45.dtd`, `%English`, `%addindex`) drive parsing/index behavior.  
  - Metadata: `<date>2020-07-02</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`, keywords.  
  - UI contract is encoded via labels/controls (`Lock screen automatically`, `After waking from sleep`, grace period, shortcut field, `Ctrl+Alt+L`, appearance/wallpaper options).
- **Dependencies:** KDE DocBook DTD/entity infrastructure, translation system, and runtime UI strings/features in Screen Locker/KCM code.
- **Integration role:** Primary source consumed by kdoctools to generate and install help documentation for this settings module.
- **Risks:** Document appears aged (Plasma 5.20) and contains explicit FIXME noting code/doc split; likely drift risk versus current Plasma behavior/labels/options.
- **Study notes:** Validate each documented control and default shortcut against current KCM implementation; prioritize resolving the FIXME ownership split to reduce long-term doc staleness.

