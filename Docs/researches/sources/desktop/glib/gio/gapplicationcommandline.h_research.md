# Research: sources/desktop/glib/gio/gapplicationcommandline.h

Source group: `group-009751-ad6353500106`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/gio/gapplication.c`
- Purpose: Core `GApplication` implementation: lifecycle (`hold`/`release`), uniqueness/registration, command-line routing, action export, notifications, and main-loop run logic.
- Important symbols/configuration: `_GApplicationPrivate`; property IDs (`application-id`, `flags`, `is-remote`, `is-busy`, etc.); signals (`startup`, `activate`, `open`, `command-line`, `handle-local-options`, `name-lost`); default vfuncs (`local_command_line`, `before_emit`, `after_emit`, `dbus_register`, `name_lost`); internal `GApplicationExportedActions` (`GRemoteActionGroup` shim).
- Dependencies: `gapplicationimpl` backend, `GActionGroup`/`GActionMap`, `GOptionContext`, `GVariant`/`GVariantDict`, `GFile`, `GSettings`, notification backend (`gnotificationbackend`), GLib main context.
- Integration role: High-level app entrypoint (`g_application_run`) that bridges local invocation and remote primary instance calls, while exposing a stable API surface to subclasses and frameworks (e.g., `GtkApplication`).
- Risks: Platform/options data is untrusted and must be type-validated by consumers; subclass overrides must chain up for `startup`/`shutdown` and before/after emit hooks; mixing deprecated `set_action_group()` with `GActionMap` is explicitly unsafe; registration timing is sensitive for extra D-Bus object export.
- Study notes: Trace run path in order: `local_command_line` → `register` → activate/open/command-line dispatch → main-context iteration → shutdown/unregister/flush; note service-mode special timeout and busy-state propagation to shell.

### `sources/desktop/glib/gio/gapplication.h`
- Purpose: Public API and class ABI for `GApplication`.
- Important symbols/configuration: Type macros, `GApplicationClass` vfuncs/signals, API for ID/flags/resource path/registration/run/actions/busy/notifications; version annotations (`GIO_AVAILABLE_IN_*`), deprecation markers.
- Dependencies: `giotypes.h` plus related Gio forward declarations (`GFile`, `GVariantDict`, `GNotification`, etc.).
- Integration role: Contract used by apps/subclasses and bindings; pairs with `gapplication.c` implementation and backend internals.
- Risks: ABI-sensitive class padding and vfunc order; callers must obey lifecycle preconditions (many APIs require prior registration).
- Study notes: Header comments already flag untrusted `platform_data` for `before_emit`/`after_emit`; this is an important security boundary for subclass code.

### `sources/desktop/glib/gio/gapplicationcommandline.c`
- Purpose: Implements `GApplicationCommandLine`, the object representing a command-line invocation (local or forwarded/remote).
- Important symbols/configuration: `_GApplicationCommandLinePrivate` (`arguments`, `options`, `platform_data`, `cwd`, `environ`, `exit_status`, `done`); `IS_REMOTE` type-based check; `grok_platform_data()` parser; print/printerr/get_stdin/done virtual dispatch.
- Dependencies: `GVariant`, `GFile`, GLib env/cwd APIs, Unix/Win32 input stream backends.
- Integration role: Used by `GApplication::command-line` handling and by D-Bus backend subclass (`GDBusCommandLine`) for remote print, stdin, and completion semantics.
- Risks: `platform_data` and options come from external process and need strict type checks; `done()` finalizes remote caller lifecycle and freezes exit-status updates; `getenv()` does linear scan over captured env snapshot.
- Study notes: `get_options_dict()` lazily materializes a mutable `GVariantDict`; local instances synthesize cwd/environment if absent.

### `sources/desktop/glib/gio/gapplicationcommandline.h`
- Purpose: Public declarations for `GApplicationCommandLine`.
- Important symbols/configuration: Type macros, class vfunc hooks (`print_literal`, `printerr_literal`, `get_stdin`, `done`), APIs for argv/options/env/cwd/printing/exit status/platform data.
- Dependencies: Gio core types and forward declarations.
- Integration role: Public contract used by app command-line handlers and backend subclasses.
- Risks: Callers must respect lifecycle semantics (`done` idempotency, single-use stdin expectations from docs/impl).
- Study notes: `*_literal` APIs (since 2.80) avoid format-string interpretation for untrusted text.

### `sources/desktop/glib/gio/gapplicationimpl-dbus.c`
- Purpose: D-Bus backend for `GApplication` uniqueness, activation/open/command-line forwarding, remote action activation, and busy property export.
- Important symbols/configuration: Introspection XML for `org.gtk.Application`, `org.freedesktop.Application`, `org.gtk.private.CommandLine`; `GApplicationImpl` state; primary election (`RequestName` flags); cleanup path (`g_application_impl_stop_primary`); remote cmdline loop and `GDBusCommandLine` subclass.
- Dependencies: GDBus connection/introspection/error APIs, action group export/sync (`g_dbus_action_group_*`), `GFile`, Unix FD passing (`GUnixFDList`) on Unix.
- Integration role: Private implementation behind `g_application_impl_*` called from `gapplication.c`; determines primary vs remote mode and transports IPC payloads.
- Risks: Registration/ownership is multi-step and must unwind correctly on partial failure; service mode fails hard if name acquisition fails; action activation enforces parameter type checks but still depends on correct exported action metadata.
- Study notes: Object path derives from app ID with `.`→`/` and `-`→`_`; non-unique apps skip bus-name ownership and act as primary with object export only.

### `sources/desktop/glib/gio/gapplicationimpl.h`
- Purpose: Private interface between `gapplication.c` and backend implementation.
- Important symbols/configuration: Forward `GApplicationImpl`; backend ops (`register`, `activate`, `open`, `command_line`, `flush`, `destroy`, dbus getters, busy state setter); `RemoteActionInfo` struct.
- Dependencies: Gio types (`GApplication`, `GActionGroup`, `GRemoteActionGroup`, `GFile`, `GVariant`, `GDBusConnection`).
- Integration role: Encapsulates backend-specific mechanics so `GApplication` core remains backend-agnostic at call sites.
- Risks: Private header has no include guard in snippet; correctness depends on strict ownership/lifetime contracts across C files.
- Study notes: `register` returns both impl and optional `remote_actions`, which is central to remote dispatch behavior in `GApplication`.

### `sources/desktop/glib/gio/gasynchelper.c`
- Purpose: Win32-only helper for waiting on overlapped I/O with cancellation integration.
- Important symbols/configuration: `_g_win32_overlap_wait_result()` uses `g_poll` on overlapped event + optional cancellable pollfd; cancellation triggers `CancelIo`.
- Dependencies: Windows `HANDLE`/`OVERLAPPED`, GLib polling/cancellable APIs.
- Integration role: Utility used by Windows async I/O implementations in Gio internals.
- Risks: `CancelIo` only cancels ops issued by current thread (not global); function assumes sync-style single overlapped op context.
- Study notes: Loop retries on `ERROR_IO_INCOMPLETE` unless cancelled; releases cancellable fd when used.

### `sources/desktop/glib/gio/gasynchelper.h`
- Purpose: Private declarations for async helper utilities.
- Important symbols/configuration: Win32-gated prototype for `_g_win32_overlap_wait_result`.
- Dependencies: `<gio/gio.h>` and `<windows.h>` under `G_OS_WIN32`.
- Integration role: Internal include point for Windows async backends.
- Risks: Platform-conditional API; callers must compile-guard usage.
- Study notes: Minimal surface by design; no cross-platform implementation in this header.

### `sources/desktop/glib/gio/gasyncinitable.c`
- Purpose: Implements `GAsyncInitable` interface and helper constructors for async-initializable objects.
- Important symbols/configuration: Interface defaults (`init_async`, `init_finish`); default async path runs `GInitable::init` in `GTask` thread; helper constructors `new_async`, `new_valist_async`, deprecated `newv_async`; finish helper returns object ref on success.
- Dependencies: `GTask`, `GInitable`, `GAsyncResult`, legacy `GSimpleAsyncResult` compatibility path.
- Integration role: Standardizes async construction/initialization patterns across Gio object types and language bindings.
- Risks: Implementations must define initialization reentrancy/multi-call behavior; default threaded init assumes synchronous init code is thread-safe to run this way.
- Study notes: `g_async_result_legacy_propagate_error()` is used for backward compatibility with older result types.

### `sources/desktop/glib/gio/gasyncinitable.h`
- Purpose: Public interface declaration for `GAsyncInitable`.
- Important symbols/configuration: `GAsyncInitableIface` vfuncs (`init_async`, `init_finish`), API for async init and async object construction helpers, deprecation annotation for `newv_async`.
- Dependencies: Gio type system and `ginitable.h`.
- Integration role: Contract for object classes and consumers needing asynchronous initialization.
- Risks: Interface implementers must keep `init_finish` semantics aligned with `init_async` result type.
- Study notes: Macros include `G_TYPE_IS_ASYNC_INITABLE(type)` convenience for runtime type checks.

### `sources/desktop/glib/gio/gasyncresult.c`
- Purpose: Implements base `GAsyncResult` interface helpers.
- Important symbols/configuration: wrappers for `get_user_data`, `get_source_object`, `is_tagged`; legacy bridge `g_async_result_legacy_propagate_error()` for `GSimpleAsyncResult`.
- Dependencies: `GAsyncResultIface`, deprecated `GSimpleAsyncResult` API for compatibility.
- Integration role: Shared glue used by async `*_finish()` implementations throughout Gio.
- Risks: Legacy propagate helper should not be used in new code; if iface does not implement `is_tagged`, function returns `FALSE`.
- Study notes: Keeps finish-side code generic while still supporting older async result implementations.

### `sources/desktop/glib/gio/gasyncresult.h`
- Purpose: Public declaration of `GAsyncResult` interface.
- Important symbols/configuration: interface vfuncs (`get_user_data`, `get_source_object`, `is_tagged`) and helper APIs, including legacy error propagation utility.
- Dependencies: Gio core types.
- Integration role: Base abstraction for callback-completed async operations across Gio.
- Risks: Consumers must call the operation-specific `*_finish()` exactly as documented by each API; this header only defines common metadata access.
- Study notes: `g_async_result_is_tagged()` is key for validating result provenance in complex async flows.

