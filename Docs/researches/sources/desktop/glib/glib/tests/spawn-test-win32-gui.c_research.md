# Research: sources/desktop/glib/glib/tests/spawn-test-win32-gui.c

Source group: `group-009888-a4603832bf83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/glib/glib/tests/spawn-path-search.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/spawn-path-search.c)
- Purpose: Validates `g_spawn_sync()` executable resolution semantics for `G_SPAWN_SEARCH_PATH`, `G_SPAWN_SEARCH_PATH_FROM_ENVP`, their precedence, and PATH fallback behavior.
- Important symbols/config: `skip_win32()`, `test_do_not_search()`, `test_search_path_*()` variants, and heap-allocation stress in `test_search_path_heap_allocation()` (forces >4000-byte path/argv buffers).
- Dependencies: GLib spawn/test APIs, Unix `wait` macros, helper binaries (`spawn-path-search-helper`, `spawn-test-helper`) and build-tree paths via `g_test_build_filename()`.
- Integration role: Regression suite for `gspawn.c` path lookup rules and flag precedence contract.
- Risks: Environment-sensitive (PATH contents, `/usr/bin` collisions), skipped on Win32, and assertions depend on helper stderr strings and specific exit codes.
- Study notes: Read alongside `spawn-path-search-helper` and `gspawn.c` to map each flag combination to actual resolver codepaths.

## FILE: [sources/desktop/glib/glib/tests/spawn-singlethread.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/spawn-singlethread.c)
- Purpose: Exercises spawn APIs in a single-threaded harness with async watches, pipe I/O, fd mapping, quoting/escaping, and error propagation.
- Important symbols/config: `SpawnAsyncMultithreadedData`, callbacks `on_child_exited()`/`on_child_stdout()`, tests for `g_spawn_async_with_fds()`, invalid fd collision (`test_spawn_async_with_invalid_fds()`), and fd-assignment clash regression (`issue #2097`).
- Dependencies: `test-spawn-echo`/`echo-script`, GLib main loop + child watch, Unix/Win32 pipe/socket/fd primitives.
- Integration role: Verifies spawn lifecycle correctness (`DO_NOT_REAP_CHILD`, child watch + pipe drain ordering) and cross-platform argument escaping behavior.
- Risks: Platform line-ending differences (`LINEEND`), fd semantics differ on Win32, and tests rely on helper executable presence in test dir.
- Study notes: Good reference for idiomatic GLib child-watch + `GIOChannel` usage and fd remapping edge cases.

## FILE: [sources/desktop/glib/glib/tests/spawn-test-helper.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/spawn-test-helper.c)
- Purpose: Minimal helper executable used to identify which binary was resolved during spawn path-search tests.
- Important symbols/config: `main()` prints fixed marker text to `stderr` and exits `0`.
- Dependencies: Standard C stdio only.
- Integration role: Acts as the “local/current-dir” resolution target versus alternate helper in PATH subdir.
- Risks: Assertions in other tests are string-literal-coupled to this exact stderr line.
- Study notes: Keep output text stable unless all dependent tests are updated.

## FILE: [sources/desktop/glib/glib/tests/spawn-test-win32-gui.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/spawn-test-win32-gui.c)
- Purpose: Win32 GUI-subsystem spawn helper for testing stdout/stderr capture, argv0 behavior, and pipe-based IPC without console subsystem assumptions.
- Important symbols/config: `WinMain`, command modes (`print_argv0`, default stdout/stderr, `pipes` mode), use of `__argc/__argv` and raw `read`/`write`.
- Dependencies: Win32 headers/APIs, C runtime fd handling, optional Cygwin compatibility blocks.
- Integration role: Backend process for Win32 branches in `spawn-test.c`.
- Risks: Mixed CRT/Win32 fd conversions, command-line parsing assumptions, and fragile behavior if fd args are invalid.
- Study notes: Useful to understand GLib spawn handling of GUI executables and inherited descriptors on Windows.

## FILE: [sources/desktop/glib/glib/tests/spawn-test.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/spawn-test.c)
- Purpose: Broad spawn smoke/regression tests for command-line spawn APIs, sync/async behavior, stdio capture, Windows-specific environment quirks, and Unix stdio-fd closure handling.
- Important symbols/config: `test_spawn_basics()`, Win32 helpers (`parse_environment_string()`, cmd `=X:` env var handling), `test_spawn_stdio_overwrite()` loops over closed/open stdio permutations.
- Dependencies: GLib spawn/shell/env APIs, platform subprocess tools (`/bin/sh`, `sort.exe`), Win32 sockets/console locale/codepage APIs.
- Integration role: Core behavioral contract suite for higher-level spawn convenience APIs (`g_spawn_command_line_*`, `g_spawn_sync`, `g_spawn_async`).
- Risks: High environment sensitivity (locale, shell availability, external `sort` behavior, PATH/tool collisions), plus heavy platform-specific branches.
- Study notes: Key file for understanding GLib’s compatibility workarounds on Win32 and historical bug regressions.

## FILE: [sources/desktop/glib/glib/tests/strfuncs.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/strfuncs.c)
- Purpose: Large conformance/regression suite for GLib string and ASCII/Unicode helpers, parsing, splitting, escaping, transliteration, bounds, deprecated APIs, and newer setter utilities.
- Important symbols/config: macro-generated ctype cross-checks (`FOR_ALL_CTYPE`), numeric parser table `test_data[]`, overflow subprocess tests (`strjoinv_overflow`), locale-sensitive tests (`setlocale()` loops), and memory-boundary stress (`test_bounds()` with mapped file).
- Dependencies: GLib core + private `gutilsprivate.h`, libc locale/ctype/errno/math, external fixture file `4096-random-bytes`.
- Integration role: Protects API contracts for widely used `g_str*` surface area and parser error domains (`G_NUMBER_PARSER_ERROR`).
- Risks: Global locale mutation can affect test ordering; many `g_test_undefined()` branches only run in undefined mode; platform feature differences (MSVC C99 parsing gaps).
- Study notes: Treat as the authoritative behavioral matrix for `gstrfuncs` edge cases and failure-mode expectations.

