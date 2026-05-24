# Research: sources/desktop/kwin/doc/kwinvirtualkeyboard/CMakeLists.txt

Source group: `group-010927-828393e6980c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/doc/kwinvirtualkeyboard/CMakeLists.txt`

- **Purpose**: Installs the Virtual Keyboard handbook as part of KWin documentation packaging.
- **Important symbols/configuration**:
  - `kdoctools_create_handbook(...)`: KDE docs build/install macro.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into bundled English docs path.
  - `SUBDIR kcontrol/kwinvirtualkeyboard`: places docs under the KCM-style subpath.
  - `index.docbook`: declared handbook source entrypoint.
- **Dependencies**:
  - KDE ECM/KDocTools CMake infrastructure (macro must be available).
  - `KDE_INSTALL_DOCBUNDLEDIR` CMake variable from KDE install dir setup.
  - Companion DocBook file (`index.docbook`).
- **Integration role**:
  - Connects this module’s documentation into the desktop help/doc install tree so Help Center/System Settings docs can resolve it.
- **Risks**:
  - Hardcoded `/en` destination may be fine for source language, but localization install behavior depends on broader i18n tooling elsewhere.
  - If `kdoctools_create_handbook` or install dir vars are not included in parent CMake, build/configure fails.
- **Study notes**:
  - Verify where parent `CMakeLists.txt` includes KDocTools.
  - Check other KWin doc modules for consistent `SUBDIR` conventions and localization handling.

## `sources/desktop/kwin/doc/kwinvirtualkeyboard/index.docbook`

- **Purpose**: End-user help page for the KWin Virtual Keyboard settings module.
- **Important symbols/configuration**:
  - DocBook article id: `kwinvirtualkeyboard`.
  - Title: **Virtual Keyboard**.
  - Metadata: author (Yuri Chornoivan), date `2021-04-27`, release `Plasma 5.22`.
  - Keywords: `KDE`, `Systemsettings`, `virtual`, `keyboard`.
  - Content states behavior: virtual keyboard auto-enables when no hardware keyboard is detected; user can choose keyboard or `None`.
- **Dependencies**:
  - KDE DocBook DTD variant (`dtd/kdedbx45.dtd`).
  - Entity setup for translation/language includes (`&language;`, translator role comment).
  - External link reference to Wikipedia virtual keyboard page.
- **Integration role**:
  - Serves as the handbook content that the CMake install rule packages.
  - Documents the UI semantics of a System Settings/KWin configuration module for users and translators.
- **Risks**:
  - Behavior description may drift from runtime logic if auto-enable conditions changed since Plasma 5.22.
  - Advice about installing input method engines is broad; may become outdated or distro-specific.
  - External link dependency may age or become less relevant.
- **Study notes**:
  - Cross-check this text with current KWin virtual keyboard implementation and KCM labels.
  - Review nearby translated docs to confirm entity/language conventions are still current.
  - If updating docs, align release/date metadata with current Plasma version.

