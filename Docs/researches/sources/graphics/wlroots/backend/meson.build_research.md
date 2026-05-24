# Research: sources/graphics/wlroots/backend/meson.build

Source group: `group-022270-b0eb9d213f1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/backend/backend.c`

**Purpose**
- Core backend orchestration layer for wlroots: initializes/destroys generic `wlr_backend`, auto-selects concrete backends, and provides common test/commit dispatch for output state changes.
- Builds a `multi` backend composition and chooses runtime backend strategy from env vars/session availability.

**Important symbols/configuration**
- Lifecycle:
  - `wlr_backend_init`, `wlr_backend_finish`, `wlr_backend_start`, `wlr_backend_destroy`
- Autocreate path:
  - `wlr_backend_autocreate(loop, session_ptr)`
  - `attempt_wl_backend`, `attempt_x11_backend`, `attempt_headless_backend`, `attempt_drm_backend`, `attempt_libinput_backend`
  - `attempt_backend_by_name` for `WLR_BACKENDS` parsing
- Session handling:
  - `session_create_and_wait` waits up to `WAIT_SESSION_TIMEOUT` (10s) for active session
- Multi-backend lifetime coupling:
  - `wlr_auto_backend_monitor` + listeners destroy `multi` when primary nested backend is destroyed
- Output transaction API:
  - `wlr_backend_test` and `wlr_backend_commit`
  - Fallbacks to per-output `wlr_output_test_state`/`wlr_output_commit_state`
  - Backend-impl path uses `output_prepare_commit` → backend `commit` → `output_apply_commit` → `output_send_commit_event`
- Env/config knobs used:
  - `WLR_BACKENDS`
  - `WLR_WL_OUTPUTS`, `WLR_X11_OUTPUTS`, `WLR_HEADLESS_OUTPUTS`
  - `WAYLAND_DISPLAY`, `WAYLAND_SOCKET`, `DISPLAY`
  - `WLR_DRM_DEVICES`
  - `WLR_LIBINPUT_NO_DEVICES`

**Dependencies**
- Wayland server event loop/signals (`wl_event_loop_dispatch`, `wl_signal_*`, listeners)
- wlroots backend modules: multi, wayland, headless, x11, drm, libinput, session (compile-time gated)
- Utility helpers: logging, env bool parsing, millisecond time
- Output internals (`types/wlr_output.h` commit helpers)

**Integration role**
- Central decision point connecting compositor startup context to concrete backend graph.
- Enforces a common backend interface while allowing backend-specific `impl` hooks (`start`, `destroy`, `get_drm_fd`, `test`, `commit`).
- Bridges session/GPU discovery with backend assembly for DRM multi-GPU scenarios.

**Risks / edge cases**
- `WLR_BACKENDS` parse is strict; unknown backend token aborts setup.
- Invalid `WLR_*_OUTPUTS` integer logs error and silently defaults to `1`.
- Session wait hard timeout (10s) can fail startup under delayed seat/session activation.
- In `attempt_drm_backend`, log uses `%zu` for `num_gpus` (`ssize_t`), potential type-format mismatch concern.
- Multi-backend destruction is listener-driven; correct ordering is critical to avoid leaks/use-after-free (appears handled by listener removal in monitor destroy).

**Study notes**
- Read this file as a runtime backend selection state machine:
  1. explicit `WLR_BACKENDS`
  2. nested Wayland
  3. X11
  4. DRM + optional libinput fallback behavior
- Track compile-time gates (`WLR_HAS_*`) separately from runtime env selection.
- Commit path is key for atomic-like multi-output behavior; compare with concrete backend `impl->commit` implementations next.

---

### `sources/graphics/wlroots/backend/meson.build`

**Purpose**
- Build-system entrypoint for backend subsystem; decides which backend subdirectories are compiled and whether session support is mandatory.

**Important symbols/configuration**
- `all_backends = ['drm', 'libinput', 'x11']`
- `backends = get_option('backends')` with `auto_features` interaction:
  - `auto + enabled` → all backends
  - `auto + disabled` → none
- Session requirement logic:
  - `session_required = 'drm' in backends or 'libinput' in backends or get_option('session').enabled()`
  - hard error if `session` explicitly disabled while DRM/libinput requested
- Always includes:
  - `subdir('multi')`, `subdir('wayland')`, `subdir('headless')`
- Conditionally includes:
  - `subdir('drm'/'libinput'/'x11')` per options
- Adds shared source:
  - `wlr_files += files('backend.c')`

**Dependencies**
- Meson options: `backends`, `auto_features`, `session`
- Backend submodule directories and `session` subdir are build-time dependencies

**Integration role**
- Compile-time policy layer that must align with runtime `#if WLR_HAS_*` behavior in `backend.c`.
- Prevents unsupported runtime paths by failing early at configure time for invalid session/backend combinations.

**Risks / edge cases**
- `auto_features` setting can silently reduce enabled backends to none when disabled with `backends=['auto']`.
- Mismatch risk between configured backends and operator runtime expectations (`WLR_BACKENDS` env may reference backend not built in).

**Study notes**
- Pair this file with generated config macros (`WLR_HAS_SESSION`, `WLR_HAS_*_BACKEND`) to understand which code paths in `backend.c` are active in a given build.
- Useful mapping exercise: Meson option matrix → resulting runtime backend availability/log messages.

