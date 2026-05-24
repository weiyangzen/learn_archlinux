# Research: sources/desktop/glib/gio/gdbusactiongroup-private.h

Source group: `group-009753-f1aeccbf9650`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/gconverteroutputstream.c`
- **Purpose:** Implements `GConverterOutputStream` as a `GFilterOutputStream` wrapper that converts outgoing bytes via `GConverter` before writing to base stream; also implements `GPollableOutputStream`.
- **Important symbols/config:** `GConverterOutputStreamPrivate` (`converter`, `output_buffer`, `converted_buffer`, `finished`), `write_internal()`, `flush_buffer()`, local `Buffer` helpers (`grow_buffer`, `compact_buffer`, `buffer_append`), property `converter` (construct-only).
- **Dependencies:** `GOutputStream`/`GFilterOutputStream`, `GConverter`, `GPollableOutputStream`, `g_pollable_stream_write_all()`, GLib error domains (`G_IO_ERROR_*`).
- **Integration role:** Sits between producer and destination stream to handle codec/transform logic (compression, charset, etc.) while preserving stream APIs (blocking and nonblocking writes, flush, pollable source).
- **Risks:** Buffered data may grow significantly under sustained partial conversion/output backpressure; errors during post-conversion base-stream flush are deferred (current write can still “succeed” after consuming input), which can surprise callers; relies on converter making forward progress.
- **Study notes:** Key behavior is “consume-before-error” semantics and two-stage buffering (unconverted vs converted). `flush()` drives converter with `G_CONVERTER_FLUSH` or `G_CONVERTER_INPUT_AT_END` on close.

## FILE: `sources/desktop/glib/gio/gconverteroutputstream.h`
- **Purpose:** Public type/API declaration for `GConverterOutputStream`.
- **Important symbols/config:** Type macros, instance/class structs with private pointer, APIs `g_converter_output_stream_new()` and `g_converter_output_stream_get_converter()`.
- **Dependencies:** `gfilteroutputstream.h`, `gconverter.h`, GObject type system.
- **Integration role:** Exposes constructor/getter used by higher-level code to add conversion to any output stream.
- **Risks:** Minimal; standard GObject ABI padding is present for future class extension.
- **Study notes:** Header enforces include discipline (`<gio/gio.h>` only).

## FILE: `sources/desktop/glib/gio/gcredentials.c`
- **Purpose:** Implements `GCredentials`, a cross-platform wrapper around native peer/process credentials.
- **Important symbols/config:** OS-selected `native` storage in `_GCredentials`; `g_credentials_new()`, `to_string()`, `is_same_user()`, native get/set, UNIX user/pid getters/setter; Linux helper `linux_ucred_check_valid()`.
- **Dependencies:** `gcredentialsprivate.h` feature macros, platform credential structs/APIs (`ucred`, `xucred`, `cmsgcred`, etc.), `gioerror.h`.
- **Integration role:** Used by socket/DBus/UNIX-connection layers for authentication/authorization and peer identity transport.
- **Risks:** Behavior is highly platform-dependent; some platforms lack PID or spoofing support; return values like `0`/`-1` can be ambiguous unless caller checks `GError`; `set_unix_user()` mutates credential objects and can imply spoofing semantics.
- **Study notes:** Linux path explicitly guards against known invalid `SO_PEERCRED`-like payloads. Apple PID is handled separately (`credentials->pid`) and can be filled by private helper.

## FILE: `sources/desktop/glib/gio/gcredentials.h`
- **Purpose:** Public API for `GCredentials`.
- **Important symbols/config:** Type macros; APIs for construction, formatting, native credential access, same-user comparison, UNIX-specific pid/uid operations.
- **Dependencies:** `giotypes.h`, UNIX types (`uid_t`, `pid_t`) under `G_OS_UNIX`.
- **Integration role:** Stable interface used by networking and IPC consumers needing credential inspection/manipulation.
- **Risks:** Callers must handle platform support errors (`G_IO_ERROR_NOT_SUPPORTED`) and avoid assuming all fields exist on all OSes.
- **Study notes:** Availability macros show API evolution (`get_unix_pid` since 2.36).

## FILE: `sources/desktop/glib/gio/gcredentialsprivate.h`
- **Purpose:** Internal compile-time capability matrix selecting credential backend per OS.
- **Important symbols/config:** `G_CREDENTIALS_SUPPORTED`, `G_CREDENTIALS_USE_*`, `G_CREDENTIALS_NATIVE_TYPE`, `*_MESSAGE_SUPPORTED`, `*_SOCKET_GET_CREDENTIALS_SUPPORTED`, `G_CREDENTIALS_HAS_PID`, spoofing/preference flags.
- **Dependencies:** Platform macros (`__linux__`, `__APPLE__`, etc.), networking headers/types.
- **Integration role:** Central policy header consumed by `gcredentials.c` and related code to compile correct implementation paths.
- **Risks:** Any mismatch between macros and real platform behavior can cause subtle runtime credential bugs; portability changes require careful macro updates.
- **Study notes:** FreeBSD path intentionally prefers message-passing credentials over getsockopt-style due richer metadata.

## FILE: `sources/desktop/glib/gio/gdatagrambased.c`
- **Purpose:** Implements wrapper methods for `GDatagramBased` interface (receive/send/create_source/condition_check/condition_wait).
- **Important symbols/config:** `G_DEFINE_INTERFACE`; public wrappers call iface vfuncs and enforce postconditions (`g_return_val_if_fail` assertions on error/timeout invariants).
- **Dependencies:** `GCancellable`, `GIOCondition`, socket message types (`GInputMessage`, `GOutputMessage`), `gioerror.h`.
- **Integration role:** Provides portable datagram abstraction used by `GSocket` and potentially other datagram-capable transports.
- **Risks:** Implementers must obey documented timeout/error contracts exactly; violating postconditions triggers critical warnings and undefined higher-level behavior.
- **Study notes:** Wrapper layer intentionally does little preprocessing; contract enforcement is the main value.

## FILE: `sources/desktop/glib/gio/gdatagrambased.h`
- **Purpose:** Public declaration of `GDatagramBased` interface and vtable.
- **Important symbols/config:** `GDatagramBasedInterface` with vfuncs (`receive_messages`, `send_messages`, `create_source`, `condition_check`, `condition_wait`), public wrapper prototypes.
- **Dependencies:** `giotypes.h`, GType interface machinery.
- **Integration role:** Defines extension point for socket-like datagram transports while keeping GLib-style cancellable/timeout API.
- **Risks:** Thin interface means implementation quality determines semantics; no fallback/default implementations.
- **Study notes:** Docs emphasize scatter/gather I/O and partial-progress semantics.

## FILE: `sources/desktop/glib/gio/gdatainputstream.c`
- **Purpose:** Implements `GDataInputStream` for structured binary and line/token input over `GBufferedInputStream`.
- **Important symbols/config:** Private fields `byte_order` and `newline_type`; typed readers (`read_int16`…`read_uint64`), line readers (`read_line`, UTF-8 variant), token readers (`read_until` deprecated, `read_upto`), async machinery via `GTask`.
- **Dependencies:** `GBufferedInputStream` fill/peek APIs, endian macros (`GINT32_FROM_BE`, etc.), UTF-8 validation, `GCancellable`.
- **Integration role:** Convenience layer for protocol/file parsing where typed scalars and delimiter-based reads are needed.
- **Risks:** Buffer grows by doubling for long lines/tokens (memory pressure risk); numeric read APIs return `0` on error so callers must inspect `GError`; `NEWLINE_TYPE_ANY` can require extra blocking read after `CR`; deprecated `read_until*` has stop-char consumption inconsistency.
- **Study notes:** Async implementation reuses same scan logic as sync path and manually consumes read/skip lengths once delimiter found.

## FILE: `sources/desktop/glib/gio/gdatainputstream.h`
- **Purpose:** Public API/type declarations for `GDataInputStream`.
- **Important symbols/config:** Type macros, constructor, byte-order/newline properties, sync and async typed/line/token read APIs; deprecation markers for `read_until*`.
- **Dependencies:** `gbufferedinputstream.h`, `GCancellable`, async callback/result types.
- **Integration role:** Exposes stable data-reader API for consumers on top of arbitrary `GInputStream`.
- **Risks:** API shape preserves legacy semantics (including deprecated functions), so callers need to choose modern `read_upto*` path.
- **Study notes:** Clear distinction between raw byte-line and UTF-8 validated line APIs.

## FILE: `sources/desktop/glib/gio/gdataoutputstream.c`
- **Purpose:** Implements `GDataOutputStream` for writing typed binary values and strings, with configurable endianness.
- **Important symbols/config:** Private `byte_order`; `put_byte/int16/.../uint64/string`; `GSeekable` interface forwarding (`tell`, `seek`, `truncate`) to base stream if supported.
- **Dependencies:** `GFilterOutputStream`, `g_output_stream_write_all()`, endian conversion macros, `GSeekable`.
- **Integration role:** Writer-side counterpart to `GDataInputStream`, useful for protocol/file serialization.
- **Risks:** All writes are blocking/all-or-error style through `write_all`; `put_string()` uses `strlen` (cannot include embedded NUL bytes); seek/truncate availability depends fully on base stream.
- **Study notes:** Minimal buffering/logic; mostly byte-order conversion + passthrough.

## FILE: `sources/desktop/glib/gio/gdataoutputstream.h`
- **Purpose:** Public declaration for `GDataOutputStream`.
- **Important symbols/config:** Type macros, constructor, byte-order getter/setter, typed write APIs.
- **Dependencies:** `gfilteroutputstream.h`, GLib async/error/cancellable types.
- **Integration role:** Public contract for structured output stream use.
- **Risks:** No async typed-write wrappers in this API; callers needing nonblocking patterns must use lower-level stream async APIs.
- **Study notes:** Class has reserved vfunc padding for ABI evolution.

## FILE: `sources/desktop/glib/gio/gdbus-tool.c`
- **Purpose:** CLI implementation for `gdbus` subcommands: `help`, `introspect`, `monitor`, `call`, `emit`, `wait`, plus shell completion mode.
- **Important symbols/config:** Global option sets per subcommand; shared connection options (`--system/--session/--address`); handlers `handle_emit/call/introspect/monitor/wait`; introspection dump/render helpers; completion helpers (`pick_word_at`, `complete` command path).
- **Dependencies:** `gio/gio.h` D-Bus APIs (`GDBusConnection`, introspection types, bus watching), `GOptionContext`, `GVariant` parsing/printing; UNIX fd passing via `GUnixFDList` on `G_OS_UNIX`.
- **Integration role:** End-user/admin tool for D-Bus exploration, invocation, signal emission, live monitoring, and name-wait automation.
- **Risks:** Heavy synchronous D-Bus calls (many with 3s timeout) can block CLI UX; recursive introspection can be expensive; extensive global mutable option state can be fragile if command flow changes; completion behavior depends on parse heuristics.
- **Study notes:** `call` path attempts introspection-guided argument typing but gracefully falls back; UNIX handle arguments are rewritten into FD-list indices before call.

## FILE: `sources/desktop/glib/gio/gdbusactiongroup-private.h`
- **Purpose:** Internal header exposing synchronous initialization helper for `GDBusActionGroup`.
- **Important symbols/config:** `g_dbus_action_group_sync()`.
- **Dependencies:** `gdbusactiongroup.h`, `GCancellable`, `GError`.
- **Integration role:** Lets internal users force a blocking `DescribeAll` fetch + subscription setup.
- **Risks:** Private API; misuse outside intended internals can create ABI coupling.
- **Study notes:** Small but important for deterministic startup in code paths that cannot rely on lazy async init.

## FILE: `sources/desktop/glib/gio/gdbusactiongroup.c`
- **Purpose:** Implements `GDBusActionGroup`, a D-Bus proxy for remote `org.gtk.Actions` action groups.
- **Important symbols/config:** `ActionInfo` cache (`name`, `enabled`, `parameter_type`, `state`); lazy async init (`DescribeAll` + `Changed` signal subscription); `strict` flag controlling whether late additions emit `action-added`; interface impls for `GActionGroup` and `GRemoteActionGroup`.
- **Dependencies:** `GDBusConnection` async/sync calls, `GActionGroup` signal emission APIs, `GVariant` parsing.
- **Integration role:** Bridges remote exported action groups into local action APIs used by UI/action frameworks.
- **Risks:** Before initial `DescribeAll` completes, queries/listing can return empty/false (eventual consistency); correctness relies on remote `Changed` payload format/type checks; context/thread assumptions are documented but not enforced by locking.
- **Study notes:** `strict` optimization avoids noisy synthetic `action-added` unless caller has observed potential non-existence; sync helper exists for callers that need fully populated state immediately.

