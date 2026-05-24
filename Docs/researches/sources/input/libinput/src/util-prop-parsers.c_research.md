# Research: sources/input/libinput/src/util-prop-parsers.c

Source group: `group-022672-c5cb6a39a2e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libinput/src/path-seat.c`
- **Purpose:** Implements the `libinput_path_*` backend (manual device add/remove by devnode path), including seat selection and backend lifecycle hooks.
- **Important symbols/config:** `struct path_input`, `struct path_device`, `struct path_seat`; `interface_backend`; `libinput_path_create_context()`, `libinput_path_add_device()`, `libinput_path_remove_device()`, `path_device_change_seat()`.
- **Dependencies:** `libudev` for devnode→udev resolution; `evdev_device_create/remove`; libinput seat/core list utilities; quirks/plugin init hooks.
- **Integration role:** One of libinput’s two backend entrypoints (path backend vs udev backend), used by tools/tests/compositors that manage explicit device nodes.
- **Risks/study notes:** Backend mismatch checks are strict; enable path is all-or-nothing (`path_input_enable` disables everything on first failure). `udev_device_from_devnode()` spins up to ~2s waiting initialization.

### `sources/input/libinput/src/quirks.c`
- **Purpose:** Full quirks subsystem: parse `.quirks` files, build match sections, match devices, and expose typed quirk values.
- **Important symbols/config:** `struct quirks_context`, `struct section`, `struct match`, `struct property`, `quirks_fetch_for_device()`, `parse_file()/parse_match()/parse_attr()`, `quirk_apply_section()`.
- **Dependencies:** `libudev`, `fnmatch`, `scandir`+`versionsort`, parser helpers (`util-prop-parsers`, `util-strings`), DMI/DT probes.
- **Integration role:** Device-specific behavior override layer consumed by evdev/libinput core to patch hardware quirks without code changes.
- **Risks/study notes:** Heavy assert usage enforces strict type/refcount contracts; file format parser rejects whitespace/style mistakes. `AttrEventCode`/`AttrInputProp` are merged specially (not simple last-write-wins). `parse_hex()` accepts uppercase hex digits only (`A-F`), potentially surprising for lowercase entries.

### `sources/input/libinput/src/quirks.h`
- **Purpose:** Public/internal API contract for quirks context, quirk enum IDs, retrieval helpers.
- **Important symbols/config:** `enum quirk` ranges (`MODEL` at 100, `ATTR` at 300), `struct quirk_dimensions/range/tuples`, typed getters (`quirks_get_*`).
- **Dependencies:** `libudev`, `libinput.h`, cleanup macro infra.
- **Integration role:** Shared interface between core, tools, and quirks parser implementation.
- **Risks/study notes:** Getter functions assert on type mismatch (caller must know expected type). Enum guard markers (`_QUIRK_LAST_*`) are parser boundaries.

### `sources/input/libinput/src/timer.c`
- **Purpose:** Timer subsystem built on `timerfd` for libinput internal scheduling.
- **Important symbols/config:** `libinput_timer_set/cancel`, `libinput_timer_subsys_init/destroy`, `libinput_timer_flush`, `libinput_now`, internal `libinput_timer_arm_timer_fd()`.
- **Dependencies:** `timerfd`, core FD event loop (`libinput_add_fd/remove_source`), `util-time`, `util-ratelimit`, list helpers.
- **Integration role:** Shared scheduler for gesture timeouts, debounce, state machines across devices.
- **Risks/study notes:** Debug checks catch late/past expiries and uncancelled timers. Handler restarts iteration after callback because callbacks may mutate other timers.

### `sources/input/libinput/src/timer.h`
- **Purpose:** Timer API/type definitions.
- **Important symbols/config:** `struct libinput_timer` (absolute `usec_t expire`), `enum timer_flags` (`TIMER_FLAG_ALLOW_NEGATIVE`).
- **Dependencies:** `util-time` newtype (`usec_t`), list infrastructure.
- **Integration role:** Included by modules needing scheduled callbacks in libinput.
- **Risks/study notes:** Timers are absolute monotonic timestamps; users must cancel/destroy correctly or debug assertions fire.

### `sources/input/libinput/src/udev-seat.c`
- **Purpose:** Implements the `libinput_udev_*` backend (seat assignment, udev monitor, hotplug add/remove).
- **Important symbols/config:** `libinput_udev_create_context()`, `libinput_udev_assign_seat()`, `udev_input_enable/disable`, `device_added/removed`, duplicate filter by syspath.
- **Dependencies:** `libudev` monitor/enumeration, `evdev_device_create/remove`, seat/list core, plugin + quirks initialization.
- **Integration role:** Primary runtime backend for real systems, receiving hotplug updates and initial enumeration.
- **Risks/study notes:** Startup race handled by duplicate filtering; failure in monitor setup tears down cleanly. Seat matching uses `ID_SEAT` physical + `WL_SEAT` logical naming path.

