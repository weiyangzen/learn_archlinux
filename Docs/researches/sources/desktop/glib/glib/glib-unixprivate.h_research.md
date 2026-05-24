# Research: sources/desktop/glib/glib/glib-unixprivate.h

Source group: `group-009836-c950223fe856`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/glib/glib-init.h`
- Purpose: Internal initialization header for core GLib startup and log state.
- Important symbols/configuration: `g_log_always_fatal`, `g_log_msg_prefix`, `glib_init()`, `g_quark_init()`, `g_error_init()`. `#ifdef G_OS_WIN32` adds Win32-only startup/teardown helpers and fd/socket helpers.
- Dependencies: `gmessages.h`; Win32 path depends on `<windows.h>` and GLib Win32 types.
- Integration role: Shared internal contract for bootstrap ordering across GLib internals and Win32 runtime hooks.
- Risks: Global init ordering and platform-conditional symbol availability can break if called at wrong time or from wrong platform build.
- Study notes: Track where `glib_init()` is invoked transitively (notably via private vtable).

## FILE: `sources/desktop/glib/glib/glib-object.h`
- Purpose: Umbrella public include for the full GObject API surface.
- Important symbols/configuration: Defines `__GLIB_GOBJECT_H_INSIDE__` during includes; aggregates binding, type, signal, param, value, and autocleanup headers.
- Dependencies: Entire `gobject/*` module set.
- Integration role: Single-entry include point for applications using object/type/signal systems.
- Risks: Include-order assumptions; private/public boundary is controlled via the `_INSIDE__` macro.
- Study notes: Compare with `glib.h` umbrella style; this file is mostly API aggregation, not logic.

## FILE: `sources/desktop/glib/glib/glib-private.c`
- Purpose: Implements internal cross-library private API dispatch table and Win32 invalid-parameter-handler shims.
- Important symbols/configuration: `glib__private__()` returns static `GLibPrivateVTable`; `g_win32_push_empty_invalid_parameter_handler()` / `...pop...`; `USE_INVALID_PARAMETER_HANDLER` gates CRT behavior.
- Dependencies: `glib-private.h`, `glib-init.h`, `gutilsprivate.h`, `gdatasetprivate.h`, optional `<crtdbg.h>`.
- Integration role: Central bridge so `glib`, `gobject`, and `gio` can call shared private internals without exporting each symbol directly.
- Risks: VTable field order must stay synchronized with `glib-private.h`; Win32 handler push/pop mismatches can corrupt runtime error handling.
- Study notes: Any new private function should be added in both struct definition and initializer in exact order.

## FILE: `sources/desktop/glib/glib/glib-private.h`
- Purpose: Internal shared header for GLib/GObject/GIO private APIs, sanitizer helpers, and private vtable ABI.
- Important symbols/configuration: `G_SIGNEDNESS_OF`, `G_CONTAINER_OF`, leak-sanitizer helpers (`g_ignore_leak`, `g_begin_ignore_leaks`), `GLibPrivateVTable`, `GLIB_PRIVATE_CALL`, `GLIB_DEFAULT_LOCALE`, Win32 invalid parameter handler struct.
- Dependencies: Public `glib.h` plus private headers (`gwakeup.h`, `gstdioprivate.h`, `gdatasetprivate.h`); optional sanitizer interfaces and weak symbols.
- Integration role: Defines the private cross-component contract and platform/compiler adaptation points.
- Risks: Internal ABI fragility in `GLibPrivateVTable`; sanitizer weak-symbol logic is platform/compiler-sensitive; private macros can bypass type safety.
- Study notes: Treat this as private ABI: structural changes require coordinated updates in all users.

## FILE: `sources/desktop/glib/glib/glib-typeof.h`
- Purpose: Provides private `glib_typeof()` compatibility macro across C/C++ compilers.
- Important symbols/configuration: `glib_typeof(t)` resolves to `__typeof__` for GCC/Clang C builds, or C++11 `decltype` + `remove_reference` for supported C++/version gate.
- Dependencies: `gversionmacros.h`, compiler feature macros from GLib.
- Integration role: Centralizes compiler-feature branching so call sites stay simple.
- Risks: Behavior differences between `__typeof__` and `decltype` (especially references/constness) are partly normalized but still subtle.
- Study notes: Used as private helper; verify min-version gates when raising supported compiler baselines.

## FILE: `sources/desktop/glib/glib/glib-unix.c`
- Purpose: UNIX-specific implementation for fd utilities, signal/event-loop integration, passwd lookup, close-range portability, and fd-to-path querying.
- Important symbols/configuration: `g_unix_open_pipe`, `g_unix_set_fd_nonblocking`, `g_unix_signal_*`, `g_unix_fd_*`, `g_unix_get_passwd_entry`, `g_fdwalk_set_cloexec`, `g_closefrom`, `g_unix_fd_query_path`; heavy `#if` per OS/kernel feature (`close_range`, `/proc`, `F_CLOSEM`, etc.).
- Dependencies: `glib-unix.h`, `glib-unixprivate.h`, `gmain-internal.h`, POSIX headers, OS-specific headers/macros.
- Integration role: Connects GLib main-loop primitives to UNIX signals/fds and provides portable process/fd hygiene for spawn/fork/exec flows.
- Risks: Async-signal-safety constraints are strict; fallback fd-walk paths can be slow or platform-fragile; incorrect flag handling can leak fds across exec.
- Study notes: Focus on the fallback hierarchy (`close_range` → native APIs → safe fdwalk) and documented safety assumptions.

