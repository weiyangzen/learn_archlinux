# Research: sources/desktop/glib/docs/reference/glib/threads-deprecated.md

Source group: `group-009745-8d933b470858`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/docs/reference/glib/resources.md`
- **Purpose:** Contributor-facing support policy: where to file bugs/features/docs issues and where to discuss ideas/questions.
- **Important symbols/configuration:** GitLab issue tracker and merge requests; Discourse `glib` tag; LGPL contribution requirement.
- **Dependencies:** GNOME GitLab workflow; GNOME Discourse process.
- **Integration role:** Governance/triage entrypoint for GLib development, separate from API docs.
- **Risks:** Users may misuse issue tracker for general help instead of actionable issues; mailing-list-style discussion without MR can lose work.
- **Study notes:** Treat as process documentation, not runtime behavior.

## `sources/desktop/glib/docs/reference/glib/running.md`
- **Purpose:** Runtime operations guide for GLib apps: env vars, locale behavior, debugger integration, tracing/profiling hooks.
- **Important symbols/configuration:** `G_DEBUG`, `G_MESSAGES_DEBUG`, `G_MESSAGES_PREFIXED`, `G_FILENAME_ENCODING`, `G_BROKEN_FILENAMES`, `G_ENABLE_DIAGNOSTIC`, Windows-only `G_DEBUGGER`/`G_VEH_CATCH`, deprecated/ignored `G_SLICE` (ignored since 2.76), `setlocale(LC_ALL, "")`.
- **Dependencies:** libc locale/env semantics, XDG Base Directory spec, GDB Python auto-load support, SystemTap probe files, GModule/GDateTime internals.
- **Integration role:** Central operator handbook for diagnosing behavior without code changes.
- **Risks:** Env toggles can alter crash behavior/log volume/perf; filename/locale overrides can hide encoding bugs; Windows debugger handler has ASCII-only constraints.
- **Study notes:** Map each env var to affected subsystem (logging, memory, module loader, timezone, crash handling) for faster troubleshooting.

## `sources/desktop/glib/docs/reference/glib/shell.md`
- **Purpose:** Documents GLib shell-string helpers for quoting/unquoting/argv parsing.
- **Important symbols/configuration:** `GLib.shell_quote`, `GLib.shell_unquote`, `GLib.shell_parse_argv`.
- **Dependencies:** POSIX shell (`/bin/sh`) parsing conventions.
- **Integration role:** Safer string-command handling layer used before process spawning.
- **Risks:** Explicitly not a perfect shell emulation; corner cases may differ from real shells.
- **Study notes:** Prefer argv-based spawn APIs when possible; use these helpers only when command-line text is unavoidable.

## `sources/desktop/glib/docs/reference/glib/spawn.md`
- **Purpose:** Explains GLib process creation APIs and lifecycle handling.
- **Important symbols/configuration:** `g_spawn_*` family, sync/async variants, `g_spawn_command_line_*`, `G_SPAWN_DO_NOT_REAP_CHILD`, `g_child_watch_add()`, `g_spawn_close_pid()`, `g_spawn_check_wait_status()`.
- **Dependencies:** Unix process model (`fork`/`exec`); GIO `GSubprocess` as higher-level alternative.
- **Integration role:** Lower-level process orchestration surface in GLib core; bridges to main loop via child watches.
- **Risks:** Using `G_SPAWN_DO_NOT_REAP_CHILD` without watch/close handling causes zombie processes; command-line variants inherit quoting/parsing pitfalls.
- **Study notes:** Prefer `GSubprocess` for new code unless low-level fd/process control is required.

## `sources/desktop/glib/docs/reference/glib/string-utils.md`
- **Purpose:** Index and guidance for GLib string APIs (copying, formatting, ASCII/UTF-8 helpers, parsing, arrays).
- **Important symbols/configuration:** `glib/gprintf.h` requirement for GLib printf variants; `%Ns` UTF-8 precision pitfall; `G_*_FORMAT` macros for portable formatting; `set_str*`/`set_strv*` helpers.
- **Dependencies:** libc formatting semantics; GLib basic type format macros (`types.html` linkage).
- **Integration role:** Foundational utility layer widely reused across GLib/GObject/GIO consumers.
- **Risks:** Byte-count precision with UTF-8 can truncate code points; mixing platform `%` specifiers instead of GLib/standard macros harms portability.
- **Study notes:** Distinguish ASCII-only helpers from Unicode-aware APIs; audit older code for deprecated functions listed here.

## `sources/desktop/glib/docs/reference/glib/testing.md`
- **Purpose:** Unit test framework overview (`g_test_*`) with fixture patterns and build-system integration.
- **Important symbols/configuration:** `g_test_add_func`, `g_test_add`, `g_test_init`, `g_test_run`, rich assert macros (`g_assert_cmp*`), `G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, TAP protocol.
- **Dependencies:** Locale init (`setlocale`) in examples; Meson `test()` and Automake TAP harness.
- **Integration role:** Standardized testing layer for GLib-based C projects and CI harnesses.
- **Risks:** Using `g_assert()` in tests can be compiled out with `G_DISABLE_ASSERT`; fixture misuse can introduce hidden state coupling.
- **Study notes:** Prefer comparison-specific asserts for diagnosability; keep fixtures per-test fresh as recommended.

