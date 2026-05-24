# Research: sources/desktop/mutter/src/core/meta-inhibit-shortcuts-dialog-default-private.h

Source group: `group-011644-0c7354e85c90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/core/meta-close-dialog.c`
- Purpose: Defines `MetaCloseDialog` interface behavior for showing/hiding/focusing close dialogs and emitting a `response`.
- Important symbols/config: `response` signal, construct-only `window` property, `quark_visible` qdata flag, helpers `meta_close_dialog_show/hide/response/is_visible/focus`.
- Dependencies/integration: Integrates with `MetaWindow`, enum type `META_TYPE_CLOSE_DIALOG_RESPONSE`, and concrete dialog implementations via interface vfuncs.
- Risks/study notes: Visibility state is tracked via qdata, not queried from UI backend; incorrect implementation of `show/hide` can desync actual UI vs `is_visible()`.

## `sources/desktop/mutter/src/core/meta-context-main.c`
- Purpose: Main concrete `MetaContext` implementation that parses CLI/runtime options, chooses backend mode, sets up session manager/devkit/virtual monitors.
- Important symbols/config: `MetaContextMainOptions`; options like `--wayland`, `--no-x11`, `--display-server`, `--headless`, `--virtual-monitor`, `--devkit`, `--unsafe-mode`, `--profile`, `--debug-control`; vfunc overrides (`configure`, `setup`, `create_backend`, etc.).
- Dependencies/integration: Uses native backend (`MetaBackendNative`) when enabled, logind (`sd_pid_get_user_unit`) for X11 policy, monitor manager for persistent virtual monitors, optional devkit (`MetaMdk`), and `MetaSessionManager`.
- Risks/study notes: Option compatibility is partially validated (`display-server` vs headless/devkit); some behavior is compile-flag gated, so runtime capability differs by build. Finalize persists session state only in native backend block.

## `sources/desktop/mutter/src/core/meta-context-main.h`
- Purpose: Declares final type `MetaContextMain`.
- Important symbols/config: `META_TYPE_CONTEXT_MAIN`, `G_DECLARE_FINAL_TYPE(...)`.
- Dependencies/integration: Extends internal `MetaContext` from `meta-context-private.h`.
- Risks/study notes: Thin declaration; behavior is entirely in `.c`.

## `sources/desktop/mutter/src/core/meta-context-private.h`
- Purpose: Internal class contract for `MetaContext` lifecycle and services.
- Important symbols/config: `MetaContextClass` vfuncs (`configure`, `get_x11_display_policy`, `setup`, `create_backend`, `notify_ready`, `get_session_manager`), unsafe-mode APIs, profiler APIs (conditional), service channel/session manager accessors.
- Dependencies/integration: Bridges core context with backend, Wayland types, debug control, service channel, session management.
- Risks/study notes: This is the extension surface for context subclasses; lifecycle/state assumptions must match `meta-context.c`.

## `sources/desktop/mutter/src/core/meta-context.c`
- Purpose: Core lifecycle state machine for compositor context (configure → setup → start → run → terminate), plugin loading, backend/display creation, shutdown and resource management.
- Important symbols/config: `MetaContextState`; properties `name`, `nick`, `unsafe-mode`; signals `started`, `prepare-shutdown`; plugin setters; RLIMIT_NOFILE helpers; `meta_context_*` orchestration APIs.
- Dependencies/integration: Hooks to plugin manager, backend creation (via subclass), Wayland compositor, display, service channel, debug control, optional profiler/introspection.
- Risks/study notes: Strong state sequencing required; many APIs warn/fail if called out of phase. `derive_nick()` sanitizes names. Termination error propagation path is explicit in `run_main_loop`.

## `sources/desktop/mutter/src/core/meta-debug-control-private.h`
- Purpose: Internal query API for debug-control toggles.
- Important symbols/config: getters for forced HDR/linear blending, session management protocol, HW cursor inhibition, and a11y manager access-control bypass.
- Dependencies/integration: Extends public `MetaDebugControl`.
- Risks/study notes: All flags are read from `MetaDebugControl` DBus state initialized from env vars.

## `sources/desktop/mutter/src/core/meta-debug-control.c`
- Purpose: Implements `MetaDebugControl` DBus skeleton object and export control.
- Important symbols/config: DBus name/path `org.gnome.Mutter.DebugControl` `/org/gnome/Mutter/DebugControl`; properties `context`, `exported`; env var toggles (`MUTTER_DEBUG_FORCE_HDR`, etc.).
- Dependencies/integration: Used by `MetaContext` (created during configure) and optionally exported when `--debug-control` is enabled.
- Risks/study notes: Export is opt-in; not exported by default. `context` is a non-owning pointer set at construction. Environment variables set initial state only.

