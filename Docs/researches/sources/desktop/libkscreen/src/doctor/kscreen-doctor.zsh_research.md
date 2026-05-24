# Research: sources/desktop/libkscreen/src/doctor/kscreen-doctor.zsh

Source group: `group-011520-cbcc542e4033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/libkscreen/src/doctor/CMakeLists.txt`
- **Purpose**: Builds and installs the `kscreen-doctor` CLI utility and its zsh completion script.
- **Important config/symbols**:
  - `add_executable(kscreen-doctor main.cpp doctor.cpp doctor.h)`.
  - Links against `Qt::DBus`, `KF6::Screen`, `KF6::ScreenDpms`.
  - Installs binary via `${KDE_INSTALL_TARGETS_DEFAULT_ARGS}`.
  - Installs zsh completion as `_kscreen-doctor` into `${KDE_INSTALL_ZSHAUTOCOMPLETEDIR}`.
- **Dependencies**: KDE Frameworks 6 screen stack + Qt DBus + Screen DPMS component.
- **Integration role**: Packaging/build glue for the doctor tool in the broader libkscreen project.
- **Risks**:
  - Tight coupling to KDE install dir variables; packaging environments must provide those.
  - DPMS support is compile/link-time coupled via `KF6::ScreenDpms`.
- **Study notes**:
  - Confirms this is a first-class installed tool, not just a test utility.
  - Completion deployment implies stable user-facing CLI surface.

### `sources/desktop/libkscreen/src/doctor/doctor.cpp`
- **Purpose**: Core runtime logic for `kscreen-doctor`: query display config, print info/JSON, parse per-output commands, apply atomic configuration changes, and handle DPMS actions.
- **Important symbols/configuration**:
  - `Doctor::start()` dispatches modes: `--info`, `--json`, `--outputs`, positional output ops, `--dpms`, `--log`.
  - `m_changed` gates writes; `applyConfig()` only executes `SetConfigOperation` when mutations occurred.
  - `parseOutputArgs()` is the command grammar engine for `output.<target>.<subcmd>[.<value>...]`.
  - `findOutput()` accepts name/uuid/numeric id; special `activeOutput` resolved via KWin D-Bus (`org.kde.KWin.activeOutputName`).
  - `showOutputs()` prints rich capability/state dump (VRR, RGB range, HDR/WCG, ICC, brightness/dimming, DDC/CI, bits-per-color, EDR, sharpness, auto-rotate, ABM, custom modes).
  - DPMS branch uses `Dpms` object, Wayland-only guard, optional `--dpms-excluded` filtering by `QScreen::name()`.
  - Uses private serializer symbol `KScreen::ConfigSerializer::serializeConfig(...)` for JSON output.
- **Dependencies**:
  - Qt Core/Gui/DBus/JSON APIs, C++20 (`std::ranges`, `std::expected`, `std::format`, `std::views::zip`).
  - Internal libkscreen classes: `Config`, `Output`, `Mode`, backend manager, get/set config operations, logging.
  - External integration: KWin D-Bus, compositor/backend capability reporting.
- **Integration role**:
  - Acts as a thin orchestration layer over libkscreen data model + operations.
  - User-facing CLI grammar maps directly to `Output` property setters and config priority APIs.
  - Provides both machine-readable (`--json`) and human-readable diagnostics (`--outputs`).
- **Risks**:
  - Very large `parseOutputArgs()` chain is high-maintenance and prone to drift between help/completion/docs and behavior.
  - Parsing by `.` delimiter forces path-like values (ICC paths) into reconstruction logic; quoting/escaping edge cases may remain fragile.
  - Some validation is inconsistent or potentially typo-prone (example: `edrPolicy` error text mentions `automatic`, code accepts `never/always`).
  - DPMS `show` assumes compositor sends all outputs’ states together; comment acknowledges this approximation.
  - Exit-code semantics are spread across branches; hard to guarantee stable contract.
- **Study notes**:
  - Good entry point for feature additions: add setter branch in `parseOutputArgs()`, expose in help/completion, ensure `m_changed=true`.
  - Capability checks in `showOutputs()` are useful reference for which features are backend-dependent.
  - Private-symbol JSON serialization suggests potential ABI/internal API sensitivity.