## `sources/desktop/glib/docs/reference/glib/threads-deprecated.md`
- **Purpose:** Catalog of obsolete thread APIs kept for legacy code understanding.
- **Important symbols/configuration:** Deprecated `GThread` init/creation paths, static lock types (`GStaticMutex`, etc.), dynamically allocated lock APIs (`g_mutex_new/free`, etc.).
- **Dependencies:** Historical GLib threading model prior to modern auto-init/thread primitives.
- **Integration role:** Migration reference to avoid introducing legacy constructs.
- **Risks:** New code using these APIs inherits deprecation and potential maintenance burden.
- **Study notes:** Use as a “do not use in new code” checklist during refactors.

## `sources/desktop/glib/docs/reference/glib/threads.md`
- **Purpose:** Core threading model and best practices for GLib applications.
- **Important symbols/configuration:** `GMutex`, `GRecMutex`, `GRWLock`, `GCond`, `GPrivate`, `GOnce`, `g_thread_new()`, `GThreadPool`, `g_task_run_in_thread()`, auto-init since 2.32.
- **Dependencies:** POSIX/threaded-UNIX caveats (`setenv`, `setlocale`, `fork`, `daemon`), GLib/GIO internal thread usage.
- **Integration role:** Architectural guidance for safe concurrent design across GLib/GIO.
- **Risks:** Assuming single-threaded execution is unsafe; shared-structure access needs explicit locking (except `GMainLoop`, `GAsyncQueue`); `fork()` in multithreaded state is hazardous.
- **Study notes:** Prefer async APIs over manual threads for single operations; pool/task abstractions often beat raw `GThread`.

## `sources/desktop/glib/docs/reference/glib/types.md`
- **Purpose:** Canonical reference for GLib primitive types, limits, and format macros.
- **Important symbols/configuration:** Type families (`gboolean`, fixed-width ints, `gsize/gssize/goffset/gintptr/guintptr`), min/max macros, `G_*_FORMAT`/`G_*_MODIFIER`, constant macros.
- **Dependencies:** C99/POSIX type system and `printf`/`scanf` portability constraints.
- **Integration role:** ABI and portability backbone for GLib public APIs and cross-platform code.
- **Risks:** Confusing “same size” with “same C type” can cause warnings/ABI/C++ mangling issues; wrong format macros can break parsing/printing portability.
- **Study notes:** Key theme is API consistency vs modern standard types: prefer standard types in new APIs, keep historical GLib types in existing interfaces.

## `sources/desktop/glib/docs/reference/glib/unicode.md`
- **Purpose:** High-level map of GLib Unicode capabilities and supported Unicode-data versions.
- **Important symbols/configuration:** UTF-8/UTF-16/UCS-4 conversion, normalization, collation, character classification/case APIs; version history up to Unicode 15.0 in GLib 2.76.
- **Dependencies:** Unicode Character Database from unicode.org.
- **Integration role:** Compatibility statement for text behavior across GLib releases.
- **Risks:** Version-dependent Unicode behavior can affect normalization/collation/test expectations; one listed entry (`Unicode 11.10`) appears likely inconsistent and should be verified.
- **Study notes:** When debugging text differences across systems, check GLib release and corresponding Unicode table version first.