## `sources/desktop/mutter/src/core/meta-external-constraint.c`
- Purpose: Declares `MetaExternalConstraint` interface and dispatch wrapper for window geometry constraints.
- Important symbols/config: `meta_external_constraint_constrain()` validates args and calls iface `constrain` vfunc.
- Dependencies/integration: Consumes `MetaWindow` and `MetaExternalConstraintInfo`.
- Risks/study notes: Default fallback returns `TRUE` even when no vfunc exists; callers should interpret `TRUE` as “fully constrained” per docs.

## `sources/desktop/mutter/src/core/meta-fraction.c`
- Purpose: Converts `double` to simplified rational (`MetaFraction`) using continued fractions.
- Important symbols/config: constants `MAX_TERMS`, `MIN_DIVISOR`, `MAX_ERROR`; `greatest_common_divisor`; overflow handling.
- Dependencies/integration: Math utility used where stable integer ratios are needed.
- Risks/study notes: Bounded precision and term count; large/ill-conditioned inputs may clamp or approximate.

## `sources/desktop/mutter/src/core/meta-fraction.h`
- Purpose: Declares `MetaFraction` struct and conversion API.
- Important symbols/config: `MetaFraction { int num, denom; }`, `meta_fraction_from_double()`.
- Dependencies/integration: Exported for tests via `META_EXPORT_TEST`.
- Risks/study notes: Integer numerator/denominator means precision/overflow tradeoffs vs arbitrary-precision rationals.

## `sources/desktop/mutter/src/core/meta-inhibit-shortcuts-dialog-default-private.h`
- Purpose: Declares default fallback implementation type for inhibit-shortcuts dialog.
- Important symbols/config: final type `MetaInhibitShortcutsDialogDefault`, constructor `meta_inhibit_shortcuts_dialog_default_new(window)`.
- Dependencies/integration: Depends on plugin/window interfaces.
- Risks/study notes: Intended as fallback; real UX should come from compositor/plugin-specific implementation.

## `sources/desktop/mutter/src/core/meta-inhibit-shortcuts-dialog-default.c`
- Purpose: Fallback implementation of `MetaInhibitShortcutsDialog` that auto-allows shortcut inhibition.
- Important symbols/config: `show` emits warning then responds `ALLOW`; `hide` no-op; overrides `window` interface property.
- Dependencies/integration: Implements `META_TYPE_INHIBIT_SHORTCUTS_DIALOG`.
- Risks/study notes: Security/UX tradeoff: if no custom dialog exists, behavior permits request automatically.

## `sources/desktop/mutter/src/core/meta-inhibit-shortcuts-dialog.c`
- Purpose: Defines `MetaInhibitShortcutsDialog` interface and response signal API.
- Important symbols/config: construct-only `window` property; `response` signal with enum payload; wrapper funcs `show/hide/response`.
- Dependencies/integration: Used by shortcut-inhibition flow with pluggable implementations.
- Risks/study notes: No built-in visibility state; behavior depends entirely on implementation vfuncs.

## `sources/desktop/mutter/src/core/meta-launch-context.c`
- Purpose: Custom `GAppLaunchContext` for startup notification and environment propagation in Mutter sessions.
- Important symbols/config: properties `display`, `workspace`, `timestamp`; override `get_startup_notify_id()` and `launch_failed()`.
- Dependencies/integration: Integrates X11 startup notification (`libsn`) when Xwayland is available; otherwise creates Mutter `MetaStartupSequence` for Wayland clients.
- Risks/study notes: Dual path (X11 vs Wayland fallback) must keep startup sequence lifecycle coherent; workspace index can be `-1`.

## `sources/desktop/mutter/src/core/meta-mdk.c`
- Purpose: Implements Mutter DevKit helper object: DBus API export + optional viewer subprocess launch tied to remote-desktop/screencast readiness.
- Important symbols/config: DBus service `org.gnome.Mutter.Devkit`; exports env (`WAYLAND_DISPLAY`, optional X11 vars); `META_MDK_FLAG_LAUNCH_VIEWER`.
- Dependencies/integration: Hooks context `started` signal, Wayland compositor/Xwayland, remote desktop/screencast backends, subprocess launcher.
- Risks/study notes: If devkit subprocess exits, context is terminated. Viewer launch depends on both remote-desktop and screencast being enabled.