### `sources/input/libinput/src/udev-seat.h`
- **Purpose:** Struct definitions for udev backend state.
- **Important symbols/config:** `struct udev_input` (udev context, monitor, event source, assigned seat id), `struct udev_seat`.
- **Dependencies:** `libinput-private.h`, `libudev`.
- **Integration role:** Shared internal header for udev backend implementation.
- **Risks/study notes:** Minimal; lifecycle safety depends on `udev-seat.c` destroy/disable paths.

### `sources/input/libinput/src/util-backtrace.h`
- **Purpose:** Inline helper to print process backtrace via external `gstack`.
- **Important symbols/config:** `backtrace_print(...)`, optional color highlighting gates (`highlight_after/before/extra`), `HAVE_GSTACK`.
- **Dependencies:** `fork/pipe/waitpid/execlp`, ANSI macros, `strv_from_string`.
- **Integration role:** Diagnostic/debug utility for crash/bug reports.
- **Risks/study notes:** Depends on `gstack` availability/runtime success; reads fixed-size buffer (truncation possible). Child exits with `errno` from failed `execlp`.

### `sources/input/libinput/src/util-bits.h`
- **Purpose:** Bit/bitmask utilities for fixed and growable masks.
- **Important symbols/config:** scalar macros (`bit`, `NBITS`), byte/ulong bit ops, `bitmask_t`, `infmask_t` dynamic bitset APIs.
- **Dependencies:** `util-macros`, `util-mem`, stdlib/assert.
- **Integration role:** Common low-level bitfield abstraction across input capability/state logic.
- **Risks/study notes:** `bit(x)` shifts `1UL`; callers must avoid out-of-range shifts. `infmask_from_u32()` sets one bit equal to numeric value, not bit-pattern import (worth double-checking intended semantics).

### `sources/input/libinput/src/util-files.c`
- **Purpose:** File listing helper with suffix filtering, directory precedence shadowing, and version-sort ordering.
- **Important symbols/config:** internal `struct file`, `filenames()`, `list_files(...)`.
- **Dependencies:** `scandir`, `strverscmp/versionsort`, list and string utils.
- **Integration role:** Supports layered config/data lookup where higher-priority dirs override lower ones.
- **Risks/study notes:** Shadowing is filename-only (directory ignored by design). Returns NULL-terminated path list and optional count.

### `sources/input/libinput/src/util-files.h`
- **Purpose:** Filesystem utility header (mkdir -p, recursive remove, fd close helper, tempdir helper, `list_files` declaration).
- **Important symbols/config:** `mkdir_p`, `rmdir_r`, `tmpdir_create/destroy`, `xclose`.
- **Dependencies:** POSIX FS syscalls, `util-strings`, cleanup macros.
- **Integration role:** Shared support for tests/tools/runtime temp/config file handling.
- **Risks/study notes:** `rmdir_r` unlinks symlinks instead of traversing (good safety property). `tmpdir_destroy` only recurses when path contains `"tmpdir-"` guard.

### `sources/input/libinput/src/util-input-event.h`
- **Purpose:** Inline helpers for `struct input_event` init/time handling and ABS-axis normalization/scaling.
- **Important symbols/config:** `input_event_init/time/set_time`, `absinfo_*` converters.
- **Dependencies:** linux input headers, `util-time`.
- **Integration role:** Canonical conversions between libinput `usec_t` and kernel event timeval fields.
- **Risks/study notes:** `absinfo_convert_to_mm` divides by `resolution`; caller must ensure non-zero resolution.

### `sources/input/libinput/src/util-libinput.c`
- **Purpose:** Converts libinput events into human-readable strings (debug/tool output).
- **Important symbols/config:** `libinput_event_to_str()`, large switch on `enum libinput_event_type`, per-event printers, device options summary.
- **Dependencies:** public libinput API, libevdev name lookup, string helpers.
- **Integration role:** Shared formatter for cli/debug tooling; centralizes event textual representation.
- **Risks/study notes:** Static state in `print_event_header` (`last_device`) is process-global/non-thread-safe. Many `abort()` defaults assume exhaustive enum handling.

### `sources/input/libinput/src/util-libinput.h`
- **Purpose:** Public header for event pretty-print helper and print options.
- **Important symbols/config:** `struct libinput_print_options`, `libinput_event_to_str`.
- **Dependencies:** `libinput.h`.
- **Integration role:** Contract for tools/tests wanting consistent event logs.
- **Risks/study notes:** Caller owns returned string and must free.

