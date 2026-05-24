# Research: sources/desktop/kscreen/console/CMakeLists.txt

Source group: `group-010814-8201a1eed7bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/console/CMakeLists.txt`
**Purpose**
Builds and installs the `kscreen-console` CLI utility for inspecting KScreen state.

**Important symbols/configuration**
- `add_definitions(-DTRANSLATION_DOMAIN=\"kscreen\")`: sets i18n translation domain.
- `add_executable(kscreen-console main.cpp console.cpp console.h)`: defines target from the console sources.
- `target_link_libraries(...)`: links Qt DBus/GUI and KDE Frameworks (`CoreAddons`, `I18n`, `Screen`, `WindowSystem`).
- `install(TARGETS ... ${KDE_INSTALL_TARGETS_DEFAULT_ARGS})`: installs via KDE standard target args.

**Dependencies**
- Qt modules: `DBus`, `Gui`.
- KDE Frameworks 6 modules: `CoreAddons`, `I18n`, `Screen`, `WindowSystem`.

**Integration role**
- This is the build-system entry tying source files to the KDE/Qt runtime stack used by the CLI.
- Ensures the binary is packaged with standard KDE install conventions.

**Risks**
- Hard dependency on KF6/Qt modules may break build in minimal environments.
- Uses global `add_definitions`, which can leak flags if this file is expanded later.

**Study notes**
- Check parent CMake for project-wide Qt/KF version constraints and `find_package` setup.
- If modularizing, prefer `target_compile_definitions` over global defines.

---

### FILE: `sources/desktop/kscreen/console/console.cpp`
**Purpose**
Implements the `Console` QObject that prints current display config, serialized config JSON, persisted config files, and monitor hooks for runtime changes.

**Important symbols/configuration**
- `Console::printConfig()`: dumps screen and per-output properties, modes, and EDID metadata.
- `Console::printJSONConfig()`: emits serialized active config as indented JSON.
- `Console::printSerializations()`: reads persisted configuration files.
- `Console::monitor()` / `monitorAndPrint()`: registers config with `ConfigMonitor` and optionally auto-prints on changes.
- `KScreen::ConfigSerializer::serializeConfig(...)` declared as external private symbol (from private header contract).
- Wayland/X11 split via `KWindowSystem::isPlatformWayland()`.

**Dependencies**
- Qt: `QDebug`, `QDir`, `QFile`, `QJsonDocument`, `QStandardPaths`, `QTextStream`.
- KScreen API: `Config`, `Output`, `Mode`, `Screen`, `Edid`, `ConfigMonitor`.
- KWindowSystem for platform detection.

**Integration role**
- Core diagnostic engine used by `main.cpp` command dispatcher.
- Bridges live KScreen objects and user-facing debug output (human-readable + JSON).

**Risks**
- Uses private/unstable serializer symbol; internal API changes can break build/runtime.
- File I/O paths are assumed; no open-error handling before reads.
- Output is debug-style and not schema-stable for automation parsing.
- `Edid *edid = output->edid();` raw pointer handling is read-only but lifecycle assumptions depend on KScreen object validity.

**Study notes**
- Compare with KScreen private headers to verify serializer ABI expectations.
- Verify behavior under missing/unreadable `kwinoutputconfig.json` / `~/.local/share/kscreen` files.
- Monitor path is passive; no explicit unsubscribe/cleanup logic in this class.

---

### FILE: `sources/desktop/kscreen/console/console.h`
**Purpose**
Declares `Console`, a QObject wrapper around `KScreen::ConfigPtr` exposing slot-style diagnostic operations.

**Important symbols/configuration**
- `class Console : public QObject` with `Q_OBJECT`.
- Public slots: `printConfig`, `printJSONConfig`, `printSerializations`, `monitor`, `monitorAndPrint`.
- Private state: `KScreen::ConfigPtr m_config`.

**Dependencies**
- Qt `QObject`.
- KScreen smart-pointer type from `kscreen/output.h` and forward-declared `KScreen::Config`.

**Integration role**
- Interface boundary between async config retrieval (`main.cpp`) and diagnostic behaviors (`console.cpp`).
- Slot methods are connectable to signal-driven workflows.

**Risks**
- Header includes `kscreen/output.h` primarily for pointer aliases; may be heavier than needed.
- Lifetime ownership is external; behavior depends on validity of injected `ConfigPtr`.

**Study notes**
- Could potentially reduce compile coupling by including a more direct type header if available.
- Slot exposure suggests intended use in signal connections, not only direct calls.

---

### FILE: `sources/desktop/kscreen/console/main.cpp`
**Purpose**
Implements CLI entrypoint, command parsing, async config fetch, and command-to-action dispatch for KScreen diagnostics.

**Important symbols/configuration**
- `dup2(1, 2)`: redirects stderr to stdout so debug output appears in one stream.
- `QCommandLineParser` positional command set: `bug|config|outputs|monitor|json`.
- `KScreen::GetConfigOperation` async request; properties used as ad-hoc context:
  - `"command"` selected CLI action
  - `"start"` timestamp for latency logging
- `configReceived(...)`: command dispatcher creating `Console` and executing requested action.
- `bug` command additionally runs `xrandr --verbose` on non-Wayland platforms.

**Dependencies**
- Qt GUI/app infra: `QGuiApplication`, `QCommandLineParser`, `QDateTime`, `QProcess`.
- KDE: `KAboutData`, `KLocalizedString`, `KWindowSystem`.
- KScreen ops: `ConfigOperation`, `GetConfigOperation`, `Config`.

**Integration role**
- Top-level orchestration layer: CLI UX, async KScreen acquisition, and process lifecycle (`qApp->quit()` for non-monitor commands).
- Couples diagnostics to platform-specific supplemental tooling (`xrandr` on X11).

**Risks**
- `qobject_cast<KScreen::GetConfigOperation *>(op)` is assumed valid without null-check.
- `QProcess::waitForFinished()` is blocking; potential hang if `xrandr` misbehaves.
- Command handling is string-based and silent on unknown command (no explicit error path).
- Memory lifecycle differs by command: monitor modes keep app running and leak `Console` intentionally for process lifetime.

**Study notes**
- Add explicit unknown-command handling and exit code strategy if turning this into automation-friendly CLI.
- Consider timeout/error handling for subprocess calls.
- Current design favors interactive diagnostics over strict robustness.