## FILE: `sources/desktop/glib/glib/glib-unix.h`
- Purpose: Public UNIX API declarations for GLib fd/signal/pipe helpers.
- Important symbols/configuration: `G_UNIX_ERROR`, `GUnixFDSourceFunc`, `GUnixPipe`, `GUnixPipeEnd`, `G_UNIX_PIPE_INIT`, inline helpers (`g_unix_pipe_open/get/steal/close/clear`), `g_closefrom`, `g_fdwalk_set_cloexec`, `g_unix_fd_query_path`.
- Dependencies: UNIX libc headers, `glib.h`, `glib/gstdio.h`; guarded by `#ifndef G_OS_UNIX`.
- Integration role: Public stable API surface wrapping lower-level implementations in `glib-unix.c`.
- Risks: Inline helpers preserve/alter `errno` in specific ways; callers must honor ownership rules for stolen vs borrowed fds.
- Study notes: Version annotations (`GLIB_AVAILABLE_IN_*`) are key for downstream compatibility decisions.

## FILE: `sources/desktop/glib/glib/glib-unixprivate.h`
- Purpose: Private inline helper for opening pipes with optional `CLOEXEC` and nonblocking semantics.
- Important symbols/configuration: `g_unix_open_pipe_internal()`; prefers `pipe2()` (atomic flags), falls back to `pipe()` + `fcntl()`.
- Dependencies: `config.h`, `gmacros.h`, `gtypes.h`, POSIX fd headers.
- Integration role: Shared low-level primitive used by public UNIX pipe API.
- Risks: Fallback path is non-atomic versus `pipe2()`; partial setup failure cleanup correctness is critical.
- Study notes: Good reference for robust fd creation + rollback pattern.

## FILE: `sources/desktop/glib/glib/glib.h`
- Purpose: Main public umbrella header for core GLib APIs.
- Important symbols/configuration: Sets `__GLIB_H_INSIDE__`, includes nearly all core module headers, conditionally includes `gwin32.h`, deprecated headers, autocleanup and typeof helpers.
- Dependencies: Entire GLib header graph.
- Integration role: Canonical include for most GLib consumers.
- Risks: Broad include increases compile surface; include-guard/macro discipline is essential.
- Study notes: Serves as include policy root used by many “only include via glib.h” checks.

## FILE: `sources/desktop/glib/glib/glib.stp.in`
- Purpose: SystemTap script template exposing GLib tracepoints as user-facing probes.
- Important symbols/configuration: Template vars `@LT_CURRENT@`, `@LT_REVISION@`, `@ABS_GLIB_RUNTIME_LIBDIR@`; probe aliases for memory, main loop, source lifecycle, threads, variants, quarks.
- Dependencies: Runtime marks compiled into `libglib-2.0` and matching generated probe headers.
- Integration role: Observability layer mapping low-level trace marks into stable-ish probe names/fields.
- Risks: Tight coupling to library SONAME/versioned path and probe argument ordering; template mismatch breaks tracing.
- Study notes: Compare probe names here with `glib_probes.d` and trace macro callsites.

## FILE: `sources/desktop/glib/glib/glib_gdb.py`
- Purpose: GDB Python pretty-printers and helper command for common GLib containers.
- Important symbols/configuration: `pretty_printer_lookup`, `GListPrinter`, `GHashPrinter`, `g_quark_to_string`, custom `gforeach` command.
- Dependencies: `gdb` Python API and debug symbols/variable names in target (`quarks`/`g_quarks`, hash internals).
- Integration role: Developer tooling for debugging GLib data structures interactively.
- Risks: Internal symbol/name/layout assumptions can break with optimization or version changes; command parsing is minimal.
- Study notes: Useful for understanding container internals (hash storage, list node shape) from debugger perspective.

## FILE: `sources/desktop/glib/glib/glib_probes.d`
- Purpose: DTrace/SystemTap provider definition of GLib probe signatures.
- Important symbols/configuration: `provider glib { probe ... }` declarations for mem/slice/main/source/thread/rcbox/variant events.
- Dependencies: Probe tooling chain that generates consumable headers/objects.
- Integration role: Source of truth for probe names and argument ABI.
- Risks: Signature drift vs emitting code or `.stp` expectations causes tracing breakage.
- Study notes: Verify consistency across `glib_trace.h`, generated `glib_probes.h`, and probe emission callsites.