### `sources/input/libinput/src/util-list.c`
- **Purpose:** Implementation of intrusive doubly-linked list primitives.
- **Important symbols/config:** `list_init/insert/append/chain/remove/empty/length`.
- **Dependencies:** `util-list.h`, assertions.
- **Integration role:** Core container primitive used throughout libinput internals.
- **Risks/study notes:** Strong asserts catch missing `list_init` and node double-insert misuse.

### `sources/input/libinput/src/util-list.h`
- **Purpose:** List type/macros and iteration/container helpers.
- **Important symbols/config:** `struct list`, `LIST_INIT`, `list_for_each`, `list_for_each_safe`, `container_of`.
- **Dependencies:** stddef/bool, config.
- **Integration role:** Fundamental intrusive list API leveraged in nearly all subsystems.
- **Risks/study notes:** Macros are powerful but easy to misuse with wrong member/type; safety relies on discipline + asserts in C file ops.

### `sources/input/libinput/src/util-macros.h`
- **Purpose:** Project-wide utility macros (array iteration, min/max, ANSI escapes, variadic macro machinery, attributes).
- **Important symbols/config:** `ARRAY_FOR_EACH`, `min/max/clamp`, `_VARIABLE_MACRO*`, `_nonnull_`, ANSI constants.
- **Dependencies:** compiler extensions (`__auto_type`, attributes).
- **Integration role:** Shared syntactic/portability layer used broadly.
- **Risks/study notes:** `min/max` evaluate arguments multiple times; avoid side-effect expressions.

### `sources/input/libinput/src/util-matrix.h`
- **Purpose:** 2D affine 3x3 matrix helpers (init, multiply, transform, rotate/scale/translate).
- **Important symbols/config:** `struct matrix`, `matrix_mult`, `matrix_mult_vec(_double)`, `matrix_from/to_farray6`.
- **Dependencies:** `math.h`, `memcpy`.
- **Integration role:** Coordinate transforms for calibration/rotation and relative mappings.
- **Risks/study notes:** `matrix_mult_vec` truncates float result to int; precision loss is intentional for integer coords.

### `sources/input/libinput/src/util-mem.h`
- **Purpose:** Memory and cleanup infrastructure (safe alloc, RAII-like cleanup macros, pointer steal helpers).
- **Important symbols/config:** `zalloc`, `_cleanup_` family, `DEFINE_*_CLEANUP_FUNC`, `steal`, `free_clear`.
- **Dependencies:** compiler cleanup attribute, stdlib/assert.
- **Integration role:** Foundational ownership/lifetime pattern across codebase.
- **Risks/study notes:** `zalloc` aborts on OOM and asserts on large allocations (>1.5MB), encoding strong assumptions about expected sizes.

### `sources/input/libinput/src/util-multivalue.h`
- **Purpose:** Tagged union value carrier for heterogeneous config/value passing.
- **Important symbols/config:** `struct multivalue` with `type` discriminator, constructors (`multivalue_new_*`), extractors, `multivalue_as_str`.
- **Dependencies:** string helpers, assert.
- **Integration role:** Utility for generic option/value handling paths.
- **Risks/study notes:** Fixed-size buffers (`s[256]`, `name[64]`) guarded by asserts; invalid `type` aborts.

### `sources/input/libinput/src/util-newtype.h`
- **Purpose:** Macro-generated C “newtypes” for stronger type safety around scalar units.
- **Important symbols/config:** `DECLARE_NEWTYPE(name, type)` emits struct wrapper + conversion/comparison helpers.
- **Dependencies:** `util-macros` (`min/max`), bool.
- **Integration role:** Used by time unit (`usec_t`) and potentially other unit-safe wrappers.
- **Risks/study notes:** Macro-generated API is wide; naming collisions possible if not coordinated.

### `sources/input/libinput/src/util-prop-parsers.c`
- **Purpose:** Parses udev/config property strings into typed values (DPI, ranges, calibration, event/input code overrides, ABS overrides, booleans).
- **Important symbols/config:** `parse_mouse_dpi_property`, `parse_range_property`, `parse_evcode_property`, `parse_input_prop_property`, `parse_evdev_abs_prop`.
- **Dependencies:** libevdev symbol lookup, string parsing utilities, linux input types.
- **Integration role:** Shared parser backend for quirks and device property ingestion.
- **Risks/study notes:** Many parsers return fallback/false on malformed values (caller must handle). `parse_tpkbcombo_layout_poperty` name has typo (“poperty”), so callers must match that exact symbol.

