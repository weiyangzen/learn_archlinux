# Research: sources/gaming/gamemode/lib/gamemode_client.h

Source group: `group-017849-903d8dfc4cf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamemode/lib/README.md`
- **Purpose**: Documents the client-side library split:
  - `libgamemode` handles daemon request dispatch.
  - `libgamemodeauto` auto-requests GameMode on load/unload.
  - `gamemode_client.h` is the public single-header integration surface.
- **Important symbols/config**: `GAMEMODE_AUTO` macro for constructor/destructor behavior; supervisor APIs (`*_for(pid)`); note that behavior is intended to no-op safely when daemon is absent.
- **Dependencies**: Conceptually depends on `gamemoded` and D-Bus runtime availability, but API is designed to degrade gracefully.
- **Integration role**: Defines three integration modes: manual API calls, compile-time auto mode, or `LD_PRELOAD`/`-lgamemodeauto`.
- **Risks**: Wording says `libgamemode` should not be linked directly, which can be misread without understanding header-based dynamic loading model.
- **Study notes**: This file is the contract-level overview; implementation details (sandbox routing, pidfd fallback, optional symbols) are in `client_impl.c` and `gamemode_client.h`.

### FILE: `sources/gaming/gamemode/lib/client_impl.c`
- **Purpose**: Implements the real client ABI (`real_gamemode_*`) that sends synchronous D-Bus method calls to GameMode daemon (or portal in sandbox).
- **Important symbols/config**:
  - D-Bus constants: `DAEMON_DBUS_*` and `PORTAL_DBUS_*`.
  - Sandbox detection: `in_sandbox()` checks `/.flatpak-info` and `SNAP`.
  - Request core: `make_request(...)`, `gamemode_request(...)`.
  - PIDFD handling: `use_pidfs` static flag, `open_pidfds(...)`, automatic fallback to PID integers on failure.
  - Error channel: global `error_string[512]`, exposed via `real_gamemode_error_string()`.
- **Dependencies**:
  - Internal: `<common-helpers.h>`, `<common-pidfds.h>`.
  - External: `libdbus-1`, libc/syscalls (`lstat`, `getpid`, `close`).
- **Integration role**: Backend target loaded by header wrapper; provides exported symbols that `gamemode_client.h` resolves with `dlsym`.
- **Risks**:
  - Blocking behavior (`dbus_pending_call_block`) can stall caller threads.
  - Global static state (`error_string`, `use_pidfs`) is process-global and not thread-isolated.
  - Uses `fprintf(stderr, ...)` for errors, which may be noisy in non-interactive contexts.
- **Study notes**: Key behavior is adaptive transport:
  - Native host: `com.feralinteractive.GameMode`.
  - Flatpak/Snap: `org.freedesktop.portal.GameMode`.
  - PIDFD preferred, then fallback retry.

### FILE: `sources/gaming/gamemode/lib/client_loader.c`
- **Purpose**: Minimal source that builds `libgamemodeauto` by defining `GAMEMODE_AUTO` and including `gamemode_client.h`.
- **Important symbols/config**: `#define GAMEMODE_AUTO` triggers constructor/destructor versions of start/end calls.
- **Dependencies**: Indirectly inherits header’s `dlopen/dlsym` behavior; build links with `libdl`.
- **Integration role**: Enables zero-code integration via linker flag or `LD_PRELOAD`.
- **Risks**: Automatic constructor/destructor side effects may be surprising in hosts that preload many libraries.
- **Study notes**: This file is intentionally tiny; all behavior is macro-driven from the header.

### FILE: `sources/gaming/gamemode/lib/gamemode_client.h`
- **Purpose**: Public single-header client shim that dynamically loads `libgamemode` at runtime and forwards API calls.
- **Important symbols/config**:
  - Runtime loader: `internal_load_libgamemode()` using `dlopen("libgamemode.so.0")` then fallback `"libgamemode.so"`.
  - Symbol binder: `internal_bind_libgamemode_symbol(...)` with required/optional symbol semantics.
  - Public inline APIs: `gamemode_request_start/end/query_status/..._for`, `gamemode_error_string`.
  - Auto mode hooks: `__attribute__((constructor))` / `__attribute__((destructor))` when `GAMEMODE_AUTO`.
  - Load state: `internal_libgamemode_loaded` (`1` unknown, `0` success, `-1` failure).
- **Dependencies**: `libdl`, libc headers, `pid_t` type from `<sys/types.h>`.
- **Integration role**: Primary developer-facing API; decouples applications from hard link-time dependency on `libgamemode`.
- **Risks**:
  - Header-level `static` globals imply per-translation-unit state (each TU gets its own cache/error buffer).
  - Uses `memcpy` to assign function pointers from `dlsym`; common in practice but portability-sensitive.
  - Optional APIs can fail on older hosts; caller must handle `-1` and inspect `gamemode_error_string()`.
- **Study notes**: Compatibility strategy is explicit:
  - Required symbols: start/end/error string.
  - Optional symbols: query/restart/supervisor APIs, with clear “older host?” error text.

### FILE: `sources/gaming/gamemode/lib/meson.build`
- **Purpose**: Build/install and pkg-config definition for `libgamemode`, `libgamemodeauto`, and `gamemode_client.h`.
- **Important symbols/config**:
  - Libtool-style version tuple: `lt_current/lt_revision/lt_age` -> `lt_version`.
  - `libgamemode` is a `shared_library` from `client_impl.c`, links `link_lib_common` + `dep_dbus`.
  - `libgamemodeauto` built from `client_loader.c`, links `libdl`.
  - Installs header to `path_includedir`.
  - Generates two pkg-config files: `gamemode` and `libgamemodeauto`.
- **Dependencies**:
  - Build deps: Meson, `pkgconfig` module.
  - Link deps: D-Bus for backend lib, `libdl` for dynamic loader path.
- **Integration role**: Encodes packaging contract for downstream consumers and distro integration.
- **Risks**:
  - `gamemode` pkg-config advertises only `libdl` in `libraries`, not `libgamemode`; this appears intentional for header-only consumption but could confuse consumers expecting direct linking metadata.
  - ABI version values all zero; any future ABI break requires disciplined version bumping.
- **Study notes**: The build file matches the design: public consumption is header + dynamic load path, while `libgamemodeauto` is the explicit link/preload artifact.