### `sources/desktop/libkscreen/src/doctor/doctor.h`
- **Purpose**: Public class interface for `Doctor` command handler/orchestrator.
- **Important symbols/configuration**:
  - Core lifecycle/API: `setOptionList`, `start`, `configReceived`, `parseOutputArgs`, `applyConfig`.
  - Lookup helpers: `findOutput`, `findMode`.
  - Mutation helpers mirror many output settings (`setMode`, `setScale`, `setHdrEnabled`, `setAutoRotatePolicy`, etc.).
  - Members: `m_config`, parser pointer, `m_changed`, positional args list, `m_dpmsClient`.
- **Dependencies**:
  - Qt object model (`QObject`, `Q_OBJECT`, `QCommandLineParser`).
  - libkscreen shared types (`OutputPtr`, `ModePtr`, `ConfigPtr`).
  - C++ `<expected>` for apply result.
- **Integration role**:
  - Encapsulates CLI business logic behind a single QObject used by `main.cpp`.
  - Keeps parsing, state mutation, and config apply flow centralized.
- **Risks**:
  - Parser stored as raw pointer; relies on caller lifetime discipline.
  - Header exposes many mutators publicly though mostly internal-use, increasing surface for accidental misuse.
- **Study notes**:
  - Interface reflects “command interpreter + transactional apply” architecture.
  - Signals are declared but not prominently used in provided implementation.

### `sources/desktop/libkscreen/src/doctor/kscreen-doctor.zsh`
- **Purpose**: Zsh completion script for `kscreen-doctor`, including dynamic completions based on live system state.
- **Important symbols/configuration**:
  - `_kscreen-doctor-check-jq`: gates advanced completions on `jq` availability.
  - `_kscreen-doctor-outputs`: queries `kscreen-doctor --json | jq` to complete connected outputs by id and name.
  - `_kscreen-doctor-mode`: resolves output modes, prioritizes current/preferred suggestions, formats labels.
  - `_kscreen-doctor-priorities`: computes priority range from connected output count.
  - `_arguments` spec covers global options and deep `output.<id|name>.<subcmd>` grammar branches.
- **Dependencies**:
  - Runtime tools: `kscreen-doctor`, `jq`, zsh completion system helpers (`_describe`, `_alternative`, `_wanted`, etc.).
- **Integration role**:
  - UX layer that mirrors CLI grammar and reduces command mistakes for interactive users.
  - Uses machine JSON output as source of truth for dynamic suggestion lists.
- **Risks**:
  - Completion grammar can lag behind new subcommands in `doctor.cpp` (not all newer fields appear here).
  - Heavy reliance on `jq`; without it, completion quality degrades.
  - Calls `kscreen-doctor --json` during completion, which may be slower or fail in unusual runtime contexts.
- **Study notes**:
  - Strong example of “self-describing CLI via JSON” reuse.
  - If adding a new subcommand in C++, update this script in lockstep.

### `sources/desktop/libkscreen/src/doctor/main.cpp`
- **Purpose**: CLI entrypoint; defines option parsing, long-form help text/examples, and starts Qt event loop + `Doctor`.
- **Important symbols/configuration**:
  - Builds `QGuiApplication` with `setDesktopSettingsAware(false)`.
  - Registers options: `--info`, `--outputs`, `--json`, `--dpms`, `--dpms-excluded`, `--log`.
  - Positional args carry output-setting operations.
  - Passes parsed positional args to `Doctor::setOptionList()` then calls `Doctor::start()`.
- **Dependencies**:
  - Qt GUI/CLI parser stack and `doctor.h`.
- **Integration role**:
  - Sole bootstrap point connecting user CLI input to `Doctor` business logic.
  - Help text doubles as user-facing command reference.
- **Risks**:
  - Embedded usage text can drift from actual parser behavior and completion script.
  - Commented error-code section indicates historical contract but not enforced/centralized in this file.
- **Study notes**:
  - Main intentionally thin; most behavior is delegated to `Doctor`.
  - Any new option should be added here, then implemented in `Doctor::start()` and completions/help updated.

