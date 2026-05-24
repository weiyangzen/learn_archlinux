# Research: sources/desktop/glib/gio/gioenumtypes.h.template

Source group: `group-009764-ba0fc35aaf7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/gio/gioenums.h`
- **Purpose:** Central enum/flag catalog for GIO public API (file ops, sockets, D-Bus, TLS, app lifecycle, subprocess, monitoring, etc.).
- **Important symbols/config:** Large set of ABI-visible enums like `GIOErrorEnum`, `GFileCopyFlags`, `GDBus*Flags`, `GTls*`, `GApplicationFlags`, `GEcnCodePoint`; uses availability/deprecation macros (`GIO_AVAILABLE_ENUMERATOR_IN_*`, `GIO_DEPRECATED_*`), explicit aliases (for example `G_IO_ERROR_CONNECTION_CLOSED = G_IO_ERROR_BROKEN_PIPE`), and bitmasks.
- **Dependencies:** `glib-object.h`, visibility macros, system-derived constants (`GLIB_SYSDEF_AF_*`, `GLIB_SYSDEF_MSG_*`).
- **Integration role:** Shared type vocabulary used across almost all GIO subsystems and introspection bindings.
- **Risks:** Enum value changes break ABI/behavior; flags reserved/internal bits must not be reused; version-gated enumerators require careful compatibility handling.
- **Study notes:** Pay attention to comments documenting semantic caveats (Windows symlink typing, TLS validation-mask caveat, D-Bus flag numeric matching requirements).

## FILE: `sources/desktop/glib/gio/gioenumtypes.c.template`
- **Purpose:** Codegen template for runtime `GType` registration of enums/flags.
- **Important symbols/config:** Generates `@enum_name@_get_type()`, static `G@Type@Value[]`, one-time init via `g_once_init_enter_pointer()`, registration via `g_@type@_register_static()`.
- **Dependencies:** Generated alongside `gioenumtypes.h`; relies on GObject type system and interned strings.
- **Integration role:** Enables enum reflection (`GType`, nicknames) for properties, signals, and introspection.
- **Risks:** Template bugs propagate to all generated enum type functions; thread-safe init pattern must remain correct.
- **Study notes:** The `@valuenick@` mapping is critical for string<->enum tooling.

## FILE: `sources/desktop/glib/gio/gioenumtypes.h.template`
- **Purpose:** Header template declaring generated enum `GType` accessors and macros.
- **Important symbols/config:** `GIO_AVAILABLE_IN_ALL GType @enum_name@_get_type()`, `#define @ENUMPREFIX@_TYPE_@ENUMSHORT@`.
- **Dependencies:** `glib-object.h`, `gio-visibility.h`.
- **Integration role:** Public/type-safe entry point for generated enum types.
- **Risks:** Macro naming collisions or inconsistent generated naming can break downstream compile-time type checks.
- **Study notes:** This is a stable surface many bindings depend on.

## FILE: `sources/desktop/glib/gio/gioerror.c`
- **Purpose:** Converts low-level OS/file errors into `GIOErrorEnum`.
- **Important symbols/config:** `g_io_error_quark()`, `g_io_error_from_errno()`, `g_io_error_from_file_error()` (since 2.74), Windows-specific `g_io_error_from_win32_error()`.
- **Dependencies:** `errno.h`, GLib file error mapping (`g_file_error_from_errno()`), winsock constants on Windows.
- **Integration role:** Normalizes platform error sources into a consistent GIO error domain.
- **Risks:** Incomplete mappings can collapse to `G_IO_ERROR_FAILED`; platform constant equivalence guards (`EWOULDBLOCK==EAGAIN`, etc.) are subtle and easy to regress.
- **Study notes:** Function explicitly advises saving `errno` immediately after syscall.

## FILE: `sources/desktop/glib/gio/gioerror.h`
- **Purpose:** Public declarations for GIO error domain and conversion helpers.
- **Important symbols/config:** `#define G_IO_ERROR g_io_error_quark()`, function declarations for errno/file/win32 mapping with version guards.
- **Dependencies:** `gioenums.h`, `glib/gfileutils.h`.
- **Integration role:** API contract used by callers and subsystem implementations to standardize error reporting.
- **Risks:** Header inclusion guard enforces `<gio/gio.h>` inclusion discipline; mismatch with enum evolution can cause behavior drift.
- **Study notes:** `g_io_error_from_file_error()` is newer and useful when code already has `GFileError`.

