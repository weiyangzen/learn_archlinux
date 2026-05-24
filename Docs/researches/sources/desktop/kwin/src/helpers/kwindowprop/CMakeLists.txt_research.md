# Research: sources/desktop/kwin/src/helpers/kwindowprop/CMakeLists.txt

Source group: `group-011256-b4b4a7f53ba2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/kwin/src/helpers/kwindowprop/CMakeLists.txt`

### Purpose
Defines a small helper executable `kwindowprop` and wires its build/install in KWin’s CMake tree.

### Important symbols / configuration
- `add_executable(kwindowprop main.cpp)`: single-source binary target.
- `target_link_libraries(kwindowprop Qt::Core Qt::DBus)`: explicit Qt runtime dependencies.
- `install(TARGETS kwindowprop ${KDE_INSTALL_TARGETS_DEFAULT_ARGS})`: installs with KDE-standard target install args.

### Dependencies
- Build-time: CMake target setup plus KDE install macro variable.
- Link/runtime: `Qt::Core`, `Qt::DBus`.

### Integration role
- Registers `kwindowprop` as a helper tool under `src/helpers/...`.
- Indicates this utility is intended to ship with normal target installation, not just developer-only tooling.

### Risks
- Assumes `Qt::DBus` is available; build fails if Qt DBus module is missing.
- Install behavior depends on externally defined `KDE_INSTALL_TARGETS_DEFAULT_ARGS` in parent KDE build config.

### Study notes
- Minimal build recipe suggests intentionally lightweight CLI helper.
- No additional compile definitions/options here; behavior is entirely in `main.cpp`.


## File: `sources/desktop/kwin/src/helpers/kwindowprop/main.cpp`

### Purpose
Implements a CLI that queries KWin over D-Bus (`queryWindowInfo`) and prints returned key/value window metadata.

### Important symbols / configuration
- D-Bus call setup:
  - Service: `org.kde.KWin`
  - Path: `/KWin`
  - Interface: `org.kde.KWin`
  - Method: `queryWindowInfo`
- Blocking call:
  - `QDBusConnection::sessionBus().call(..., QDBus::Block, INT_MAX)`
- Reply type:
  - `QDBusReply<QVariantMap>`
- Special error handling:
  - Treats `org.kde.KWin.Error.UserCancel` as non-error exit (`0`).
- Output:
  - Iterates `QVariantMap` via `asKeyValueRange()` and prints `key: value.toString()`.

### Dependencies
- Qt DBus stack: `QDBusConnection`, `QDBusMessage`, `QDBusReply`.
- Qt Core/value types: `QStringLiteral`, `QVariantMap`, `QLatin1StringView`.
- C++ standard I/O (`std::cout`, `std::cerr`).

### Integration role
- Acts as an introspection/debug helper for KWin window info retrieval through existing KWin D-Bus API.
- Likely used interactively or in scripts due to plain-text stdout format.

### Risks
- Uses `INT_MAX` timeout with blocking call: can hang effectively indefinitely if bus/service is stalled.
- No argument parsing or filtering; output format is fixed and may be unstable for machine parsing if upstream keys/values change.
- `value.toString()` may lose type fidelity for non-string QVariant payloads.

### Study notes
- The non-fatal handling of `UserCancel` implies `queryWindowInfo` may involve user interaction/selection.
- Error reporting includes both D-Bus error name and message, useful for diagnosing KWin-side failures.