## FILE: [sources/desktop/glib/glib/tests/string.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/string.c)
- Purpose: Unit/regression coverage for `GString` and `GStringChunk` APIs, including deprecated methods, embedded NUL handling, replacement semantics, ownership-transfer APIs, and overflow traps.
- Important symbols/config: `test_string_replace()` table-driven replacements (including empty-pattern behavior), `g_string_free_and_steal()`, `g_string_new_take()`, `g_string_copy()`, and subprocess overflow check in `test_string_sized_new()`.
- Dependencies: GLib string APIs, varargs formatting paths, subprocess trap machinery.
- Integration role: Ensures core mutable string container behavior remains stable under reallocations, overlap operations, and binary-content use.
- Risks: Some tests depend on warning/assert behavior and may vary with libc formatting strictness.
- Study notes: Best quick reference for semantic differences among append/insert/overwrite/replace and ownership-transfer variants.

## FILE: [sources/desktop/glib/glib/tests/strvbuilder.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/strvbuilder.c)
- Purpose: Focused tests for `GStrvBuilder` lifecycle and result correctness.
- Important symbols/config: `g_strv_builder_add`, `addv`, `add_many`, `take`, `ref/unref`, and `g_strv_builder_unref_to_strv()`.
- Dependencies: GLib `GStrvBuilder` and `g_strv_*` helpers.
- Integration role: Verifies builder-style construction and transfer semantics for string-vector APIs.
- Risks: Low; straightforward API contract checks.
- Study notes: Useful minimal examples for ownership (`add` vs `take`) and terminalization (`end` vs `unref_to_strv`).

## FILE: [sources/desktop/glib/glib/tests/test-printf.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/test-printf.c)
- Purpose: Conformance tests for GLib printf wrappers (`g_snprintf`, `g_printf`, `g_fprintf`, `g_sprintf`, `g_vasprintf`) across format classes, flags, positional args, 64-bit modifiers, truncation, and error handling.
- Important symbols/config: per-specifier tests (`%d/%o/%u/%x/%X/%f/%e/%s/%n`), subprocess-based stdout checks, embedded-NUL output tests, `upper_bound()` for `g_printf_string_upper_bound()`, BSD-conditional skips.
- Dependencies: GLib stdio wrappers, threading + pipes for embedded-NUL streaming test, platform-specific fd mode handling.
- Integration role: Guards portability/compatibility layer behavior versus libc differences and historical Win32 modifier behavior (`ll`).
- Risks: Output-length and exponent formatting vary by platform/libc; tests intentionally account for partial variance.
- Study notes: Strong reference when debugging formatting regressions or validating cross-platform format expectations.

## FILE: [sources/desktop/glib/glib/tests/test-spawn-echo.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/test-spawn-echo.c)
- Purpose: Tiny helper that echoes argv payload (from index 1 onward) without separators.
- Important symbols/config: `main()` loop with `g_print("%s", argv[i])`.
- Dependencies: GLib printing only.
- Integration role: Deterministic child output target for spawn argument-passing tests.
- Risks: Output intentionally concatenated; tests must expect no delimiters/newlines.
- Study notes: Acts as a neutral probe for argument escaping correctness.

## FILE: [sources/desktop/glib/glib/tests/test-spawn-sleep.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/test-spawn-sleep.c)
- Purpose: Simple timing helper that sleeps for N seconds.
- Important symbols/config: `g_usleep (atoi(argv[1]) * G_USEC_PER_SEC)`.
- Dependencies: GLib sleep/time macros, libc `atoi`.
- Integration role: Utility process for timeout/cancellation/ordering tests elsewhere in spawn suite.
- Risks: No argv validation; malformed input maps to `atoi()` behavior.
- Study notes: Keep as intentionally minimal deterministic delay primitive.

## FILE: [sources/desktop/glib/glib/tests/testing-helper.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/testing-helper.c)
- Purpose: Multipurpose helper executable for exercising GLib test framework behaviors (pass/skip/fail/error/incomplete/messages/subprocess stdout/TAP interactions).
- Important symbols/config: command-dispatch on `argv1`, `g_test_set_nonfatal_assertions()`, subprocess trap checks, and special `init-null-argv0` path validating `g_test_init()` robustness with empty argv.
- Dependencies: GLib test APIs, locale setup, Win32 stdout binary mode toggling.
- Integration role: Used by higher-level test-runner tests to validate harness/reporting semantics rather than library business logic.
- Risks: Behavior depends on exact emitted strings and command-line rewriting (`memmove`), so output text changes can break external harness assertions.
- Study notes: Central fixture for validating GLib’s own test infrastructure features and CLI filtering options.

## FILE: [sources/desktop/glib/glib/tests/testing-nonfatal.c](/home/sansha/Github/learn_archlinux/sources/desktop/glib/glib/tests/testing-nonfatal.c)
- Purpose: Verifies `G_TEST_OPTION_NONFATAL_ASSERTIONS` allows continuation after a failed assertion and marks test failed.
- Important symbols/config: `g_test_init(..., G_TEST_OPTION_NONFATAL_ASSERTIONS, NULL)`, deliberate `g_assert_cmpstr` failure, `g_test_failed()` gate.
- Dependencies: GLib test framework only.
- Integration role: Regression guard for nonfatal-assertion mode semantics in test harness.
- Risks: Low; deterministic by design.
- Study notes: Minimal repro pattern for nonfatal assertion behavior.