## FILE: `sources/desktop/glib/gio/giomodule-priv.c`
- **Purpose:** Internal helper to derive canonical module names from filenames.
- **Important symbols/config:** `_g_io_module_extract_name()`: basename extraction, `-` to `_` normalization, strips `libgio`/`lib`/`gio` prefix and suffix after first dot.
- **Dependencies:** GLib path/string utilities plus libc `strchr`/`strlen`.
- **Integration role:** Supports symbol lookup convention (`g_io_<name>_load/unload`) in module loader.
- **Risks:** Filename parsing edge-cases can cause symbol resolution failures.
- **Study notes:** Behavior is cross-platform-aware (MSVC DLL naming often lacks `lib`).

## FILE: `sources/desktop/glib/gio/giomodule-priv.h`
- **Purpose:** Private module-loader interface for internal GIO use.
- **Important symbols/config:** `_g_io_modules_ensure_*`, `_g_io_module_get_default[_type]`, `GIOModuleVerifyFunc`, `_g_io_module_extract_name()`, Windows module accessor.
- **Dependencies:** `giomodule.h`.
- **Integration role:** Bridges public extension APIs and internal default-selection/loading machinery.
- **Risks:** Private ABI; callers must follow ownership and threading expectations.
- **Study notes:** `is_supported_offset` in `_get_default_type()` implies vtable probing contract.

## FILE: `sources/desktop/glib/gio/giomodule.c`
- **Purpose:** Core GIO plugin/extension-point framework and built-in backend bootstrap.
- **Important symbols/config:** `GIOModule` (`GTypeModule` subclass), `GIOExtensionPoint`, `GIOExtension`, scope APIs, directory scan/load APIs, lazy loading via `giomodule.cache`, default implementation selection via env vars, setuid safety checks, platform-specific module-dir logic, extensive `g_type_ensure()` for built-ins.
- **Dependencies:** GModule, GObject type system, many backend-specific headers, platform APIs (Windows `DllMain`, macOS `dladdr`).
- **Integration role:** Central registry/loader for pluggable backends (VFS, TLS, proxy, monitors, notifications, settings, etc.).
- **Risks:** Concurrency and caching complexity; environment-variable overrides can misconfigure defaults; lazy-load correctness depends on cache freshness and module naming conventions.
- **Study notes:** Security-sensitive behavior: setuid path suppresses user-controlled module dirs and `GIO_EXTRA_MODULES`.

## FILE: `sources/desktop/glib/gio/giomodule.h`
- **Purpose:** Public API for module loading/scanning and extension-point management.
- **Important symbols/config:** `GIOModuleScope` APIs, module load/scan APIs, extension-point register/lookup/implement APIs, required module entrypoint symbols (`g_io_module_load/unload/query`) plus new per-module symbol naming guidance since 2.56.
- **Dependencies:** `giotypes.h`, `gmodule.h`.
- **Integration role:** Contract for both module consumers and module implementers.
- **Risks:** Static builds can hit symbol clashes if legacy generic entrypoint names are used.
- **Study notes:** `g_io_module_query()` enables lazy load cache generation (`gio-querymodules`).

## FILE: `sources/desktop/glib/gio/gioprivate.h`
- **Purpose:** Internal helpers and portability constants shared within GIO.
- **Important symbols/config:** Async-via-thread capability probes for streams, socket remote-address cache setter, `G_IOV_MAX` fallback logic + `G_STATIC_ASSERT (G_IOV_MAX <= G_MAXINT)`.
- **Dependencies:** stream/socket internal headers and system `IOV_MAX`/`UIO_MAXIOV`.
- **Integration role:** Supports internal async strategy decisions and vectored-I/O bounds.
- **Risks:** Wrong `G_IOV_MAX` can cause runtime failures or truncation assumptions.
- **Study notes:** macOS explicit fallback (`512`) documents header inconsistency.