## `sources/desktop/mutter/src/core/meta-mdk.h`
- Purpose: Declares `MetaMdk` API.
- Important symbols/config: `MetaMdkFlag` enum (`NONE`, `LAUNCH_VIEWER`), `meta_mdk_new()`, `meta_mdk_get_context()`.
- Dependencies/integration: Consumed by `MetaContextMain` when `--devkit` is used.
- Risks/study notes: Minimal API; lifecycle responsibility is in owning context.

## `sources/desktop/mutter/src/core/meta-pad-action-mapper.c`
- Purpose: Handles tablet pad button/ring/strip/dial events and maps them to configured actions/keybindings.
- Important symbols/config: Per-pad `PadMappingInfo` with `group_modes`; settings paths under `org.gnome.desktop.peripherals.tablet.pad-button`; action handlers for `SWITCH_MONITOR`, `HELP`, `KEYBINDING`.
- Dependencies/integration: Subclass of `MetaTabletActionMapper`; uses Clutter pad events, GSettings, display notifications, optional libwacom metadata.
- Risks/study notes: Direction detection uses previous value history and wraparound logic; mislabeled mode/group assumptions can mis-map controls.

## `sources/desktop/mutter/src/core/meta-pad-action-mapper.h`
- Purpose: Public API for pad action mapper.
- Important symbols/config: constructor, `is_button_grabbed`, `get_button_label`, `get_feature_label`.
- Dependencies/integration: Used by UI/OSD and input handling pipeline.
- Risks/study notes: Label APIs return allocated strings; caller ownership matters.

## `sources/desktop/mutter/src/core/meta-private-enums.h`
- Purpose: Internal enums shared across core internals.
- Important symbols/config: `MetaX11DisplayPolicy` and `MetaQueueType`.
- Dependencies/integration: `MetaContextMain` uses X11 policy enum.
- Risks/study notes: Internal-only semantics; external ABI assumptions should avoid these.

## `sources/desktop/mutter/src/core/meta-profiler.c`
- Purpose: Implements Sysprof-compatible DBus profiler endpoint and COGL tracing control.
- Important symbols/config: DBus path `/org/gnome/Sysprof3/Profiler`; `start/stop` handlers; persistent mode via trace file; thread registration tracking.
- Dependencies/integration: Integrates with COGL tracing, session bus, generated DBus skeleton.
- Risks/study notes: Persistent mode cannot be stopped via DBus stop; thread tracing state must be kept in sync with register/unregister.

## `sources/desktop/mutter/src/core/meta-profiler.h`
- Purpose: Declares `MetaProfiler` type and thread registration APIs.
- Important symbols/config: `meta_profiler_new(trace_file)`, `register_thread`, `unregister_thread`.
- Dependencies/integration: Used by `MetaContext` under `HAVE_PROFILER`.
- Risks/study notes: API assumes valid `GMainContext` lifetimes during registration.

## `sources/desktop/mutter/src/core/meta-sealed-fd.c`
- Purpose: Wraps a memfd-like file descriptor and enforces sealing guarantees for safe immutable shared data.
- Important symbols/config: required seals `F_SEAL_GROW|F_SEAL_WRITE|F_SEAL_SHRINK`; constructors from raw memfd or DBus handle; `dup_fd`, `get_bytes`.
- Dependencies/integration: Uses `fcntl` seal API, `GUnixFDList`, mapped-file APIs.
- Risks/study notes: If `F_SEAL_SEAL` is already set without required seals, returns EPERM. Caller must provide suitable memfd-compatible fd.

## `sources/desktop/mutter/src/core/meta-sealed-fd.h`
- Purpose: Public declaration for `MetaSealedFd`.
- Important symbols/config: constructors, `get_fd`, `dup_fd`, `get_bytes`.
- Dependencies/integration: Enables fd transfer workflows with sealing.
- Risks/study notes: `get_fd` returns owned internal fd (no transfer); use `dup_fd` for independent lifetime.

## `sources/desktop/mutter/src/core/meta-selection-private.h`
- Purpose: Internal helpers for selection subsystem.
- Important symbols/config: `meta_selection_get_current_owner()`, `meta_selection_get_display()`.
- Dependencies/integration: Used by internals needing owner/display without public API expansion.
- Risks/study notes: Ownership returned is internal pointer; not a new ref.

