# Research: sources/graphics/xserver/hw/xquartz/mach-startup/mach_startup_types.h

Source group: `group-022484-d0fdeb891b1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/.gitignore`
- **Purpose:** Ignores generated Mach IPC artifacts and built binaries in this subdir.
- **Important entries:** `mach_startup*.{h,c}` (MIG outputs), `X11.bin`, `Xquartz`.
- **Integration role:** Keeps source tree clean when `mig` and build steps emit files alongside sources.
- **Risks:** Generated files are intentionally untracked; debugging build issues may require checking local generated content manually.
- **Study notes:** Matches `meson.build` outputs exactly, confirming MIG-generated files are build-time products.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/bundle-main.c`
- **Purpose:** Main X11.app server-side launcher/daemon entrypoint. Hosts Mach IPC server, manages startup policy, and can exec client/startx flows.
- **Important symbols/config:**
  - `server_main(...)`: actual X server entry (from Quartz server side).
  - MIG handlers: `do_start_x11_server`, `do_request_fd_handoff_socket`, `do_request_pid`.
  - IPC registration: `checkin_or_register(server_bootstrap_name)`.
  - Startup commands from prefs: `app_to_run`, `login_shell`, `startx_script` with defaults.
  - Env/config constants: `BUNDLE_ID_PREFIX`, `X11BINDIR`, `XSERVER_VERSION`.
- **Dependencies:** CoreFoundation prefs/bundle APIs, Mach bootstrap/MIG, GCD (`dispatch_async`), Xlib, ASL logging, Unix domain sockets, external xserver globals (`noPanoramiXExtension`, `noCompositeExtension`).
- **Integration role:** Central coordinator between Xquartz stub launcher and in-process X server startup; receives launch parameters over Mach and hands off launchd display socket fd via Unix socket ancillary data.
- **Risks:**
  - Uses `tmpnam()` for socket path generation (race/insecurity-prone pattern).
  - `ensure_path()` uses `sizeof(temp)` on a pointer in `strnstr`, likely incorrect bound.
  - Pref commands are executed via shell `-c`; behavior is preference-driven and shell-sensitive.
  - `alloca` for argv/envp copies depends on IPC payload sizes (stack pressure risk).
  - Uses deprecated bootstrap registration path (`bootstrap_register`) fallback.
- **Study notes:** Key control flow is split: process startup logic (`startup_trigger`) vs long-lived Mach message loop (`mach_msg_server`).

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/bundle_trampoline.c`
- **Purpose:** Mach-O trampoline executable for app bundle entry, then `exec`-style handoff to `X11.sh` (or `X11`) to preserve login-shell environment behavior.
- **Important symbols/config:**
  - `executable_path()` using `_NSGetExecutablePath`.
  - `main()` builds target path, sets `argv[0]`, then `posix_spawn` with `POSIX_SPAWN_SETEXEC`.