## FILE: `sources/desktop/glib/gio/gioscheduler.c`
- **Purpose:** Legacy IO job scheduler (deprecated) built on top of `GTask`/threads.
- **Important symbols/config:** `GIOSchedulerJob` struct, `g_io_scheduler_push_job()`, cancel-all, sync/async mainloop dispatch helpers (`*_send_to_mainloop*`), active job tracking with global lock/list.
- **Dependencies:** `GCancellable`, `GTask`, `GMainContext`, `GSource`.
- **Integration role:** Backward-compat layer for pre-`GTask` async patterns.
- **Risks:** Global cancellation can affect unrelated library users; sync mainloop proxy can block worker threads; deprecated API still needs correctness.
- **Study notes:** Uses `g_task_run_in_thread()` internally; migration target is `GThreadPool`/`g_main_context_invoke()`.

## FILE: `sources/desktop/glib/gio/gioscheduler.h`
- **Purpose:** Public declarations for deprecated scheduler API.
- **Important symbols/config:** Deprecation annotations (`GIO_DEPRECATED_IN_2_36*`) and migration hints.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Keeps source compatibility while steering users to modern async APIs.
- **Risks:** Continued use increases maintenance burden and semantic surprises.
- **Study notes:** Header is mostly transition surface.

## FILE: `sources/desktop/glib/gio/giostream.c`
- **Purpose:** Base implementation for duplex streams (`GIOStream`) including close semantics and bidirectional splice.
- **Important symbols/config:** Private flags `closed`/`pending`; property exposure (`closed`, `input-stream`, `output-stream`); sync/async close with fallback threading; pending-operation guards; `g_io_stream_splice_async()` coordination via `SpliceContext`.
- **Dependencies:** `GInputStream`, `GOutputStream`, `GTask`, private async-capability probes.
- **Integration role:** Shared behavior foundation for concrete stream types (socket/file/TLS wrappers).
- **Risks:** Reentrancy/pending-state rules are strict; cancellation/error precedence logic in splice/close is nuanced and easy to break.
- **Study notes:** Designed to allow simultaneous read+write, but disallows overlapping stream-level operations.

## FILE: `sources/desktop/glib/gio/giostream.h`
- **Purpose:** Public class/API definition for `GIOStream`.
- **Important symbols/config:** Class vfuncs (`get_input_stream`, `get_output_stream`, `close_*`), lifecycle APIs, splice APIs, pending-state APIs.
- **Dependencies:** core GIO stream/cancellable/error headers.
- **Integration role:** Main contract for implementing/customizing duplex stream types.
- **Risks:** Subclasses overriding one async close vfunc must keep trio consistent with base expectations.
- **Study notes:** Includes reserved vfunc padding for ABI evolution.

## FILE: `sources/desktop/glib/gio/giotypes.h`
- **Purpose:** Central forward declarations, callback typedefs, and lightweight data structs across GIO.
- **Important symbols/config:** Opaque type declarations, async callback types, IO scheduler/job func typedef, scatter/gather structs (`GInputVector`, `GOutputVector`, `GInputMessage`, `GOutputMessage`), D-Bus proxy type func.
- **Dependencies:** `gioenums.h` and GLib core types.
- **Integration role:** Minimizes include coupling and standardizes callback/data signatures.
- **Risks:** Signature changes are high-impact ABI breaks; deprecated typedefs remain for compatibility.
- **Study notes:** `GInputMessage`/`GOutputMessage` map closely to POSIX message-header semantics.

## FILE: `sources/desktop/glib/gio/giounix-private.c`
- **Purpose:** Internal UNIX helper to determine whether an FD is genuinely pollable.
- **Important symbols/config:** `_g_fd_is_pollable()`, OS-specific strategies: Linux `epoll_ctl(ADD)` probe, BSD/macOS `kqueue` probe with regular-file special case, fallback excludes regular files; EINTR-safe retry macro.
- **Dependencies:** UNIX syscalls (`epoll`, `kqueue`, `fstat`, `close`) and feature macros.
- **Integration role:** Supports correct async/poll behavior selection in stream/socket internals.
- **Risks:** Pollability detection is inherently platform-fragile; fallback path can misclassify devices (noted in comments).
- **Study notes:** Rich inline rationale documents why older `lseek()` heuristic was incorrect.

