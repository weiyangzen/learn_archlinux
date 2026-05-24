# Research: sources/gaming/gamescope/src/Apps/gamescope_hotkey_example.cpp

Source group: `group-017869-502cf9345b96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/gamescope/src/Apps/gamescope_hotkey_example.cpp`
- **Purpose:** Minimal Wayland client example showing how to register a Gamescope action binding (hotkey) and receive trigger callbacks.
- **Important symbols/config:**
  - `CActionBinding::Init(...)` creates `gamescope_action_binding`, adds keyboard trigger, description, and arms it.
  - `Wayland_Triggered(...)` logs `"Hotkey pressed!"`.
  - `GamescopeHotkeyExample::Init()` discovers `gamescope_action_binding_manager` via registry.
  - `GAMESCOPE_WAYLAND_DISPLAY` env var fallback: `"gamescope-0"`.
  - Hardcoded keysym combo in `Run()`: `Shift_L + p` (`0xffe1`, `0x0070`).
- **Dependencies:** Wayland client API + generated `gamescope-action-binding-client-protocol.h`; local `convar.h`/`Utils/Version.h` are included but not materially used here.
- **Integration role:** Developer/sample utility for validating Gamescope action-binding protocol end-to-end.
- **Risks:**
  - No visible teardown for `wl_display`/bound manager; process is infinite loop.
  - `wl_array` built for keysyms is never explicitly released.
  - Callback print has no newline (logging readability/buffering issue).
- **Study notes:** Compare with other apps’ registry/version binding patterns; verify if protocol expects explicit unarm/disarm semantics before destroy.

---

### FILE: `sources/gaming/gamescope/src/Apps/gamescope_type.c`
- **Purpose:** Terminal-driven IME test client: maps keyboard input (including escape sequences) to Gamescope input-method actions/string commits.
- **Important symbols/config:**
  - Globals: `ime_manager`, `seat`, `ime_serial`, `ime_unavailable`.
  - `ime_listener` updates serial (`done`) and availability.
  - `getch()` switches terminal to non-canonical no-echo mode per keypress.
  - Action mapping includes cursor moves, delete left/right, submit, and repeated nav actions (128-step loops for some keys).
  - Uses `GAMESCOPE_WAYLAND_DISPLAY` fallback `"gamescope-0"`.
- **Dependencies:** `wayland-client.h` + `gamescope-input-method-client-protocol.h`; POSIX terminal APIs (`termios`, `unistd`).
- **Integration role:** Manual/diagnostic tool to exercise Gamescope IME protocol behavior without full GUI stack.
- **Risks:**
  - Infinite loop makes cleanup code effectively unreachable.
  - Escape-sequence parsing is simplistic and terminal-dependent.
  - Repeated `roundtrip` after every commit can be latency-heavy.
- **Study notes:** Check protocol contract for serial freshness and commit ordering; verify whether high-frequency action loops are intended stress behavior.

---

### FILE: `sources/gaming/gamescope/src/Apps/gamescopectl.cpp`
- **Purpose:** CLI for Gamescope control/private protocols: either print capability/display info (no args) or execute a private debug command (with args).
- **Important symbols/config:**
  - `GamescopeCtl::Init(bInitControl, bInitPrivate)` selectively binds `gamescope_control` and/or `gamescope_private`.
  - Control listeners capture `feature_support`, `active_display_info`, `screenshot_taken`.
  - Private listeners consume log output and command completion (`m_uCommandCount`).
  - Info mode selected when `argc < 2`; command mode otherwise.
- **Dependencies:** Wayland + `gamescope-control-client-protocol.h` + `gamescope-private-client-protocol.h`; local `convar.h` and `Utils/Version.h`.
- **Integration role:** Primary operator/debug utility for inspecting compositor-exposed features and issuing runtime debug commands/convars.
- **Risks:**
  - `Execute()` only forwards first two arguments; extra CLI args are ignored.
  - No explicit object/display cleanup paths.
  - Registry bind uses advertised `uVersion` directly; version clamping is not shown.
- **Study notes:** Cross-check expected CLI contract for multi-word/private commands; inspect command acknowledgment usage (`m_uCommandCount`) since it is tracked but not validated.

---

### FILE: `sources/gaming/gamescope/src/Apps/gamescopereaper.cpp`
- **Purpose:** Subreaper/supervisor process that spawns a target command, reaps descendants, and kills remaining children when parent/primary child dies; optional respawn mode.
- **Important symbols/config:**
  - Entry: `GamescopeReaperProcess(...)`.
  - Options: `--label` (ignored), `--new-session-id`, `--respawn`.
  - Requires subcommand after `--`.
  - Uses `Process::ResetSignals`, `CloseAllFds`, `BecomeSubreaper`, `SetDeathSignal`, `SpawnProcess`, `WaitForAllChildren`, `KillAllChildren`.
  - Signal handler flips static `s_bRun` and terminates descendants on termination signals.
- **Dependencies:** Local process/log utilities (`../Utils/Process.h`, `../log.hpp`), POSIX process/signal APIs.
- **Integration role:** Reliability wrapper around Gamescope-launched process trees to avoid orphaned children and support supervised restart.
- **Risks:**
  - Signal handler does substantial non-trivial work (logging/process helpers), which is risky in async-signal context.
  - Respawn loop has no backoff; crash loops can thrash resources.
  - `assert(nPrimaryChild != 0)` can abort in edge/failure modes.
- **Study notes:** Audit `Process::*` implementations for async-signal safety assumptions and PID-namespace behavior noted in comments.

---

### FILE: `sources/gaming/gamescope/src/Apps/gamescopestream.cpp`
- **Purpose:** PipeWire input stream viewer that imports DMA-BUF frames into a Wayland surface (with libdecor), including format/modifier negotiation geared to Gamescope capture paths.
- **Important symbols/config:**
  - Central state: `struct data` (Wayland, PipeWire, format/modifiers, appid/target path).
  - `build_format`/`build_formats` advertise raw video formats and DRM modifiers; optional `SPA_FORMAT_VIDEO_gamescope_focus_appid`.
  - `on_stream_param_changed` parses negotiated format and updates buffer params.
  - `on_process` dequeues latest `pw_buffer`, creates `zwp_linux_dmabuf` buffer, attaches to surface, and requeues on `wl_buffer.release`.
  - CLI args: `argv[1]=appid` (optional), `argv[2]=target object path` (default `"gamescope"`).
- **Dependencies:** PipeWire/SPA, Wayland, linux-dmabuf protocol, libdecor, DRM fourcc, local `pipewire_gamescope.hpp` and logging.
- **Integration role:** Standalone capture/display test harness bridging PipeWire frames into a decorated Wayland window, useful for protocol/format debugging.
- **Risks:**
  - Cleanup is incomplete (`// TODO: cleanup wayland`), so object lifetime leaks are likely.
  - `assert(pImportedBuffer)` hard-aborts on import failure.
  - Event polling uses zero-timeout path; potential busy behavior.
  - Format handling is narrow and assumes 4-byte stride math in buffer sizing path.
- **Study notes:** Verify negotiated format set versus `spa_format_to_drm`/stride logic; audit DMA-BUF params object lifecycle and modifier handling for correctness across compositors/drivers.

