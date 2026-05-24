# Research: sources/gaming/wine/server/wineserver.fr.UTF-8.man.in

Source group: `group-020485-e139586fe121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/server/window.c`

- **Purpose:** Core wineserver implementation of Win32 window object lifecycle, tree/Z-order management, visibility/region computation, repaint invalidation, DPI/mirroring coordinate transforms, and RPC handlers (`DECL_HANDLER(...)`) for user32/win32u-facing window operations.
- **Important symbols/config:**
  - `struct window` is the central state holder (parent/owner/thread/desktop/class, rects, regions, styles, text, props, extra bytes, shared shm block).
  - Paint state flags: `PAINT_*` split into client-set flags (`SET_WINPOS_*` mapped) and server-internal flags (`PAINT_INTERNAL`, `PAINT_ERASE`, etc.).
  - Z-order sentinels: `WINPTR_TOP/BOTTOM/TOPMOST/NOTOPMOST`.
  - Property system: `struct property`, `PROP_TYPE_*`, atom-table-backed string props.
- **Dependencies:** Heavy coupling to server object model and user subsystem (`object.h`, `request.h`, `thread.h`, `process.h`, `user.h`), region/math helpers, atom tables, shared-memory writes (`SHARED_WRITE_BEGIN/END`), monitor/winstation data, queue/input attachment.
- **Integration role:** Acts as the server-side authority for many Win32 semantics (`SetWindowPos`, visibility, update regions, window text/properties, desktop shell window bookkeeping). It bridges client requests to persistent server state and inter-thread side effects (queue paint counts, input thread attachment, posted notifications).
- **Risks/hotspots:**
  - Very stateful and mutation-heavy; small ordering changes can break repaint/visibility invariants.
  - Region math + coordinate space switches (client/window/parent/screen + DPI + RTL mirroring) are error-prone.
  - Intentional tolerance of OOM after state commits (`clear_error()` paths) can hide partial-failure behavior.
  - `free_window_handle()` runs two similar child-destruction passes; behavior is subtle and worth regression scrutiny.
  - Cross-thread parenting/teardown and orphan windows can produce hard-to-reason races.
- **Study notes:** Trace these paths first: `set_window_pos()` -> `expose_window()` -> `redraw_window()`; `get_visible_region()`; `get_update_region()` validation flow; `create_window()/free_window_handle()` lifecycle; monitor DPI helpers (`get_monitor_from_rect`, `map_dpi_*`).

---

### `sources/gaming/wine/server/wineserver.de.UTF-8.man.in`

- **Purpose:** German localized man page for `wineserver` CLI behavior and environment.
- **Important symbols/config:** Documents options `-d/-f/-h/-k/-p/-v/-w` and `WINEPREFIX`; explains default persistence (`3s`) and kill behavior (`SIGINT` then `SIGKILL`).
- **Dependencies:** Tied to troff man macros (`.TH/.SH/.TP/.UR`) and must stay semantically aligned with canonical English man page.
- **Integration role:** User-facing operational docs for running/debugging server in German locales; not runtime code.
- **Risks:** Localization drift vs English source can mislead users (especially signal behavior, defaults, and environment semantics).
- **Study notes:** Compare option semantics and examples against `wineserver.man.in` during updates; keep terminology consistent with Wine docs.

---

### `sources/gaming/wine/server/wineserver.fr.UTF-8.man.in`

- **Purpose:** French localized man page for `wineserver`.
- **Important symbols/config:** Same documented option set and `WINEPREFIX` behavior; includes bug-report/support links and persistence/kill details.
- **Dependencies:** troff/man formatting and parity with English source text.
- **Integration role:** French user/operator documentation for CLI management and troubleshooting.
- **Risks:** Translation drift and small wording differences may alter perceived behavior (notably `--persistent`, `--kill`, and environment sharing semantics).
- **Study notes:** Validate synchronization with upstream English whenever CLI options or defaults change.

---

### `sources/gaming/wine/server/wineserver.man.in`

- **Purpose:** Canonical English man page for `wineserver`.
- **Important symbols/config:** Definitive CLI contract (`--debug`, `--persistent`, `--kill`, etc.), `WINEPREFIX` isolation model, default data/socket locations (`~/.wine`, `/tmp/.wine-uid`).
- **Dependencies:** Generated/installed as manpage from `.man.in`; references `wine(1)` and WineHQ resources.
- **Integration role:** Primary user/admin reference for server lifecycle and invocation semantics, used as baseline for localized docs.
- **Risks:** If this doc diverges from implementation, operational expectations (shutdown semantics, persistence timing, debug behavior) can be wrong.
- **Study notes:** Treat as source-of-truth for localization diffs; check alongside request-handler behavior in wineserver code when auditing CLI semantics.

---

### `sources/gaming/wine/server/winstation.c`

- **Purpose:** Server-side management of window stations/desktops: creation/open/close, naming, access checks, process/thread attachment, input desktop switching, monitor metadata propagation, and enumeration.
- **Important symbols/config:**
  - Object types/ACL maps: `winstation_type`, `desktop_type`, `DESKTOP_ALL_ACCESS`.
  - Core lifecycle: `create_winstation()`, `create_desktop()`, `desktop_destroy()`, `winstation_destroy()`.
  - Input routing: `set_input_desktop()` toggles rawinput process connectivity.
  - Desktop usage tracking/timeouts: `users`, `close_timeout`, `close_desktop_timeout()`.
  - Monitor serial propagation: `set_winstation_monitors()` updates `desktop->shared->monitor_serial`.
- **Dependencies:** Server object/handle/security subsystems (`object.h`, `handle.h`, `security.h`), process/thread/user/window integration (`free_window_handle`, `post_desktop_message`, rawinput hooks), shared-memory desktop struct.
- **Integration role:** Provides the namespace and security/container model that `window.c` relies on (desktop ownership, top/msg windows, monitor topology, input desktop context).
- **Risks/hotspots:**
  - Multiple inheritance/fallback paths in `connect_process_winstation()` are subtle and easy to regress.
  - Access-right checks have explicit `FIXME` notes in some handlers.
  - Desktop close timeout logic depends on `users` and top-window owner thread counts; edge cases in process/thread teardown are sensitive.
  - Input desktop switches have broad side effects on rawinput registration for all threads/processes.
- **Study notes:** Follow handle ownership transitions (`process->winstation`, `process/thread->desktop`), then verify invariants around `add_desktop_thread/remove_desktop_thread`, and finally monitor update path (`monitor_serial`) because it impacts DPI/monitor behavior consumed by window code.