- **Dependencies:** dyld path API, `libgen` (`dirname`), `posix_spawn`, `access`.
- **Integration role:** Solves macOS LaunchServices/TCC/Rosetta issues by ensuring bundle main executable is Mach-O while still delegating to script/bootstrap flow.
- **Risks:** assert-heavy error handling aborts on runtime failures; memory from `executable_path()`/`asprintf` is not reclaimed (acceptable post-exec path, less so on failure paths).
- **Study notes:** This is a compatibility shim, not business logic; behavior is intentionally minimal and process-replacement oriented.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/launchd_fd.c`
- **Purpose:** Retrieves the display listening FD passed by `launchd` during check-in.
- **Important symbols/config:**
  - `launchd_display_fd()`.
  - Keys: `LAUNCH_KEY_CHECKIN`, `LAUNCH_JOBKEY_SOCKETS`, lookup names `BUNDLE_ID_PREFIX ":0"` then fallback `":0"`.
  - `ERROR_FD` sentinel return.
- **Dependencies:** legacy `launch.h` API, ASL logging, `errno`.
- **Integration role:** Used by stub launcher before contacting X11.app, so the display socket can be handed over instead of re-created.
- **Risks:** Strict expectations (single socket, exact names) can fail in atypical launchd setups; relies on deprecated launchd C API family.
- **Study notes:** Handles expected non-launchd start case by treating `EACCES` as common/non-fatal path to `ERROR_FD`.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/launchd_fd.h`
- **Purpose:** Public header for launchd display FD retrieval helper.
- **Important symbols/config:** `#define ERROR_FD -1`, declaration of `launchd_display_fd(void)`.
- **Dependencies:** None beyond C compilation unit inclusion.
- **Integration role:** Shared contract between `launchd_fd.c` and `stub.c`.
- **Risks:** Minimal; sentinel-based API requires callers to check `-1` consistently.
- **Study notes:** Tiny interface boundary isolating launchd-specific logic.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/mach_startup.defs`
- **Purpose:** MIG interface definition for Mach IPC between stub and X11.app server process.
- **Important symbols/config:**
  - `subsystem mach_startup 1000;`
  - `serverprefix do_;` maps requests to `do_*` handlers in C.
  - Types: `string_t` (1024), `string_array_t`.
  - Routines: `start_x11_server`, `request_fd_handoff_socket`, `request_pid`.
- **Dependencies:** Mach `.defs` includes + imported `mach_startup_types.h`.
- **Integration role:** Generates client/server glue used by both binaries (`mach_startupUser.c`, `mach_startupServer.c`, headers).
- **Risks:** Fixed-size string transport can truncate longer args/env values; protocol evolution must keep client/server generated code in sync.
- **Study notes:** This file defines the actual startup protocol surface area; reading it gives the minimal IPC contract quickly.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/mach_startup_types.h`
- **Purpose:** Shared C type definitions for MIG marshalling.
- **Important symbols/config:** `STRING_T_SIZE 1024`, `typedef char string_t[STRING_T_SIZE];`, `typedef string_t * string_array_t;`.
- **Dependencies:** Consumed by MIG definition/import and compiled sources.
- **Integration role:** Keeps wire-format-related string sizing centralized.
- **Risks:** Hard-coded size may be insufficient for long environment values/arguments.
- **Study notes:** Protocol constraints here directly shape copying patterns in `stub.c` and `bundle-main.c`.

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/meson.build`
- **Purpose:** Build orchestration for mach-startup components and generated IPC sources.
- **Important symbols/config:**
  - `custom_target('mach_startup', ...)` invoking `mig`.
  - Defines: `bundle_id_def`, `XSERVER_VERSION`, `X11BINDIR`.
  - Executables:
    - `X11.bin` (main server binary, includes MIG server+user stubs).
    - `X11` (trampoline binary).
    - `Xquartz` (stub launcher, includes launchd_fd + MIG user stub).
- **Dependencies:** macOS frameworks (Carbon, CoreAudio, IOKit, CoreServices, optional OpenGL), Xorg libs (`libXquartz`, `libxserver`, etc.), optional Sparkle/GLX.
- **Integration role:** Encodes the multi-binary startup architecture and shared generated artifacts.
- **Risks:** Build toggles (`build_glx`, `build_sparkle`) alter dependency graph; MIG tool availability is required.
- **Study notes:** Useful map of architectural split: stub (`Xquartz`) -> IPC -> server (`X11.bin`) with separate bundle entry trampoline (`X11`).

### FILE: `sources/graphics/xserver/hw/xquartz/mach-startup/stub.c`
- **Purpose:** Client-side stub (`Xquartz`) that ensures X11.app is running, obtains launchd display fd, performs fd handoff, and requests server startup over Mach IPC.
- **Important symbols/config:**
  - Bundle identifiers: `kX11AppBundleId`, `kX11AppBundlePath`.
  - Launch sequence helpers: `set_x11_path()`, `connect_to_socket()`, `send_fd_handoff()`.
  - Signal forwarding: `signal_handler` relays SIGINT/SIGTERM to X11.app PID.
  - IPC flow: `bootstrap_look_up` -> optional `LSOpenApplication` -> `request_pid` -> `request_fd_handoff_socket` -> `start_x11_server`.
- **Dependencies:** CoreServices LaunchServices, Mach bootstrap + MIG user stubs, launchd fd helper, ASL logging, Unix sockets with SCM_RIGHTS.
- **Integration role:** Bridge from command-line/launchd context into app-bundle-hosted X server process, including DISPLAY socket ownership transfer.
- **Risks:**
  - Startup robustness depends on polling loop timing (up to ~20s) after `LSOpenApplication`.
  - Fixed-size IPC string copies can truncate long argv/env.
  - `send_fd_handoff()` closes fd and caller also closes it, creating a double-close pattern.
  - Relies on legacy APIs (ASL, older LaunchServices patterns, Mach bootstrap).
- **Study notes:** This file is the operational “orchestrator” on the client side; pair with `bundle-main.c` for full handshake/state flow.

