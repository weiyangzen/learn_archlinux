# Research: sources/input/fcitx5/src/tools/wayland-launcher.cpp

Source group: `group-022628-6edbf8fdfca5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/tools/CMakeLists.txt`

**Purpose**
- Builds and installs optional CLI/helper binaries under `src/tools`, gated by feature/platform flags.

**Important Symbols / Configuration**
- `ENABLE_DBUS`: required to build `fcitx5-remote`.
- `ENABLE_DBUS AND WAYLAND_FOUND`: additionally required to build `fcitx5-wayland-launcher`.
- Install destinations:
  - `fcitx5-remote` -> `${FCITX_INSTALL_BINDIR}` (user-facing executable path).
  - `fcitx5-wayland-launcher` -> `${FCITX_INSTALL_LIBEXECDIR}` (helper/internal launcher path).

**Dependencies**
- Both executables link `Fcitx5::Utils`.
- Wayland launcher build also depends on CMake-side `WAYLAND_FOUND`.

**Integration Role**
- Encodes packaging/runtime intent: remote control tool is a normal binary, Wayland launcher is an internal helper for compositor integration.

**Risks**
- Misconfigured `ENABLE_DBUS`/`WAYLAND_FOUND` silently omits tools.
- Incorrect install dir variables can break downstream scripts/compositor hooks expecting these binaries.

**Study Notes**
- This file is purely build orchestration; behavior is in `remote.cpp` and `wayland-launcher.cpp`.

---

## `sources/input/fcitx5/src/tools/remote.cpp`

**Purpose**
- Implements `fcitx5-remote`, a DBus CLI client for controlling/querying Fcitx5 controller state.

**Important Symbols / Configuration**
- DBus constants:
  - Service: `org.fcitx.Fcitx5`
  - Interface: `org.fcitx.Fcitx.Controller1`
  - Path: `/controller`
- `defaultTimeout = 1000 * 1000` (commented as 1s; unit depends on fcitx DBus API expectations).
- `--check`: resolves unique DBus owner first to avoid activation race/auto-start side effects.
- `messageType` enum maps options to controller methods (activate, deactivate, toggle, reload, exit, IM/group getters/setters, X11 reconnect).

**Dependencies**
- `fcitx-utils` DBus API (`Bus`, `Message`, method call/reply handling).
- `getopt_long` for CLI parsing.
- `utf8::validate` for IM/group argument validation.
- Environment access for `DISPLAY` in `-x`.

**Integration Role**
- Thin operational bridge from shell/scripts to Fcitx5 controller DBus API.
- Supports status polling and state mutation for desktop/session tooling.

**Risks**
- Single `messageType` variable means later flags override earlier ones; multi-action invocation is not supported.
- `--check` behavior depends on option parsing order and mutates `serviceName` for subsequent calls.
- Timeout-sensitive operations may fail in slow startup situations.
- Exit path intentionally avoids activating Fcitx; scripts must handle “already stopped” as success.

**Study Notes**
- Return codes are script-friendly (`0` success, `1` failure) with direct stdout for query commands.
- `CASE` macro centralizes DBus method name mapping; good point to inspect if controller API changes.

---

## `sources/input/fcitx5/src/tools/wayland-launcher.cpp`

**Purpose**
- Implements `fcitx5-wayland-launcher`: compositor-invoked helper that asks Fcitx5 to open/reopen Wayland connection (optionally via passed socket FD) and then stays alive until Fcitx exits.

**Important Symbols / Configuration**
- `--reopen`: uses `ReopenWaylandConnectionSocket` with `WAYLAND_SOCKET` + `WAYLAND_DISPLAY`.
- Environment inputs:
  - `WAYLAND_SOCKET` parsed to integer FD via `std::from_chars`.
  - `WAYLAND_DISPLAY` fallback when no socket FD is provided.
- Watches `org.fcitx.Fcitx5` ownership via `dbus::ServiceWatcher`.
- On initial “no owner” signal, sends `org.freedesktop.DBus.StartServiceByName`.
- Uses 1s delayed connect (`addTimeEvent`) before issuing controller DBus calls.

**Dependencies**
- `fcitx-utils` DBus/event stack: `Bus`, `Message`, `ServiceWatcher`, `EventLoop`, `UnixFD`, logging/env helpers.
- POSIX/stdlib parsing/runtime pieces (`getopt_long`, `from_chars`, exceptions).

**Integration Role**
- Session glue between Wayland compositor lifecycle and Fcitx5 controller connection setup.
- Keeps process running intentionally so compositor-side expectations about launcher process lifetime are satisfied.

**Risks**
- `std::from_chars` result is not checked; malformed `WAYLAND_SOCKET` may leave invalid FD handling ambiguous.
- Asynchronous DBus errors are only logged and mapped to process failure; retry strategy is minimal.
- Process persistence is intentional but can look like a hang if caller expects immediate exit.
- Reopen path releases FD after async send; relies on DBus transfer semantics being correct.

**Study Notes**
- Connection method selection logic is key:
  - valid FD + `--reopen` -> `ReopenWaylandConnectionSocket`
  - valid FD only -> `OpenWaylandConnectionSocket`
  - no FD -> `OpenWaylandConnection`
- Service-owner transition handling (`oldOwner`/`newOwner`) is central to lifecycle correctness.