## `sources/desktop/glib/docs/reference/glib/unix.md`
- **Purpose:** Unix-only utility surface in GLib.
- **Important symbols/configuration:** Requires explicit `glib-unix.h`; fd APIs (`open_pipe`, `set_fd_nonblocking`, `fd_query_path`), signal sources, polling sources, passwd lookup, `GLibUnix.Pipe` inline helpers.
- **Dependencies:** Unix file descriptors/signals/polling/user DB semantics; `G_OS_UNIX` conditional portability boundary.
- **Integration role:** Platform-specific bridge used by higher-level code that targets Unix behavior.
- **Risks:** Non-portable by design; accidental use in cross-platform code paths can break Windows builds.
- **Study notes:** Keep usage behind platform guards and isolate in OS-adapter layers.

## `sources/desktop/glib/docs/reference/glib/uuid.md`
- **Purpose:** Introduces UUID support in GLib and basic API entrypoints.
- **Important symbols/configuration:** `GLib.uuid_string_is_valid`, `GLib.uuid_string_random`; RFC 4122 framing; v4 random UUID emphasis.
- **Dependencies:** UUID textual/binary conventions per RFC 4122.
- **Integration role:** Small utility module for identifier generation/validation in app and protocol code.
- **Risks:** “Random unique” semantics are probabilistic; do not treat as cryptographic proof of uniqueness.
- **Study notes:** Added in GLib 2.52, so older platform baselines may lack it.

## `sources/desktop/glib/docs/reference/glib/version.md`
- **Purpose:** Compile-time and runtime GLib version gating/deprecation policy.
- **Important symbols/configuration:** Runtime vars (`glib_major_version` etc.), `GLib.check_version`, compile-time macros (`GLIB_VERSION_MIN_REQUIRED`, `GLIB_VERSION_MAX_ALLOWED`, `GLIB_VERSION_*`, `GLIB_DISABLE_DEPRECATION_WARNINGS`, `GLIB_VERSION_CUR_STABLE`).
- **Dependencies:** Build-system macro injection (Meson example).
- **Integration role:** Controls API visibility/warnings and compatibility targeting in consumer projects.
- **Risks:** Misconfigured min/max macros can hide deprecations or allow accidental use of too-new APIs; note naming consistency around `ENCODE_VERSION` vs `G_ENCODE_VERSION` should be verified in headers.
- **Study notes:** Treat this as policy glue between source compatibility and release baselines.

## `sources/desktop/glib/docs/reference/glib/warnings.md`
- **Purpose:** Error-reporting/assertion semantics for API contracts and CLI messaging.
- **Important symbols/configuration:** Precondition macros (`g_return_*`, `g_warn_if_*`), output APIs (`g_print`, `g_printerr`, `g_message`, `g_log`), handler overrides, debug helpers (`g_on_error_*`, `G_BREAKPOINT`).
- **Dependencies:** libc `assert`, locale/console charset behavior, log handler plumbing.
- **Integration role:** Central guidance for defensive programming and diagnostics in GLib-style code.
- **Risks:** Failing preconditions leaves program in undefined state; misuse of print vs log APIs can route messages unexpectedly; encoding conversion can replace unsupported chars with `?`.
- **Study notes:** In tests, pair with testing docs to avoid conflating contract assertions with test assertions.

## `sources/desktop/glib/docs/reference/glib/windows.md`
- **Purpose:** Windows-specific compatibility helpers and Unix-emulation-adjacent APIs.
- **Important symbols/configuration:** Version detection, command-line/locale helpers, installation-directory discovery, UTF-8 filename conversion, capability macros (`HAVE_WIDECHAR_API`, `IS_NT_BASED`), deprecated `WIN32_DLLMAIN_FOR_DLL_NAME`.
- **Dependencies:** Win32 platform APIs and GLibWin32 namespace.
- **Integration role:** OS-adaptation layer for GLib consumers targeting native Windows.
- **Risks:** Can encourage partial POSIX emulation assumptions; portability requires separating Windows-specific code from generic paths.
- **Study notes:** Prefer explicit platform abstraction boundaries; treat deprecated DLL main helper as legacy-only.

