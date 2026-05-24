# Research: sources/graphics/mesa/src/x11/x11_display.h

Source group: `group-021849-719da47eff58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/x11/meson.build`
- **Purpose:** Defines the `loader_x11` static library build unit for Mesa’s X11-side loader helpers.
- **Important symbols/configuration:**
  - `inc_loader_x11 = include_directories('.')`
  - `loader_x11_files` always includes `x11_display.c`.
  - `x11_dri3.c` is added only when `with_dri_platform` is `drm` or `pseudo-drm`.
  - `gnu_symbol_visibility : 'hidden'` keeps symbols private by default.
  - `build_by_default : false` indicates this library is consumed by other targets, not built standalone by default.
- **Dependencies:** `idep_mesautil`, `libdrm`, XCB DRI3/Present/Sync/XFixes, `xshmfence`, `X11`.
- **Integration role:** Build-time composition point that gates DRI3-related runtime support based on Mesa platform config.
- **Risks:** Mismatch between `with_dri_platform` and downstream expectations can silently remove DRI3 code paths.
- **Study notes:** Track where `libloader_x11` is linked to understand which frontends/drivers consume these helpers.

---

### `sources/graphics/mesa/src/x11/x11_display.c`
- **Purpose:** Runtime capability checks for X11/Xlib thread safety and XCB MIT-SHM usability.
- **Important symbols/configuration:**
  - `x11_xlib_display_is_thread_safe(Display *dpy)`: checks `dpy->lock_fns` (from `Xlibint.h`) to infer whether `XInitThreads()` behavior is active; one-time warning via static `warned`.
  - `x11_xcb_display_supports_xshm(xcb_connection_t *con)` (under `HAVE_SYS_SHM_H`): validates MIT-SHM extension presence, local-vs-remote client behavior, then actual shm allocation/attach capability.
  - Uses `mesa_logd` for diagnostic logging.
- **Dependencies:** Xlib internals (`Xlibint.h`), XCB core + SHM, SysV SHM (`shmget`, `shmat`, `shmdt`, `shmctl`), errno/strerror paths.
- **Integration role:** Defensive probe layer so higher-level rendering paths can decide whether to use threaded Xlib access and XSHM fast paths.
- **Risks:**
  - Relies on Xlib internal field (`lock_fns`), which is ABI-sensitive.
  - SHM probe performs real shared memory operations; container/policy environments may fail despite extension presence.
  - One-time warning is process-global and not synchronized.
- **Study notes:** This file is capability validation, not policy; callers likely cache these booleans and branch to safer fallbacks.

---

### `sources/graphics/mesa/src/x11/x11_display.h`
- **Purpose:** Public header for X11 display capability helpers.
- **Important symbols/configuration:**
  - Include guard `_UTIL_X11_H`.
  - `extern "C"` compatibility for C++ users.
  - Declares:
    - `x11_xlib_display_is_thread_safe(Display *dpy)`
    - `x11_xcb_display_supports_xshm(xcb_connection_t *con)` only if `HAVE_SYS_SHM_H`.
- **Dependencies:** `X11/Xlib.h`; `xcb/xcb.h` only when SHM support macro is enabled.
- **Integration role:** Stable interface boundary between callers and `x11_display.c`.
- **Risks:** Compile-time feature macro (`HAVE_SYS_SHM_H`) changes API surface; callers must guard usage consistently.
- **Study notes:** Header suggests these helpers are meant to be broadly reusable across Mesa components that touch X11/XCB.

---

### `sources/graphics/mesa/src/x11/x11_dri3.c`
- **Purpose:** DRI3/XPresent utility functions for opening DRM FDs via X server and checking multibuffer protocol support.
- **Important symbols/configuration:**
  - `x11_dri3_open(...)`:
    - Verifies DRI3 extension presence.
    - Calls `xcb_dri3_open`, expects exactly one FD (`reply->nfd == 1`).
    - Sets `FD_CLOEXEC`.
    - Queries XFixes version and rejects if `< 2`.
  - Version macros:
    - `DRI3_SUPPORTED_MAJOR/PRESENT_SUPPORTED_MAJOR = 1`.
    - Minor versions depend on `HAVE_X11_DRM` (`2` when enabled, else `0`).
  - `x11_dri3_has_multibuffer(...)`:
    - Verifies DRI3 + Present extension presence.
    - Queries negotiated versions and returns true only for `>= 1.2` on both.
- **Dependencies:** XCB core, DRI3, Present, XFixes; POSIX FD ops (`fcntl`, `close`).
- **Integration role:** Core handshake/probing logic used by X11 paths that need DRI3 buffer passing and multibuffer/present features.
- **Risks:**
  - Assumes server returns one FD; nonstandard replies are hard-fail.
  - Error handling depends on reply-null checks; behavior tied to X server/protocol edge cases.
  - Compile-time `HAVE_X11_DRM` changes version negotiation behavior.
- **Study notes:** Distinguish “extension exists” vs “usable version negotiated”; this file enforces both.

---

### `sources/graphics/mesa/src/x11/x11_dri3.h`
- **Purpose:** Header for DRI3 helper APIs.
- **Important symbols/configuration:**
  - Include guard `LOADER_X11_H`.
  - Declares:
    - `int x11_dri3_open(xcb_connection_t *conn, xcb_window_t root, uint32_t provider);`
    - `bool x11_dri3_has_multibuffer(xcb_connection_t *c);`
- **Dependencies:** `xcb/xcb.h`, `inttypes.h`, `stdbool.h`.
- **Integration role:** Small ABI surface for DRI3 capability and FD acquisition helpers.
- **Risks:** None obvious in header alone; semantics (e.g., returned FD ownership/lifetime) must be respected by callers.
- **Study notes:** Pair with call sites to confirm FD close ownership and fallback behavior when `-1`/`false` is returned.

