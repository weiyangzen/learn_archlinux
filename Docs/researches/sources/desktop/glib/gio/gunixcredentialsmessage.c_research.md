# Research: sources/desktop/glib/gio/gunixcredentialsmessage.c

Source group: `group-009779-1f700c29b4fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/gtlsdatabase.c`
- **Purpose:** Implements `GTlsDatabase` abstract base behavior and public API wrappers for TLS cert verification and certificate lookup.
- **Key symbols/config:** `G_DEFINE_ABSTRACT_TYPE`, default async vfuncs (`*_async`/`*_finish`) implemented via `GTask` thread workers; purpose constants are documented (`AUTHENTICATE_SERVER`, `AUTHENTICATE_CLIENT`).
- **Dependencies:** `GTlsCertificate`, `GTlsInteraction`, `GSocketConnectable`, `GCancellable`, `GTask`.
- **Integration role:** Backend-specific TLS database subclasses provide core sync vfuncs; this file supplies argument validation and default async bridging for `GTlsConnection`-adjacent flows.
- **Risks:** Error model is subtle (`GTlsCertificateFlags` vs `GError`); async defaults run sync code in worker threads (backend thread-safety is mandatory); security note explicitly warns not to make trust decisions from issuer lookup alone.
- **Study notes:** `verify_chain` docs contain important behavioral constraints (partial error flags, pre-2.48 chain mutation behavior changed, possible network fetch of intermediates).

## FILE: `sources/desktop/glib/gio/gtlsdatabase.h`
- **Purpose:** Declares `GTlsDatabase` type, vtable contract, and API surface.
- **Key symbols/config:** OID strings `G_TLS_DATABASE_PURPOSE_AUTHENTICATE_SERVER` / `_CLIENT`; vfuncs for verify, handle creation, issuer/issued-by lookup (sync+async+finish).
- **Dependencies:** `gio/giotypes.h`, `GObject` type system.
- **Integration role:** ABI contract for TLS backend implementations.
- **Risks:** Implementers must keep sync/async/finish consistency; wrong ownership/error semantics will cascade to TLS connection validation.
- **Study notes:** Padding fields preserve ABI evolution.

## FILE: `sources/desktop/glib/gio/gtlsfiledatabase.c`
- **Purpose:** Defines `GTlsFileDatabase` interface default property and constructor helper.
- **Key symbols/config:** Interface property `"anchors"` (PEM CA bundle path); `g_tls_file_database_new()` uses backend-provided file-db type via `g_initable_new()`.
- **Dependencies:** `GTlsBackend`, `GInitable`, `GTlsDatabase`.
- **Integration role:** Standard path for creating anchor-file-backed TLS database instances.
- **Risks:** Behavior and parsing errors are backend-dependent; invalid/non-readable anchor files fail during init.
- **Study notes:** This is thin glue; heavy logic lives in backend implementations.

## FILE: `sources/desktop/glib/gio/gtlsfiledatabase.h`
- **Purpose:** Declares `GTlsFileDatabase` interface and constructor.
- **Key symbols/config:** `G_TYPE_TLS_FILE_DATABASE`, `g_tls_file_database_new(const gchar *anchors, GError**)`.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Public header for callers wanting a CA-file-backed `GTlsDatabase`.
- **Risks:** No extra contract beyond interface/property conventions.
- **Study notes:** Interface is marker-like; no method vfuncs, only shared property expectation.

## FILE: `sources/desktop/glib/gio/gtlsinteraction.c`
- **Purpose:** Implements `GTlsInteraction` orchestration for user-mediated TLS prompts (password/certificate), including sync/async bridging.
- **Key symbols/config:** `InvokeClosure` (mutex+cond+result/error), captured thread-default `GMainContext`, invoke helpers (`g_tls_interaction_invoke_*`) that marshal to main context.
- **Dependencies:** `GTlsPassword`, `GTlsConnection`, `GTask`, `GCancellable`, async result APIs.
- **Integration role:** Used by TLS connection/database code to safely invoke UI-capable interaction handlers from non-UI threads.
- **Risks:** Reentrancy/deadlock sensitivity around main-context ownership; subclass must implement async+finish pairs together; `invoke_request_certificate()` currently passes `0` flags in internal callbacks instead of caller flags (possible behavior loss).
- **Study notes:** Non-implemented async methods return `G_TLS_INTERACTION_UNHANDLED` through synthetic `GTask`.

## FILE: `sources/desktop/glib/gio/gtlsinteraction.h`
- **Purpose:** Declares `GTlsInteraction` class/vfunc API.
- **Key symbols/config:** vfuncs for `ask_password` and `request_certificate` families; invoke/sync/async/finish entry points.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Subclassing contract for UI integration in TLS workflows.
- **Risks:** Incorrect subclass contract (e.g., async without finish) breaks runtime assertions.
- **Study notes:** `request_certificate*` APIs are `GIO_AVAILABLE_IN_2_40` (later addition).

