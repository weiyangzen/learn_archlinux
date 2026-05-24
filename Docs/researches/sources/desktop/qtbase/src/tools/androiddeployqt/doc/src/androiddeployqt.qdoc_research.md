# Research: sources/desktop/qtbase/src/tools/androiddeployqt/doc/src/androiddeployqt.qdoc

Source group: `group-014714-53add95b164c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/androiddeployqt/doc/src/androiddeployqt.qdoc`

### Purpose
Documentation page for the `androiddeployqt` tool. It explains prerequisites, CLI usage, dependency detection behavior, and how Qt Creator uses the tool for Android packaging/deployment.

### Important symbols / configuration
- QDoc page/anchors:
  - `\page android-deploy-qt-tool.html`
  - `\target androiddeployqt`
- Required runtime inputs for tool usage:
  - `--input` (deployment settings JSON)
  - `--output` (build/deploy output directory)
- Generated settings file (from CMake/qmake configure step):
  - `android-<target_name>-deployment-settings.json`
- Example optional flags:
  - `--install`, `--device <serial>`, `--verbose`, `--help`
- Related CMake variable reference:
  - `QT_ANDROID_DEPLOYMENT_DEPENDENCIES`

### Dependencies and detection model
- `androiddeployqt` relies on project configuration output (Makefiles + deployment JSON) produced by CMake/qmake.
- Plugin inclusion is heuristic because Qt plugins load dynamically at runtime.
- Plugin packaging may require explicit module linkage (example given: `Qt6::Svg`) so plugin Qt deps are visible at deploy time.
- QML imports are detected by scanning QML files; runtime-created QML source strings are not reliably discoverable.

### Integration role
- Sits between build-system configuration and Android package creation/install.
- Provides a command-line interface for manual CI/terminal flows.
- Is the backend engine for Qt Creator Android deploy UI (`Build Android APK` advanced actions), including verbose diagnostics.

### Risks / caveats
- Editing the generated deployment JSON is explicitly discouraged.
- Missing plugins can occur when plugin deps are not part of app deps.
- Runtime QML loaded from C++ strings can bypass import scanning, causing missing QML deployment artifacts unless mitigated (dummy import file approach).

### Study notes
- This file is operational documentation, not implementation logic.
- Key behavior to verify in source code later: plugin dependency inference rules, verbose missing-dependency reporting, QML import scan boundaries.
- Cross-reference docs mentioned here for broader flow:
  - Deploying an Application on Android
  - Building Qt for Android projects from command line
  - Qt Creator Android Deploy Configuration