## `sources/desktop/mutter/src/core/meta-selection-source-memory.c`
- Purpose: `MetaSelectionSource` implementation backed by in-memory anonymous file content.
- Important symbols/config: stores single `mimetype` and `MtkAnonymousFile`; async read opens mapped fd and returns custom `MetaUnixInputStream` that closes fd via `mtk_anonymous_file_close_fd`.
- Dependencies/integration: Uses MTK anonymous file utility and GLib async I/O.
- Risks/study notes: Single-mimetype source only. Read fails on mismatched mimetype. Correct fd-close path is customized via subclassed stream.

## `sources/desktop/mutter/src/core/meta-selection-source-remote.c`
- Purpose: `MetaSelectionSource` implementation that proxies reads to remote clipboard session transfer.
- Important symbols/config: async read delegates to `meta_clipboard_session_request_transfer`; completion/cancel helpers resolve `GTask`.
- Dependencies/integration: Tightly coupled to `MetaClipboardSession`.
- Risks/study notes: MIME list is copied on query; transfer lifecycle depends on remote callbacks invoking complete/cancel.

## `sources/desktop/mutter/src/core/meta-selection-source-remote.h`
- Purpose: Declares remote selection source type and transfer completion helpers.
- Important symbols/config: constructor + `complete_transfer/cancel_transfer`.
- Dependencies/integration: Consumed by clipboard/session backend paths.
- Risks/study notes: Helper APIs expect valid `GTask` created by read path.

## `sources/desktop/mutter/src/core/meta-selection-source.c`
- Purpose: Base abstract selection-source object with activation state and polymorphic async read/mimetype API.
- Important symbols/config: signals `activated`/`deactivated`; private `active` bit; wrapper methods for subclass vfuncs.
- Dependencies/integration: Parent for memory/remote selection source implementations.
- Risks/study notes: `read_finish` validates `GTask`; subclasses must provide vfuncs consistently.

## `sources/desktop/mutter/src/core/meta-selection.c`
- Purpose: Selection manager for ownership and data transfer across selection types.
- Important symbols/config: per-type owner array; `owner-changed` signal; transfer pipeline with timeout (15s), cancellable chaining, splice/byte-limited copying.
- Dependencies/integration: Works with `MetaSelectionSource` implementations, `MetaDisplay`.
- Risks/study notes: `meta_selection_set_owner()` assumes non-NULL `owner` (emits activated unconditionally). Transfers cancel on timeout/external cancel and propagate async errors.

## `sources/desktop/mutter/src/core/meta-service-channel.c`
- Purpose: DBus service channel that creates authenticated Wayland client connections for portals/services.
- Important symbols/config: DBus service/path `org.gnome.Mutter.ServiceChannel` `/org/gnome/Mutter/ServiceChannel`; methods `open_wayland_service_connection` and `open_wayland_connection`; service client registry keyed by `MetaServiceClientType`.
- Dependencies/integration: Uses MTK PIDFD identity check, Wayland client factory, FD passing via `GUnixFDList`, optional client options (`window-tag`).
- Risks/study notes: Security-critical identity path depends on PIDFD lookup success. Invalid service type rejected. Tracks service clients and removes on Wayland client destruction.

## `sources/desktop/mutter/src/core/meta-service-channel.h`
- Purpose: Declares service-channel type and service-client enum/API.
- Important symbols/config: `MetaServiceClientType` enum, constructor, test-exported `get_service_client`.
- Dependencies/integration: Used by context and consumers needing portal client handles.
- Risks/study notes: Enum extension must stay synced with validation logic in `.c`.

## `sources/desktop/mutter/src/core/meta-session-manager.c`
- Purpose: Persistent session-state store/loader over GVDB, with async/sync save and per-session object cache.
- Important symbols/config: construct-only `name`/`fd`; session file `${XDG_DATA_HOME}/${name}/session.gvdb`; `sessions` cache, `deleted_sessions` set, `session-instantiated` signal; snapshot+merge save logic.
- Dependencies/integration: Uses GVDB builder/reader, mapped files, `MetaSessionState` polymorphism.
- Risks/study notes: Merge preserves old sessions unless overwritten/deleted. Parsing errors reset session state to pristine object. Mutex guards save/snapshot operations.

## `sources/desktop/mutter/src/core/meta-session-manager.h`
- Purpose: Public API for session manager.
- Important symbols/config: create/new-for-fd, get fd, existence check, get/delete session, async/sync save.
- Dependencies/integration: Clients provide `MetaSessionState` subclass types.
- Risks/study notes: `get_session()` requires `type` to derive from `META_TYPE_SESSION_STATE`.