## FILE: `sources/desktop/glib/gio/gtlspassword.c`
- **Purpose:** Implements `GTlsPassword` object storing password bytes plus metadata/warnings.
- **Key symbols/config:** Properties `flags`, `description`, `warning`; vfuncs `get_value`, `set_value`, `get_default_warning`; `g_tls_password_set_value_full()` transfer-ownership path.
- **Dependencies:** GLib object/property system, i18n strings.
- **Integration role:** Data container passed through TLS interaction callbacks for unlock/password entry flows.
- **Risks:** Password memory is freed, not explicitly zeroized; callers must use ownership APIs correctly to avoid leaks/exposure.
- **Study notes:** Default warning text derives from flag state (`RETRY`, `MANY_TRIES`, `FINAL_TRY`).

## FILE: `sources/desktop/glib/gio/gtlspassword.h`
- **Purpose:** Declares `GTlsPassword` API and class vfuncs.
- **Key symbols/config:** Constructors/getters/setters for value, flags, description, warning.
- **Dependencies:** `gio/giotypes.h`.
- **Integration role:** Public API for TLS password exchange across connection/database/interaction code.
- **Risks:** `get_value()` returns internal buffer; lifetime tied to object.
- **Study notes:** Class exposes override points mainly for storage/warning policy customization.

## FILE: `sources/desktop/glib/gio/gtlsserverconnection.c`
- **Purpose:** Defines server-side TLS connection interface property and constructor.
- **Key symbols/config:** Interface property `"authentication-mode"` (`GTlsAuthenticationMode`); `g_tls_server_connection_new()` instantiates backend server connection type.
- **Dependencies:** `GTlsBackend`, `GInitable`, `GTlsCertificate`, `GIOStream`.
- **Integration role:** Standard backend-agnostic entry point for server TLS wrapping of a base I/O stream.
- **Risks:** Runtime behavior depends on selected backend and stream capabilities.
- **Study notes:** Thin factory; handshake semantics are in `GTlsConnection`/backend classes.

## FILE: `sources/desktop/glib/gio/gtlsserverconnection.h`
- **Purpose:** Declares `GTlsServerConnection` interface and constructor.
- **Key symbols/config:** `g_tls_server_connection_new(base_io_stream, certificate, error)`.
- **Dependencies:** `gio/gtlsconnection.h`.
- **Integration role:** Public API for creating server TLS streams.
- **Risks:** Interface has no extra vfuncs here; capability is backend-provided.
- **Study notes:** Documentation notes this is the server-side subclass of `GTlsConnection`.

## FILE: `sources/desktop/glib/gio/gtrashportal.c`
- **Purpose:** Implements trashing via XDG desktop portal (`org.freedesktop.portal.Trash`).
- **Key symbols/config:** Singleton portal proxy via `g_once_init_*`; opens target path, sends FD through `GUnixFDList`, calls `gxdp_trash_call_trash_file_sync()`.
- **Dependencies:** D-Bus session bus, generated `xdp-dbus.h`, Unix FD list, `gstdio`.
- **Integration role:** Sandboxed/portal-aware trash backend path in GIO.
- **Risks:** `g_file_get_path()` may be `NULL` for non-native `GFile`; open flags differ for dirs (`O_PATH` fallback); portal availability failure maps to `G_IO_ERROR_NOT_INITIALIZED`.
- **Study notes:** Checks portal return code equals `1` for success; otherwise reports generic failure.

## FILE: `sources/desktop/glib/gio/gtrashportal.h`
- **Purpose:** Declares portal trash helper.
- **Key symbols/config:** `g_trash_portal_trash_file(GFile*, GError**)`.
- **Dependencies:** `glib.h`, `gio/gio.h`.
- **Integration role:** Internal declaration for trash portal callsite(s).
- **Risks:** Include guard is incomplete (`#ifndef` without matching `#define`), allowing repeated header body inclusion.
- **Study notes:** Minimal API surface; all behavior is in `.c`.

## FILE: `sources/desktop/glib/gio/gunionvolumemonitor.c`
- **Purpose:** Aggregates multiple `GVolumeMonitor` implementations into one union monitor singleton.
- **Key symbols/config:** Global singleton `the_volume_monitor`; recursive mutex protection; child-monitor signal forwarding; extension-point population.
- **Dependencies:** GIO module/extension system, native volume monitor class lookup, `GVolumeMonitor` API.
- **Integration role:** Backend multiplexer behind `g_volume_monitor_get()`.
- **Risks:** Concatenated results from children are not deduplicated; lifecycle/threading complexity around global mutable singleton; adopt-orphan path deprecated and semantically messy (noted in comments).
- **Study notes:** Native monitor selected via extension point env override (`GIO_USE_VOLUME_MONITOR`) and class support checks.