## FILE: `sources/desktop/glib/glib/glib_trace.h`
- Purpose: Compile-time wrapper for trace probe emission.
- Important symbols/configuration: Requires `config.h` (`SIZEOF_CHAR` check); `TRACE(probe)` expands to probe call only when `HAVE_DTRACE` and not static analyzer.
- Dependencies: Generated `glib_probes.h` when tracing enabled.
- Integration role: Keeps callsites uniform and no-op when tracing unavailable.
- Risks: Missing `config.h` include order breaks compilation; macro no-op may hide probe expectations in non-DTrace builds.
- Study notes: Simple but central switch controlling all instrumentation overhead.

## FILE: `sources/desktop/glib/glib/glibconfig.h.in`
- Purpose: Meson template for generated `glibconfig.h` with platform/compiler ABI facts.
- Important symbols/configuration: Fundamental typedef sizes, format modifiers, endian transforms, pointer/int conversion macros, thread model macros, OS constants, feature defines (`G_ATOMIC_LOCK_FREE`, `G_HAVE_FREE_SIZED`, etc.).
- Dependencies: Meson substitution variables and build-time platform probing.
- Integration role: Core ABI contract consumed by essentially all GLib headers/sources.
- Risks: Incorrect generation causes widespread ABI/API mismatch and subtle runtime bugs.
- Study notes: Treat generated output as canonical per-build target; template explains portability strategy.

## FILE: `sources/desktop/glib/glib/glibintl.h`
- Purpose: Internal i18n helper macros and gettext wrappers.
- Important symbols/configuration: `glib_gettext`, `glib_pgettext`, `_`, `P_`, `C_`, `N_`, `I_`; `ENABLE_NLS` split for translated vs passthrough behavior.
- Dependencies: `libintl.h` when NLS enabled; GLib string intern API.
- Integration role: Standardizes translation-marking macros across GLib sources.
- Risks: Macro semantics differ significantly when NLS disabled; context macro `C_` depends on separator convention.
- Study notes: `I_()` is a non-translation string intern marker, easy to confuse with gettext markers.

## FILE: `sources/desktop/glib/glib/glist.c`
- Purpose: Implementation of doubly-linked list container (`GList`) operations.
- Important symbols/configuration: Allocation via slice allocator macros; mutation/search/copy/sort APIs; internal `_g_list_remove_link`, merge-sort helpers, `g_clear_list` function form.
- Dependencies: `glist.h`, `gslice.h`, `gmessages.h`, `gtestutils.h`.
- Integration role: Foundational container utility used broadly across GLib and consumers.
- Risks: O(n) behavior in common ops (`append`, `length`, `nth`) can surprise; corruption warnings rely on local consistency checks only; ownership/data lifetime is caller-managed.
- Study notes: Stable merge sort implementation and remove-link semantics are key behavior anchors.

## FILE: `sources/desktop/glib/glib/glist.h`
- Purpose: Public API and type definition for `GList`.
- Important symbols/configuration: `struct _GList`, full function prototypes, versioned additions (`g_list_copy_deep`, `g_list_insert_before_link`, `g_clear_list`), convenience macros `g_list_next/previous`.
- Dependencies: `gmem.h`, `gnode.h`, GLib core macro/version system.
- Integration role: User-facing contract corresponding to `glist.c` implementation.
- Risks: Many functions return possibly new head; misuse causes stale head pointers and leaks.
- Study notes: Macro `g_clear_list` is in-header fast path; function form exists for ABI and macro edge cases.

## FILE: `sources/desktop/glib/glib/gmacros.h`
- Purpose: Central macro/portability layer for compiler features, attributes, language standards, inline/autoptr utilities, deprecation, assertions, and common helpers.
- Important symbols/configuration: Version checks (`G_C_STD_CHECK_VERSION`, `G_CXX_STD_CHECK_VERSION`), attribute wrappers (`G_GNUC_*`, `G_NO_INLINE`, `G_ALWAYS_INLINE`), branching hints (`G_LIKELY`), cleanup/autoptr machinery, static assertions, struct-offsetof helpers.
- Dependencies: Only `<stddef.h>` plus compiler builtins/macros; intentionally independent from `glibconfig.h`.
- Integration role: Foundational header that enables portable declarations across all GLib headers.
- Risks: Macro complexity can produce compiler-specific edge behavior; subtle differences in attributes/standards can alter ABI warnings and optimizations.
- Study notes: This file explains most GLib portability patterns; understanding it clarifies many downstream header idioms.

## FILE: `sources/desktop/glib/glib/gmain-internal.h`
- Purpose: Private main-loop internal declaration header.
- Important symbols/configuration: Declares `_g_main_create_unix_signal_watch(int signum)`; guarded by `GLIB_COMPILATION`.
- Dependencies: `gmain.h`.
- Integration role: Internal bridge used by UNIX signal wrappers (`g_unix_signal_source_new`) to hook into main-loop internals.
- Risks: Private API only; external use is explicitly blocked and unstable.
- Study notes: Minimal header but important coupling point between public UNIX API and private main context implementation.