## `sources/desktop/mutter/src/core/meta-session-state.c`
- Purpose: Abstract base class for serializable/restorable session state objects.
- Important symbols/config: construct-only `name`; vfunc dispatch for `serialize`, `parse`, `save_window`, `restore_window`, `remove_window`.
- Dependencies/integration: Used by `MetaSessionManager`.
- Risks/study notes: Base methods assume subclass implements vfuncs; no defensive fallback behavior.

## `sources/desktop/mutter/src/core/meta-session-state.h`
- Purpose: Declares derivable `MetaSessionState` API and class contract.
- Important symbols/config: class vfunc signatures for GVDB serialization and per-window save/restore/remove.
- Dependencies/integration: Connects session manager persistence with window-level session behavior.
- Risks/study notes: Serialization format/versioning concerns are delegated to subclasses.

## `sources/desktop/mutter/src/core/meta-sound-player.c`
- Purpose: Optional sound playback wrapper around libcanberra with async queueing and settings-driven behavior.
- Important symbols/config: compile-gated by `HAVE_SOUND_PLAYER`; keys `org.gnome.desktop.sound` (`event-sounds`, `theme-name`); cache allow-list for certain theme events.
- Dependencies/integration: Uses `ca_context`, `ca_proplist`, thread pool, `GCancellable`.
- Risks/study notes: When sound support is disabled, public APIs become no-ops. Cancellation semantics depend on libcanberra callback behavior.

## `sources/desktop/mutter/src/core/meta-tablet-action-mapper.c`
- Purpose: Base tablet action mapper handling device tracking, monitor cycling, and keybinding emulation for tablet input devices.
- Important symbols/config: construct-only `monitor-manager` property; signals `device-added`, `device-removed`, `input-event`; per-device GSettings lookup under tablet schema; virtual keyboard emission for accelerators.
- Dependencies/integration: Integrates Clutter seat/devices, monitor manager, display notifications, input settings parsing.
- Risks/study notes: EDID `output` setting expects 3 strings (vendor/product/serial); invalid values warn. Virtual key emulation correctness depends on parsed accelerator/modifier ordering.

## `sources/desktop/mutter/src/core/meta-tablet-action-mapper.h`
- Purpose: Declares derivable mapper type and overridable class hooks.
- Important symbols/config: class methods `get_display`, `emulate_keybinding`, `cycle_tablet_output`; event entrypoint `handle_event`.
- Dependencies/integration: Base for pad/tool mappers.
- Risks/study notes: Subclasses rely on emitted base signals for their event handling model.

## `sources/desktop/mutter/src/core/meta-tool-action-mapper.c`
- Purpose: Subclass that maps stylus tool button events to configured actions.
- Important symbols/config: handles `CLUTTER_BUTTON_PRESS/RELEASE`; maps evdev tool button codes; supports `SWITCH_MONITOR` and `KEYBINDING` custom actions.
- Dependencies/integration: Uses `MetaInputSettings` from backend and base `MetaTabletActionMapper` hooks.
- Risks/study notes: Default/middle/right/back/forward are intentionally left for normal button processing (returns propagate).

## `sources/desktop/mutter/src/core/meta-tool-action-mapper.h`
- Purpose: Declares `MetaToolActionMapper` type and constructor.
- Important symbols/config: `meta_tool_action_mapper_new(MetaBackend*)`.
- Dependencies/integration: Requires backend to access monitor manager/input settings.
- Risks/study notes: Thin wrapper; behavior lives in `.c`.

## `sources/desktop/mutter/src/core/meta-window-config-private.h`
- Purpose: Internal API for mutable window configuration objects, including maximization/tile metadata.
- Important symbols/config: `MetaTileMode` enum; constructors/cloning; getters/setters for tile monitor/fraction/match; predicates (`is_floating`, `is_equivalent`, etc.).
- Dependencies/integration: Uses public `MetaWindowConfig` + `MetaWindow`.
- Risks/study notes: Internal-only header exposes many mutation points; callers must keep semantic consistency (fullscreen/maximize/tile flags).

## `sources/desktop/mutter/src/core/meta-window-config.c`
- Purpose: Implements `MetaWindowConfig` object representing top-level window geometry/state used across window management/session flows.
- Important symbols/config: fields for rect, fullscreen, maximize flags, tile mode/monitor/fraction/match, `is_initial`, `has_position`; properties `rect`, `is-fullscreen`; clone/equivalence helpers.
- Dependencies/integration: Uses `MtkRectangle`, references `MetaWindow` for tile pairing.
- Risks/study notes: `meta_window_config_new_from()` shallow-copies `tile_match` pointer (no ref semantics shown). `is_equivalent()` compares floating-point `tile_hfraction` with direct `==`.