## FILE: `sources/desktop/glib/gio/gunionvolumemonitor.h`
- **Purpose:** Declares internal `GUnionVolumeMonitor` type.
- **Key symbols/config:** `_g_union_volume_monitor_get_type()` and cast macros.
- **Dependencies:** `gio/gvolumemonitor.h`.
- **Integration role:** Internal type anchor for union monitor implementation.
- **Risks:** Internal API; external consumers should use `g_volume_monitor_get()`.
- **Study notes:** No public methods; behavior is entirely in implementation file.

## FILE: `sources/desktop/glib/gio/gunixconnection.c`
- **Purpose:** Implements UNIX-domain-specific socket connection features: FD passing and credential passing.
- **Key symbols/config:** Type auto-registered for `AF_UNIX` stream sockets; `send_fd`/`receive_fd`; `send_credentials`/`receive_credentials` plus async `GTask` wrappers.
- **Dependencies:** `GSocket`, `GUnixFDMessage`, `GUnixCredentialsMessage`, `GCredentials`, POSIX socket options.
- **Integration role:** High-level convenience over ancillary data handling for local IPC auth/resource transfer.
- **Risks:** Strict expectations on ancillary message count/type; platform-dependent behavior paths; Linux `SO_PASSCRED` toggling can fail and abort receive.
- **Study notes:** On unsupported platforms, APIs return `G_IO_ERROR_NOT_SUPPORTED`.

## FILE: `sources/desktop/glib/gio/gunixconnection.h`
- **Purpose:** Declares `GUnixConnection` type and IPC helper APIs.
- **Key symbols/config:** FD/credentials send-receive sync+async APIs.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Public surface for UNIX IPC extras on top of `GSocketConnection`.
- **Risks:** Runtime support still depends on OS/socket family support.
- **Study notes:** Includes autoptr cleanup macro for ergonomic ownership handling.

## FILE: `sources/desktop/glib/gio/gunixcredentialsmessage.c`
- **Purpose:** Implements `GUnixCredentialsMessage` control message wrapper around `GCredentials`.
- **Key symbols/config:** `GSocketControlMessage` vfuncs (`get_size/level/type`, serialize/deserialize); property `"credentials"` (construct-only/readwrite).
- **Dependencies:** platform credential macros (`SCM_CREDENTIALS`, `SCM_CREDS`, etc.), `GCredentials` internals.
- **Integration role:** Low-level ancillary credential transport for `GSocket` messaging.
- **Risks:** Strong compile-time platform matrix; unsupported platforms return no-op/NULL behavior; malformed ancillary payload rejected.
- **Study notes:** Deserializer drops messages where remote did not actually provide usable uid.

## FILE: `sources/desktop/glib/gio/gunixcredentialsmessage.h`
- **Purpose:** Declares `GUnixCredentialsMessage` API.
- **Key symbols/config:** constructors (`new`, `new_with_credentials`), getter, `is_supported()`.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Public type for explicit credential control-message workflows.
- **Risks:** Callers must gate use with `g_unix_credentials_message_is_supported()`.
- **Study notes:** Class has reserved slots for ABI stability.

## FILE: `sources/desktop/glib/gio/gunixfdlist.c`
- **Purpose:** Implements owning list container for file descriptors.
- **Key symbols/config:** private `fds` array + count; close-on-finalize; `dup_close_on_exec_fd()` helper; append/get/peek/steal/new-from-array APIs.
- **Dependencies:** POSIX `dup`/`fcntl`, GLib I/O error mapping, Windows non-inherited reopen path.
- **Integration role:** Transfer container used by `GUnixFDMessage` and portal/IPC code.
- **Risks:** Ownership semantics are easy to misuse (`new_from_array` consumes ownership; `steal_fds` transfers close responsibility); fd duplication can fail under fd limits.
- **Study notes:** Always ensures close-on-exec on duplicated descriptors.

## FILE: `sources/desktop/glib/gio/gunixfdlist.h`
- **Purpose:** Declares `GUnixFDList` API.
- **Key symbols/config:** constructors, append/get/length, peek/steal APIs.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Public fd-list abstraction for ancillary-data operations.
- **Risks:** Index bounds and returned-fd ownership are caller responsibilities.
- **Study notes:** Contains autoptr cleanup macro.