### `sources/input/libinput/src/util-prop-parsers.h`
- **Purpose:** Declarations/types for property parsers.
- **Important symbols/config:** parser APIs, `struct input_prop`, enums (`switch_reliability`, `tpkbcombo_layout`), `EVENT_CODE_UNDEFINED`, ABS mask bits.
- **Dependencies:** linux input headers, std types.
- **Integration role:** Shared interface used by quirks and evdev parsing paths.
- **Risks/study notes:** Typo in API name is part of ABI/source contract now.

### `sources/input/libinput/src/util-range.h`
- **Purpose:** Tiny integer range abstraction (`[lower, upper)`).
- **Important symbols/config:** `range_init_*`, `range_is_valid`, `range_for_each`.
- **Dependencies:** bool.
- **Integration role:** Convenience helper where range math/iteration is needed.
- **Risks/study notes:** `range_for_each` macro appears buggy (`r` used instead of `r_` in condition/increment), likely compile/runtime issue when used.

### `sources/input/libinput/src/util-ratelimit.c`
- **Purpose:** Token-burst style rate limiter for log/event suppression.
- **Important symbols/config:** `ratelimit_init`, `ratelimit_test`, states `PASS/THRESHOLD/EXCEEDED`.
- **Dependencies:** monotonic clock, `util-time`.
- **Integration role:** Used by logging paths (e.g., timer past-expiry warnings) to avoid log spam.
- **Risks/study notes:** If interval is zero or burst <= 0, limiter is effectively disabled (always pass).

### `sources/input/libinput/src/util-ratelimit.h`
- **Purpose:** Ratelimit type and API declarations.
- **Important symbols/config:** `struct ratelimit` fields (`interval`, `begin`, `burst`, `num`), `enum ratelimit_state`.
- **Dependencies:** `util-time`.
- **Integration role:** Header-level contract for shared throttling utility.
- **Risks/study notes:** Caller must initialize before use.

### `sources/input/libinput/src/util-stringbuf.h`
- **Purpose:** Growable string buffer helpers with append-from-fd and append-string operations.
- **Important symbols/config:** `struct stringbuf`, `stringbuf_ensure_*`, `stringbuf_append_from_fd`, `stringbuf_steal(_destroy)`.
- **Dependencies:** `realloc/read`, cleanup macros, `min`.
- **Integration role:** Utility for collecting streamed text/log output.
- **Risks/study notes:** `append_from_fd` loops until EOF/EAGAIN; caller controls `maxlen` semantics and must avoid misuse in blocking contexts.

### `sources/input/libinput/src/util-strings.c`
- **Purpose:** Implementation of string-vector and tokenization helpers, joins, search, basename/trunk extraction.
- **Important symbols/config:** `strv_from_string`, `strv_join`, `strv_append_*`, `strv_for_each(_n)`, `safe_basename`, `trunkname`.
- **Dependencies:** `util-strings.h` inline numeric/string helpers; `zalloc`.
- **Integration role:** Core parsing/string utility used across quirks, config, and diagnostics.
- **Risks/study notes:** `strv_from_string` returns `NULL` for zero tokens (callers must not assume empty array).

### `sources/input/libinput/src/util-strings.h`
- **Purpose:** String/numeric conversion helpers, strv API declarations, inline predicates and safe wrappers.
- **Important symbols/config:** `safe_strdup`, `safe_ato*`, `safe_atod` with C-locale handling, `streq/strstartswith/strendswith`, `str_sanitize`.
- **Dependencies:** libc locale facilities (conditional), memory helpers/macros.
- **Integration role:** Central low-level conversion/validation layer.
- **Risks/study notes:** `safe_atod` intentionally rejects non-normal non-zero doubles and non-decimal syntaxes; strict parser behavior may reject edge-case numeric formats.

### `sources/input/libinput/src/util-time.h`
- **Purpose:** Time-unit newtype (`usec_t`) and conversion/arithmetic helpers around monotonic clock.
- **Important symbols/config:** `DECLARE_NEWTYPE(usec, uint64_t)`, `usec_from_*`, `usec_to_*`, `usec_add/sub/mul/div`, `now_in_us`, `to_human_time`.
- **Dependencies:** `util-newtype`, POSIX time APIs.
- **Integration role:** Shared time math foundation for timers, rate limits, event timing.
- **Risks/study notes:** `usec_delta(later, earlier)` assumes ordering (unsigned subtraction semantics).

### `sources/input/libinput/src/util-udev.h`
- **Purpose:** Small udev helper to classify virtual input devices by syspath prefix.
- **Important symbols/config:** `udev_device_is_virtual()`.
- **Dependencies:** `libudev`, `strstartswith`.
- **Integration role:** Reusable predicate for filtering/behavior branching on virtual devices.
- **Risks/study notes:** Classification is path-prefix based; depends on kernel sysfs layout convention.