## FILE: `sources/desktop/glib/gio/giounix-private.h`
- **Purpose:** Private declaration for UNIX pollability helper.
- **Important symbols/config:** `gboolean _g_fd_is_pollable (int fd);`
- **Dependencies:** private `gio.h` include.
- **Integration role:** Internal contract consumed by UNIX-specific I/O code.
- **Risks:** Private API only; no external stability guarantees.
- **Study notes:** Minimal header, single responsibility.

## FILE: `sources/desktop/glib/gio/giowin32-afunix.h`
- **Purpose:** Windows compatibility shim for AF_UNIX definitions when SDK headers lack them.
- **Important symbols/config:** Fallback `UNIX_PATH_MAX`, `sockaddr_un` typedef, `SIO_AF_UNIX_GETPEERPID`.
- **Dependencies:** `<afunix.h>` if available, otherwise winsock types/macros.
- **Integration role:** Enables AF_UNIX-related features to build across varying Windows toolchains.
- **Risks:** Divergence from system headers can cause ABI/layout mismatches if definitions differ.
- **Study notes:** Guards narrowly to only fill missing pieces.

## FILE: `sources/desktop/glib/gio/giowin32-priv.h`
- **Purpose:** Private Win32 helper declarations.
- **Important symbols/config:** `g_win32_input_stream_new_from_fd()`, `g_win32_output_stream_new_from_fd()`, `gio_win32_appinfo_init()`.
- **Dependencies:** Win32 stream internal headers.
- **Integration role:** Bridges Win32 handles/FD plumbing and appinfo initialization into GIO internals.
- **Risks:** Private boundary; misuse can bypass public API invariants.
- **Study notes:** Used by Windows-specific initialization paths in `giomodule.c`.

## FILE: `sources/desktop/glib/gio/giowin32-private.c`
- **Purpose:** Internal UTF-16/command-line parsing utilities for Windows app launching/association logic.
- **Important symbols/config:** UTF-16 helpers (`g_utf16_len`, duplication/search), basename finders (UTF-16/UTF-8), `_g_win32_parse_filename()`, `_g_win32_extract_executable()` including special `rundll32.exe` parsing, `_g_win32_fixup_broken_microsoft_rundll_commandline()`.
- **Dependencies:** GLib UTF conversion/casefold/memory helpers; Windows command-line conventions.
- **Integration role:** Normalizes executable extraction from registry command strings for `GAppInfo` behavior.
- **Risks:** Windows quoting/comma rules are complex; parser mistakes can misidentify executable/function or break invocation.
- **Study notes:** Extensive comments capture non-obvious `rundll32` edge cases and workaround rationale.

## FILE: `sources/desktop/glib/gio/giptosmessage.c`
- **Purpose:** Implements `GIPTosMessage`, a `GSocketControlMessage` for IPv4 ToS byte (DSCP + ECN).
- **Important symbols/config:** Overrides `get_size/get_level/get_type/serialize/deserialize`; constructor `g_ip_tos_message_new(dscp, ecn)` packs `(dscp << 2) | ecn`; accessors split DSCP/ECN.
- **Dependencies:** socket control message base class, networking constants `IPPROTO_IP`/`IP_TOS`, `GEcnCodePoint`.
- **Integration role:** Control-message path for receiving/exposing per-packet IPv4 ToS metadata.
- **Risks:** No explicit DSCP range validation; caller can pass out-of-range `dscp` and silently truncate.
- **Study notes:** Documented as receive-focused; sending ToS should use socket option `IP_TOS`.

## FILE: `sources/desktop/glib/gio/giptosmessage.h`
- **Purpose:** Public API declaration for `GIPTosMessage` (since 2.88).
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructor and DSCP/ECN getters, availability macros.
- **Dependencies:** `gsocketcontrolmessage.h` and enums (`GEcnCodePoint` via broader gio headers).
- **Integration role:** Exposes typed access to IPv4 ToS control messages for applications and bindings.
- **Risks:** Version-gated API; consumers need compile/runtime guards for older GLib.
- **Study notes:** Final type with small, focused surface.

