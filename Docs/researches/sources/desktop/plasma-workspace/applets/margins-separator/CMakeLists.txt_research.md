# Research: sources/desktop/plasma-workspace/applets/margins-separator/CMakeLists.txt

Source group: `group-012452-d64052e1a76a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/margins-separator/CMakeLists.txt`

- **Purpose**: Declares and builds the `org.kde.plasma.marginsseparator` Plasma applet package.
- **Important symbols/configuration**:
  - `plasma_add_applet(org.kde.plasma.marginsseparator ...)`: KDE build macro wiring plugin ID to packaged artifacts.
  - `QML_SOURCES qml/main.qml`: applet UI entrypoint (not shown here).
  - `RESOURCES main.xml`: bundles KConfig schema into the applet.
  - `GENERATE_APPLET_CLASS`: requests generated applet class glue code for runtime integration.
- **Dependencies**:
  - KDE Plasma CMake infrastructure providing `plasma_add_applet`.
  - QML runtime for `qml/main.qml`.
  - KConfig XML handling for `main.xml`.
- **Integration role**: Build-time bridge between source assets (QML/config) and Plasma plugin loading by plugin ID.
- **Risks**:
  - Plugin ID mismatch with metadata/runtime expectations can make applet undiscoverable.
  - Missing/renamed `qml/main.qml` or `main.xml` breaks packaging/build.
- **Study notes**:
  - Confirm where `plasma_add_applet` is defined in the workspace toolchain to understand generated outputs.
  - Compare with other minimal applet `CMakeLists.txt` for required vs optional macro arguments.

---

### FILE: `sources/desktop/plasma-workspace/applets/margins-separator/main.xml`

- **Purpose**: Defines applet configuration schema (KConfigXT).
- **Important symbols/configuration**:
  - `<group name="General">` contains one setting:
    - `entry name="icon" type="String"`, default `user-desktop`.
  - `<kcfgfile name=""/>`: empty name suggests default config file resolution behavior.
- **Dependencies**:
  - KDE KConfig/KConfigXT schema loader.
  - Any QML/C++ code that reads `General/icon`.
- **Integration role**: Exposes persistent setting(s) to the applet; packaged via CMake as a runtime resource.
- **Risks**:
  - If UI/runtime code expects different key/group/type, setting reads silently fail or fallback.
  - `icon` may be effectively unused depending on applet implementation (not visible in provided files).
- **Study notes**:
  - Check `qml/main.qml` (or generated applet class usage) for actual reads/writes of `General.icon`.
  - Verify whether empty `kcfgfile` is intentional across similar Plasma 6 applets.

---

### FILE: `sources/desktop/plasma-workspace/applets/margins-separator/metadata.json`

- **Purpose**: Registers plugin metadata for Plasma discovery, localization, categorization, and compatibility.
- **Important symbols/configuration**:
  - `KPlugin.Name`: **Margins Separator** (localized).
  - `KPlugin.Description`: separator for margin areas in supporting themes.
  - `KPlugin.Icon`: `filename-divider`.
  - `KPlugin.Category`: `Utilities`.
  - `KPlugin.License`: `GPLv2`.
  - `X-Plasma-API-Minimum-Version`: `"6.0"` (Plasma 6 compatibility floor).
  - `NoDisplay: true`: hidden from normal applet picker UI.
  - `Keywords`: localized search terms.
  - `BugReportUrl`, `Website`, `Authors`: project attribution/support metadata.
- **Dependencies**:
  - Plasma plugin loader/metadata parser.
  - Translation/localization pipeline for the many localized fields.
  - Theme behavior that supports “margin areas” for intended visual effect.
- **Integration role**: Runtime identity and policy layer; ties plugin ID semantics to discoverability, compatibility, and UX exposure.
- **Risks**:
  - `NoDisplay: true` can confuse users/testers expecting manual addability.
  - Metadata/license/author divergence from source headers can create maintenance/legal inconsistency.
  - If API minimum version is too strict/loose relative to implementation, load/runtime issues may appear.
- **Study notes**:
  - Cross-check plugin ID used by CMake (`org.kde.plasma.marginsseparator`) with metadata loading conventions in this repo.
  - Review where hidden/internal applets are instantiated (theme/layout defaults vs user-driven addition).