## FILE: `sources/desktop/glib/gio/gunixfdmessage.c`
- **Purpose:** Implements `GUnixFDMessage` (`SCM_RIGHTS`) control message around `GUnixFDList`.
- **Key symbols/config:** control-message vfuncs for size/level/type serialization; `fd-list` construct-only property; append/steal/get list helpers.
- **Dependencies:** `GUnixFDList`, POSIX ancillary data (`SCM_RIGHTS`), `fcntl`.
- **Integration role:** Low-level kernel fd-transfer message used by `GSocket.send_message()/receive_message()`.
- **Risks:** Deserializer assumes integral fd payload and sets `FD_CLOEXEC` per fd; check `size % 4` is a hard-coded assumption; one runtime check uses cast macro instead of `G_IS_UNIX_FD_MESSAGE` in `steal_fds`.
- **Study notes:** Receiving path explicitly preserves close-on-exec even when kernel lacks `MSG_CMSG_CLOEXEC`.

## FILE: `sources/desktop/glib/gio/gunixfdmessage.h`
- **Purpose:** Declares `GUnixFDMessage` API.
- **Key symbols/config:** constructors, `get_fd_list`, `append_fd`, `steal_fds`.
- **Dependencies:** `gio/gio.h`, `gio/gunixfdlist.h`.
- **Integration role:** Public fd ancillary message API.
- **Risks:** Caller must manage ownership of stolen fds and close them.
- **Study notes:** Header indicates UNIX-specific packaging requirement.

## FILE: `sources/desktop/glib/gio/gunixinputstream.c`
- **Purpose:** Implements `GInputStream` over Unix file descriptors, with pollable and fd-based interfaces.
- **Key symbols/config:** properties `"fd"` and `"close-fd"`; synchronous read via `g_poll` + `read`; pollable interface (`can_poll`, `is_readable`, `create_source`).
- **Dependencies:** POSIX fd ops, `GCancellable`, `GPollableInputStream`, `GFileDescriptorBased`.
- **Integration role:** Bridges raw fd I/O into GIO stream abstractions.
- **Risks:** Cancellation responsiveness depends on pollfd support path; `skip_async/skip_finish` placeholders are not implemented; close may block.
- **Study notes:** `can_poll` is determined once at construction via `_g_fd_is_pollable()`.

## FILE: `sources/desktop/glib/gio/gunixinputstream.h`
- **Purpose:** Declares `GUnixInputStream` type and APIs.
- **Key symbols/config:** constructor, close-fd getter/setter, raw fd getter.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Public wrapper API for reading from Unix descriptors through GIO.
- **Risks:** API is thin; caller controls descriptor lifetime semantics via `close-fd`.
- **Study notes:** Includes autoptr cleanup macro.

## FILE: `sources/desktop/glib/gio/gunixmount.c`
- **Purpose:** Implements internal Unix `GMount` object backed by mount table entries and optional `GUnixVolume`.
- **Key symbols/config:** mount metadata fields (`mount_path`, `device_path`, icons, name, can_eject); `GMountIface` methods; unmount/eject via spawned `umount`/`eject` subprocess with async `GTask`.
- **Dependencies:** `GSubprocess`, unix mount/volume helpers, `GVolumeMonitor`, `GFile`, `GIcon`.
- **Integration role:** Concrete mount objects emitted by Unix volume monitor stack.
- **Risks:** External command dependency (`umount`, `eject`) and environment permissions; unmount/eject `flags` arguments are ignored; UUID is always `NULL`.
- **Study notes:** Emits `mount-pre-unmount` and `pre-unmount` before command execution; has explicit volume-link/unlink helper hooks.

## FILE: `sources/desktop/glib/gio/gunixmount.h`
- **Purpose:** Declares internal `GUnixMount` type and helper functions.
- **Key symbols/config:** `_g_unix_mount_new`, `_g_unix_mount_has_mount_path`, `_g_unix_mount_unset_volume`, `_g_unix_mount_unmounted`.
- **Dependencies:** `gio/giotypes.h`, internal `gunixmounts.h`.
- **Integration role:** Internal coordination between Unix mount and volume monitor implementations.
- **Risks:** Not public ABI; consumers must follow internal ownership/lifecycle assumptions.
- **Study notes:** Autoptr cleanup macro provided for internal convenience.

## FILE: `sources/desktop/glib/gio/gunixmounts-private.h`
- **Purpose:** Private static table of system mount paths intended to be hidden from user-facing mount UIs.
- **Key symbols/config:** `system_mount_paths[]` sorted list, comment says “keep sorted for bsearch”.
- **Dependencies:** None beyond translation unit inclusion.
- **Integration role:** Filtering heuristic input for mount-visibility logic elsewhere.
- **Risks:** Contains duplicate `"/sbin"` entry; correctness depends on strict sortedness for `bsearch`.
- **Study notes:** Includes FHS roots plus known special cases (`/var/log/audit`, `/var/tmp`, live/compat mounts).

