# Research: sources/desktop/plasma-workspace/applets/manage-inputmethod/CMakeLists.txt

Source group: `group-012450-0ccfcd5845e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/manage-inputmethod/CMakeLists.txt`

- **Purpose**: Declares and builds the Plasma applet `org.kde.plasma.manage-inputmethod`.
- **Important symbols/config**:
  - `plasma_add_applet(...)`: KDE/Plasma CMake macro wiring plugin packaging/installation.
  - Plugin ID: `org.kde.plasma.manage-inputmethod`.
  - `QML_SOURCES qml/main.qml`: main UI entrypoint is QML-only from this file list.
  - `GENERATE_APPLET_CLASS`: requests generated applet class glue code (no manual C++ class shown here).
- **Dependencies**:
  - Plasma CMake tooling providing `plasma_add_applet`.
  - `qml/main.qml` must exist and be valid at build/runtime.
- **Integration role**: Build-system bridge from applet source directory into Plasma plugin artifacts discoverable by the shell via plugin ID.
- **Risks**:
  - Hard dependency on one QML entry file; rename/move without CMake update will break build.
  - Plugin ID consistency must match metadata/runtime expectations.
- **Study notes**:
  - Follow-up target: inspect `qml/main.qml` for runtime behavior and DBus/input-method backend bindings.
  - Check where generated applet class lands to understand lifecycle hooks.

## FILE: `sources/desktop/plasma-workspace/applets/manage-inputmethod/Messages.sh`

- **Purpose**: Extracts translatable strings into a POT template for this applet.
- **Important symbols/config**:
  - Uses `$XGETTEXT` over files from `find . -name \*.qml -o -name \*.cpp`.
  - Output POT: `$podir/plasma_applet_org.kde.plasma.manageinputmethod.pot`.
- **Dependencies**:
  - Environment-provided `XGETTEXT` wrapper and `podir`.
  - Presence of QML/C++ files in subtree.
- **Integration role**: Hooks applet strings into KDE localization pipeline.
- **Risks**:
  - POT basename uses `manageinputmethod` (no hyphen) while plugin ID includes `manage-inputmethod`; naming drift can confuse tooling/review.
  - `find` expression is minimal; unusual file types or paths won’t be extracted.
- **Study notes**:
  - Validate this script is invoked by top-level i18n target in the repo.
  - Confirm whether translator comments/context in QML are used consistently.

## FILE: `sources/desktop/plasma-workspace/applets/manage-inputmethod/metadata.json`

- **Purpose**: Provides KPlugin/Plasma metadata for discovery, presentation, defaults, and compatibility.
- **Important symbols/config**:
  - `KPlugin.Name`: “Input Method” (localized to many locales).
  - `KPlugin.Description`: “Manage your input methods” (localized broadly).
  - `Category`: `Accessibility`; `Icon`: `input-keyboard-virtual`; `License`: `GPL-2.0+`.
  - `EnabledByDefault`: `true`.
  - `FormFactors`: `tablet`, `handset`, `desktop`.
  - `BugReportUrl`: KDE Bugzilla component for Input Method widget.
  - `X-Plasma-API-Minimum-Version`: `6.0`.
  - `X-Plasma-NotificationAreaCategory`: `SystemServices`.
- **Dependencies**:
  - Plasma plugin loader expecting KPlugin schema.
  - Plasma 6+ API compatibility due to minimum version gate.
  - Translation infrastructure for localized metadata fields.
- **Integration role**: Runtime identity and UX-facing registration of the widget in Plasma (name, icon, category, visibility/default enablement, compatible form factors).
- **Risks**:
  - Metadata drift from build ID (`org.kde.plasma.manage-inputmethod`) could cause discovery/confusion if inconsistent elsewhere.
  - Large localized metadata surface increases maintenance burden and potential stale/partial translations.
  - `EnabledByDefault: true` means regressions affect more users immediately.
- **Study notes**:
  - Cross-check plugin ID source of truth (likely JSON plugin id field elsewhere or install path conventions).
  - Verify behavior differences across form factors (tablet/handset/desktop) in QML logic.

