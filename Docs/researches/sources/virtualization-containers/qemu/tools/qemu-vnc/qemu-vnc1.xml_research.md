# Research: sources/virtualization-containers/qemu/tools/qemu-vnc/qemu-vnc1.xml

Source group: `group-037003-69dc392cec49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `audio.c`
- Purpose: Bridges `org.qemu.Display1.Audio` output stream events into QEMU audio-capture callbacks for the standalone VNC process.
- Important symbols/config: `CaptureVoiceOut`, global `capture_list`, `audio_out` (single tracked stream), `audio_listener_conn`, handlers `on_audio_out_*`, dummy backend via `audio_get_default_audio_be()`.
- Dependencies: GLib/GDBus async calls, `ui/dbus-display1` generated proxies/skeletons, QEMU audio capture APIs, `p2p_dbus_thread_new()` for peer D-Bus setup.
- Integration role: `audio_setup()` discovers `/Audio`, registers an out-listener over a socketpair FD, then exports local listener object and starts message processing.
- Risks: Only one stream is tracked; no resampling/format conversion (`audsettings_eq` strict match only); potential lifecycle leaks if listener setup partially fails; `on_audio_out_fini` logs/acks but does not reset `audio_out`.
- Study notes: Confirm where `audio_be_add_capture()` is called from VNC path, and whether multiple concurrent guest audio outputs are possible in upstream Display1.

## `chardev.c`
- Purpose: Exposes selected QEMU chardevs as VNC text consoles.
- Important symbols/config: `default_names` (`serial.0`, `hmp.0`), global `names` filter, `chardev_register()`, async completion `on_chardev_register_finished()`.
- Dependencies: D-Bus chardev proxy APIs, `qemu_socketpair`, `GUnixFDList`, `qapi_enum_parse` for `ChardevVCEncoding`, `qemu_vnc_text_console_new()`.
- Integration role: `chardev_setup()` scans object manager for `/Chardev_` objects, reads optional VC encoding interface, registers allowed devices.
- Risks: No retry if registration fails; name matching is exact string containment; fd handling relies on async callback path correctness.
- Study notes: Check how users supply `--vt-chardev` names and whether symbolic aliases exist.

## `clipboard.c`
- Purpose: Implements two-way clipboard sync between local QEMU clipboard subsystem and remote Display1 clipboard interface.
- Important symbols/config: `clipboard_proxy/skel`, `clipboard_peer`, `clipboard_serial`, per-selection `clipboard_request[]` with 5s timeout, MIME hardcoded to `text/plain;charset=utf-8`.
- Dependencies: QEMU clipboard core (`qemu_clipboard_*`), GDBus method handlers, async/sync clipboard calls to Display1.
- Integration role: `clipboard_setup()` exports local clipboard skeleton, registers peer notifier/request hooks, and registers with remote clipboard service.
- Risks: Text-only support; pending request per selection blocks concurrent requests; timeout cancellation returns generic failure; serial reset/register ordering could affect racey ownership transitions.
- Study notes: Validate serial conflict behavior (`qemu_clipboard_check_serial`) under rapid grab/release from both ends.

## `console.c`
- Purpose: Provides minimal `QemuTextConsole` implementation for standalone binary without full chardev backend.
- Important symbols/config: local `QemuTextConsole` struct with `QemuVT100`, I/O watch callback `text_console_io_cb`, flush handler `text_console_out_flush`, fixed text geometry constants from header.
- Dependencies: QEMU console internals (`console-priv.h`), VT100 emulator, pixman surface creation, GLib I/O channels.
- Integration role: `qemu_vnc_text_console_new()` creates console surface, initializes VT100, and wires fd read loop for terminal data.
- Risks: `write()` path treats any error as terminal but does not handle short writes robustly; fd-based channel assumes non-blocking behavior is acceptable; fixed text size may mismatch dynamic terminal expectations.
- Study notes: Compare against upstream `console-vc.c` behavior for resize and encoding edge cases.

## `dbus.c`
- Purpose: Implements `org.qemu.Vnc1` D-Bus management/monitoring API for the standalone VNC server.
- Important symbols/config: `VncDbusClient` list, `server_skeleton`, `obj_manager`, client lifecycle methods, D-Bus handlers (`SetPassword`, `ExpirePassword`, `ReloadCertificates`, `AddClient`), event bridge via overridden `qapi_event_emit()`.
- Dependencies: generated `qemu-vnc1` interfaces, VNC core APIs (`vnc_display_*`), QMP query (`qmp_query_vnc_servers`), QDict event payload parsing.
- Integration role: Publishes `/org/qemu/Vnc1/Server` and per-client objects, tracks connected clients, emits server/client signals, and receives control requests.
- Risks: Client identity keyed by `(host, service)` may collide for simultaneous/reused endpoints; `AddClient` does minimal validation beyond FD retrieval; event override is global and must stay link-order-safe.
- Study notes: Review whether host/service tuple uniqueness is guaranteed in VNC core; check thread/context assumptions for event emit calls.

## `display.c`
- Purpose: Receives display scanout/update/cursor events via Display1 listener interfaces and updates local QEMU graphic console surfaces.
- Important symbols/config: `ConsoleData` (console/keyboard/mouse proxies, listener conn, `read_only`), handlers `on_scanout`, `on_update`, `on_scanout_map`, `on_update_map`, `on_cursor_define`, `display_ui_info`.
- Dependencies: Display1 console/listener D-Bus APIs including Unix map extension, pixman, mmap, QEMU console surface APIs, p2p listener thread helper.
- Integration role: `console_setup()` creates proxies, graphic console, registers listener over socketpair, exports listener skeleton, then calls `input_setup()`.
- Risks: `scanout_map` uses `MAP_PRIVATE` read-only mapping and rejects `Update`; if producer behavior changes, update path assumptions may break; cleanup ownership of `ConsoleData`/server objects is implicit and worth auditing.
- Study notes: Trace lifetime of created listener object manager and `ConsoleData` to confirm no stale references on shutdown.

## `input.c`
- Purpose: Translates QEMU UI input paths into Display1 keyboard/mouse D-Bus calls and propagates keyboard LED/mouse mode notifications.
- Important symbols/config: LED handler queue (`qemu_add_led_event_handler`), mouse mode notifier list, queued motion state (`abs_*`, `rel_*`, pending flags), `mouse_target`.
- Dependencies: `ui/input.h` mappings (`qemu_input_map_qcode_to_qnum`), Display1 keyboard/mouse proxy calls, GLib property notify signals.
- Integration role: `input_setup()` binds D-Bus property changes to notifier mechanisms; key/button/motion APIs are used by VNC input handling code.
- Risks: Global queued motion state is not per-console and may interleave incorrectly if multiple consoles are active; no debounce/rate control; empty `qemu_input_event_send_key_delay()` stub may diverge from callers expecting delay semantics.
- Study notes: Confirm whether standalone mode ever routes input to more than one active console.

## `meson.build`
- Purpose: Build definition for `qemu-vnc` tool and generated D-Bus bindings.
- Important symbols/config: `custom_target` for `qemu-vnc1.xml` via `gdbus-codegen`; executable sources include module files plus `dbus_display1`/generated code; symlink creation for `qemu-bundle`.
- Dependencies: `vnca` source-set, QEMU libs (`io`, `crypto`, `qemuutil`, `gio`, `ui`), GLib codegen tool.
- Integration role: Ensures generated `qemu-vnc1.[ch]` is compiled in and runtime data lookup works from subdir build.
- Risks: Symlink step is best-effort (`check: false`), so missing bundle path may cause runtime asset lookup failures during development.
- Study notes: Verify install/runtime behavior outside build tree where symlink hack is absent.

## `qemu-vnc.c`
- Purpose: Main entrypoint for standalone VNC process; parses CLI, establishes D-Bus connection to QEMU Display1, configures VNC server/auth, and drives lifecycle.
- Important symbols/config: `QemuVncState`, option table (`--dbus-*`, `--wait`, `--vnc-addr`, TLS/SASL/password, VT controls), setup helpers (`setup_dbus_connection`, `setup_credentials`, `setup_vnc_opts`), owner watch callbacks.
- Dependencies: QEMU main loop, VNC subsystem, QOM object creation for TLS/secret, Display1 object manager client, clipboard/audio/chardev/console modules.
- Integration role: Orchestrator that starts display setup after bus owner appears, then initializes VNC display and optional subsystems; handles termination and cleanup.
- Risks: Asynchronous manager setup uses `g_assert_not_reached()` on some failures (hard abort); partial subsystem init failures can leave degraded state; owner vanish always terminates session.
- Study notes: Map startup sequence timing when `--wait` is used and when running peer-to-peer (`--dbus-p2p-fd`) to understand failure surfaces.

## `qemu-vnc.h`
- Purpose: Shared interface header for standalone tool modules.
- Important symbols/config: text console geometry constants; cross-module function declarations for setup and D-Bus/VNC bridging.
- Dependencies: pulls in GLib Unix FD list, QEMU D-Bus headers, console/types headers.
- Integration role: Contract surface linking display/input/audio/clipboard/chardev/dbus/utils modules.
- Risks: Minimal; correctness depends on declaration/definition drift.
- Study notes: Good index for module boundaries when onboarding.

## `qemu-vnc1.xml`
- Purpose: Source-of-truth D-Bus introspection for `org.qemu.Vnc1.Server` and `org.qemu.Vnc1.Client`.
- Important symbols/config: server properties (`Name`, `Auth`, `VencryptSubAuth`, `Clients`, `Listeners`), control methods (`SetPassword`, `ExpirePassword`, `ReloadCertificates`, `AddClient`), lifecycle signals (`ClientConnected`, `ClientInitialized`, `ClientDisconnected`, `Leaving`), client info and action signals (`ShutdownRequest`, `ResetRequest`).
- Dependencies: consumed by `gdbus-codegen`, implemented in `dbus.c`.
- Integration role: API contract for external management clients talking to standalone VNC process.
- Risks: Backward compatibility concerns if property shapes/types change; `Listeners` is loosely typed `aa{sv}`, requiring consumer-side key validation.
- Study notes: Compare this API with existing QEMU monitor/QMP capabilities to spot overlap/gaps.

## `stubs.c`
- Purpose: Provides link-time stubs so standalone binary can reuse VNC/UI code without full system/migration/monitor runtime.
- Important symbols/config: always-true `runstate_is_running`, `phase_check`; null-return stubs for qdev/monitor; empty `VMStateInfo` constants.
- Dependencies: symbols expected by linked QEMU components.
- Integration role: Prevents pulling conflicting objects (notably `qapi_event_emit`) and satisfies unresolved references.
- Risks: If code path unexpectedly relies on real behavior, stubs may hide bugs; monitor/migration operations are intentionally nonfunctional.
- Study notes: Track new upstream symbol dependencies to keep stub set complete.

## `trace-events`
- Purpose: Defines tracepoints for this tool’s runtime observability.
- Important symbols/config: events cover audio stream lifecycle, clipboard actions, client-not-found, console I/O errors, cursor/display updates, input events, D-Bus owner transitions.
- Dependencies: QEMU tracing infrastructure; included through generated trace headers.
- Integration role: Enables targeted debugging without verbose logs.
- Risks: Missing tracepoints in critical error paths can limit diagnosis.
- Study notes: Useful to correlate async D-Bus timing issues across modules.

## `trace.h`
- Purpose: Thin include wrapper for generated trace declarations for `tools/qemu-vnc`.
- Important symbols/config: includes `trace/trace-tools_qemu_vnc.h`.
- Dependencies: build-time trace code generation.
- Integration role: shared trace API import for module sources.
- Risks: build break if trace generation naming/path changes.
- Study notes: No logic; purely generated-interface anchor.

## `utils.c`
- Purpose: Utility for creating peer-to-peer D-Bus connections on a worker thread from a passed FD.
- Important symbols/config: `dbus_p2p_from_fd()`, thread trampoline `p2p_server_setup_thread()`, exported `p2p_dbus_thread_new()`.
- Dependencies: GLib socket/connection APIs, D-Bus connection flags including delayed message processing.
- Integration role: Used by display/audio listener registration flows that exchange socketpair FDs with QEMU and then need a dedicated D-Bus connection.
- Risks: Error paths only log and return `NULL`; callers must handle join/result robustly; delayed message processing requires explicit `start_message_processing` later.
- Study notes: Central piece for understanding why listener setup is async/threaded instead of direct in main loop.

