# Research: sources/desktop/mutter/mtk/mtk/mtk-monitor-transform.h

Source group: `group-011578-bec607c176e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/mtk/mtk/meson.build`
- **Purpose:** Defines the `mutter-mtk-<api>` shared library build, install, GIR generation, and pkg-config metadata.
- **Important symbols/config:** `have_xwayland` gates X11 error sources/headers; `have_introspection` gates GIR (`namespace: Mtk`); `gnu_symbol_visibility: 'hidden'` with explicit `MTK_EXPORT` API model.
- **Dependencies:** Uses `mtk_deps`, `m_dep`, `mtk_pkg_deps`, Graphene/GObject introspection includes.
- **Integration role:** Produces internal/private toolkit library consumed by Mutter components via declared dependency and pkg-config.
- **Risks:** ABI/versioning set to `0.0.0` + `soversion 0` (early/unstable); feature-conditional headers can create API differences across builds.
- **Study notes:** Track where `mtk_c_args`, `mtk_includes`, `introspection_common`, and `libmutter_api_version` are defined to understand full build contract.

## `sources/desktop/mutter/mtk/mtk/mtk-anonymous-file.c`
- **Purpose:** Creates anonymous read-mostly file blobs for IPC/shared buffers and exposes lifecycle + fd handoff helpers.
- **Important symbols/config:** `MtkAnonymousFile` fields (`name`, `fd`, `size`); `READONLY_SEALS`; fallbacks across `HAVE_MEMFD_CREATE`, `HAVE_POSIX_FALLOCATE`, `HAVE_MKOSTEMP`.
- **Dependencies:** GLib memory/fd helpers, Linux `memfd`/`fcntl` seals, `mmap`, runtime dir (`g_get_user_runtime_dir`).
- **Integration role:** Lets compositor package binary payloads and send FDs over UNIX sockets safely-ish.
- **Risks:** `mtk_anonymous_file_open_fd()` can return original `file->fd` in sealed/private case; caller must use matching close API to avoid accidental close semantics confusion. Runtime-dir fallback depends on environment and can fail with `ENOENT`.
- **Study notes:** Review call sites for mapmode choice and verify they never use returned fd with `read()` in private mode (cursor-sharing caveat in docs).

## `sources/desktop/mutter/mtk/mtk/mtk-anonymous-file.h`
- **Purpose:** Public API for anonymous file object creation, sizing, fd open/close.
- **Important symbols/config:** `MtkAnonymousFileMapmode` (`PRIVATE`, `SHARED`), autoptr cleanup.
- **Dependencies:** GLib, `mtk-macros.h` export visibility.
- **Integration role:** Main contract used by higher-level code doing fd-based payload transfer.
- **Risks:** API relies on paired `open_fd`/`close_fd` usage rather than plain `close()`.
- **Study notes:** Keep enum semantics aligned with implementation branches in `.c` (especially sealed memfd fast path).

## `sources/desktop/mutter/mtk/mtk/mtk-dbus.c`
- **Purpose:** Async helper to resolve DBus sender credentials into `(pid, optional pidfd)`.
- **Important symbols/config:** `MtkDbusPidfd`; primary path `GetConnectionCredentials`; fallback `GetConnectionUnixProcessID` on unknown interface.
- **Dependencies:** GIO DBus async APIs, `GUnixFDList`, GLib `GTask`.
- **Integration role:** Bridges DBus identity to kernel process handle for policy/security/accounting flows.
- **Risks:** pidfd may be absent (`-1`); fallback loses pidfd entirely. Depends on DBus daemon capability and fd-list validity.
- **Study notes:** Inspect call sites for handling `pidfd < 0` and timeout behavior (hardcoded 5000ms).

## `sources/desktop/mutter/mtk/mtk/mtk-dbus.h`
- **Purpose:** Exposes `MtkDbusPidfd` accessors, free function, and async constructor/finalizer API.
- **Important symbols/config:** `mtk_dbus_pidfd_new_for_connection_async/finish`.
- **Dependencies:** GLib/GIO types.
- **Integration role:** Header-level async contract for DBus credential fetch.
- **Risks:** Async result validity depends on passing same `connection` to `_finish`.
- **Study notes:** Verify users consistently pair async callback with `_finish` and consume ownership correctly.

## `sources/desktop/mutter/mtk/mtk/mtk-dispose-bin.c`
- **Purpose:** Tiny deferred-disposal container storing `(user_data, destroy notify)` entries.
- **Important symbols/config:** `MtkDisposeBin`, `DisposeEntry`, append-only `GArray`.
- **Dependencies:** GLib collections/memory.
- **Integration role:** Simplifies grouped teardown in non-GObject utility paths.
- **Risks:** No NULL-check for `entry->notify` before invoke; disposal order is insertion order (not reverse), which may matter for dependencies.
- **Study notes:** Check if callers assume LIFO destruction; if so, this implementation conflicts.

## `sources/desktop/mutter/mtk/mtk/mtk-dispose-bin.h`
- **Purpose:** Public API for create/add/dispose and autoptr cleanup.
- **Important symbols/config:** Opaque `MtkDisposeBin`.
- **Dependencies:** GLib + export macros.
- **Integration role:** Lightweight utility abstraction used by internal cleanup-heavy routines.
- **Risks:** Single terminal `dispose`; no idempotence guard in API contract.
- **Study notes:** Audit call sites for double-dispose or adding after dispose.

## `sources/desktop/mutter/mtk/mtk/mtk-macros.h`
- **Purpose:** Central API visibility and include-discipline macros.
- **Important symbols/config:** include guard policy (`__MTK_H_INSIDE__` or `MTK_COMPILATION`), `MTK_EXPORT`, `MTK_EXPORT_TEST`.
- **Dependencies:** Compiler supports GCC-style visibility attribute.
- **Integration role:** Enforces umbrella-header inclusion pattern and symbol exposure control.
- **Risks:** Direct include errors if consumers bypass umbrella header; portability tied to attribute support.
- **Study notes:** Confirm build sets `MTK_COMPILATION` for internal units and that hidden-by-default Meson setting matches export macros.

## `sources/desktop/mutter/mtk/mtk/mtk-monitor-transform.c`
- **Purpose:** Implements monitor transform algebra/conversions for points, matrices, and strings.
- **Important symbols/config:** invert/compose routines; point transform switch; Graphene Euler rotations; string<->enum mapping.
- **Dependencies:** GLib assertions, Graphene matrix/euler APIs.
- **Integration role:** Core geometry transform utility reused by rectangle/viewport math.
- **Risks:** `from_string()` and some switches use `g_assert_not_reached()` on invalid input (crash in debug/assert-enabled builds).
- **Study notes:** Composition logic uses enum arithmetic plus flipped-offset; any enum reorder would break behavior.

## `sources/desktop/mutter/mtk/mtk/mtk-monitor-transform.h`
- **Purpose:** Defines `MtkMonitorTransform` enum and transform helper APIs.
- **Important symbols/config:** `MTK_MONITOR_N_TRANSFORMS`, bitmask macro, inline predicates (`is_rotated`, `is_flipped`).
- **Dependencies:** GLib-object, Graphene, export macros.
- **Integration role:** Shared type contract for monitor/rectangle/viewport transform logic.
- **Risks:** `is_rotated` assumes odd-enum encoding; tightly coupled to enum layout.
- **Study notes:** Keep enum ordering invariant documented during future extension.

## `sources/desktop/mutter/mtk/mtk/mtk-rectangle.c`
- **Purpose:** Rectangle boxed type + geometry operations + graphene conversion/scaling/monitor-transform helpers.
- **Important symbols/config:** `G_DEFINE_BOXED_TYPE`, union/intersect/contains/adjacency, rounding strategies, `mtk_rectangle_transform`.
- **Dependencies:** GLib math/util macros, Graphene rect helpers, monitor transform API.
- **Integration role:** Primitive geometry layer used widely by region and rendering code.
- **Risks:** Uses plain `int` arithmetic (`x + width`) with possible overflow in extreme coordinates; some funcs omit NULL guards for speed.
- **Study notes:** Compare rounding semantics (`SHRINK/GROW/ROUND`) against compositor damage/crop expectations.

## `sources/desktop/mutter/mtk/mtk/mtk-rectangle.h`
- **Purpose:** Rectangle type declaration, rounding enum, utility macro for stack/heap rectangle arrays, function declarations.
- **Important symbols/config:** `MTK_RECTANGLE_CREATE_ARRAY_SCOPED`, `MTK_RECTANGLE_MAX_STACK_RECTS`, `MTK_RECTANGLE_INIT`.
- **Dependencies:** GLib-object, Graphene, monitor transform headers.
- **Integration role:** Public geometry API used by region and external users of MTK.
- **Risks:** scoped array macro can obscure allocation path and lifetime if misread.
- **Study notes:** Follow macro usage in region scaling paths for performance rationale.

## `sources/desktop/mutter/mtk/mtk/mtk-region.c`
- **Purpose:** Refcounted region wrapper over `pixman_region32_t` with boolean ops, transforms, iterators, and builder.
- **Important symbols/config:** `MtkRegion` rc-box ownership, region algebra funcs, `MtkRegionIterator`, `MtkRegionBuilder` binary-tree merge strategy.
- **Dependencies:** Pixman, GLib atomic rc-box, rectangle/graphene helpers.
- **Integration role:** Damage/clip region processing backbone for compositor-like workflows.
- **Risks:** Public getters by index (`get_rectangle/get_box`) do not bounds-check `nth`; invalid caller index is UB. Builder complexity tuned by `MAX_CHUNK_RECTANGLES`.
- **Study notes:** Fast-paths for identity/scale=1/crop integer translation are important for performance-critical repaint loops.

## `sources/desktop/mutter/mtk/mtk/mtk-region.h`
- **Purpose:** Region API surface, overlap enum, iterator/builder structs and function declarations.
- **Important symbols/config:** `MtkRegionOverlap`, autoptr cleanup, exposed iterator fields (`line_start/line_end`), `MTK_REGION_BUILDER_MAX_LEVELS`.
- **Dependencies:** GLib-object, rectangle/macros headers.
- **Integration role:** Defines contracts for region operations and efficient accumulation patterns.
- **Risks:** Iterator struct name typo style (`MtkaRegionIterator`) is unusual but intentional in typedef chain; changing it would be ABI/API-sensitive.
- **Study notes:** Ensure consumers understand yx-banded iteration semantics before using `line_start/line_end`.

## `sources/desktop/mutter/mtk/mtk/mtk-time-utils.c`
- **Purpose:** Time boundary calculations for periodic scheduling.
- **Important symbols/config:** `mtk_extrapolate_next_interval_boundary`, `mtk_find_nearest_interval_boundary`.
- **Dependencies:** GLib `MAX`, libc `round`.
- **Integration role:** Helper math likely used in frame/tick timing alignment.
- **Risks:** No guard against `interval_us == 0` (division by zero). Rounding behavior for negative deltas depends on C `round`.
- **Study notes:** Validate caller preconditions for positive intervals.

## `sources/desktop/mutter/mtk/mtk/mtk-time-utils.h`
- **Purpose:** Declares timing helpers and inline unit-conversion helpers (`ns/us/ms/s`).
- **Important symbols/config:** conversion inline functions (`ms2us`, `us2ns`, etc.).
- **Dependencies:** stdint + `G_USEC_PER_SEC` via GLib macro usage.
- **Integration role:** Common unit-normalization layer reducing ad-hoc arithmetic.
- **Risks:** Multiplication conversions can overflow `int64_t` silently for large inputs.
- **Study notes:** Distinguish semantic wrappers (`ns()`, `us()`, `ms()`) from actual conversion functions.

## `sources/desktop/mutter/mtk/mtk/mtk-utils.c`
- **Purpose:** Builds viewport transform matrix from output geometry, scale, transform, and optional source crop rectangle.
- **Important symbols/config:** `mtk_compute_viewport_matrix`; rotated-path swaps scale ratios when transform rotates axes.
- **Dependencies:** Graphene matrix ops, monitor transform helpers.
- **Integration role:** Central math glue for mapping source content into transformed output viewport.
- **Risks:** Assumes nonzero `scale` and source dimensions; invalid inputs can produce inf/NaN transforms.
- **Study notes:** Matrix is modified in-place; caller must initialize matrix state appropriately.

## `sources/desktop/mutter/mtk/mtk/mtk-utils.h`
- **Purpose:** Declares viewport matrix helper.
- **Important symbols/config:** function signature includes optional `src_rect`.
- **Dependencies:** Graphene and monitor-transform headers.
- **Integration role:** Public entrypoint for viewport transform composition.
- **Risks:** Header does not document preconditions (`scale > 0`, nonzero src sizes).
- **Study notes:** Cross-check with caller-side validation patterns.

## `sources/desktop/mutter/mtk/mtk/mtk-x11-errors.c`
- **Purpose:** X11 async error trapping subsystem with nested traps per `Display`.
- **Important symbols/config:** global error handler push/pop count, per-display trap list hash table, sequence-range matching (`SEQUENCE_COMPARE`), optional sync on pop-with-return.
- **Dependencies:** Xlib internals (`Xlibint.h`), GLib hash/list/memory, libc.
- **Integration role:** Lets code bracket X calls and suppress/collect expected protocol errors while hard-failing unexpected ones.
- **Risks:** Global state + init/deinit reference counting must stay balanced; misuse can leak custom handler or lose restoration. Uses process-wide X error handler, so external handler interference is warned but still risky.
- **Study notes:** Understand trap lifecycle (`push` -> operations -> `pop[_with_return]`) and serial-based asynchronous matching.

## `sources/desktop/mutter/mtk/mtk/mtk-x11-errors.h`
- **Purpose:** Exposes X11 error trap lifecycle API.
- **Important symbols/config:** `init/deinit`, `trap_push/pop/pop_with_return`.
- **Dependencies:** Xlib `Display`, export macros.
- **Integration role:** Public wrapper API for X11-specific MTK consumers (when built with Xwayland support).
- **Risks:** API correctness depends on strict push/pop pairing on same display/threading expectations.
- **Study notes:** Treat as low-level primitive; wrap with higher-level guard objects where possible.

## `sources/desktop/mutter/mtk/mtk/mtk-x11.h`
- **Purpose:** X11-focused umbrella include for MTK.
- **Important symbols/config:** temporarily defines `__MTK_H_INSIDE__` to satisfy include policy.
- **Dependencies:** `mtk-macros.h`, `mtk-x11-errors.h`.
- **Integration role:** Provides sanctioned include path for X11 MTK API subset.
- **Risks:** Include-order macro dance is fragile if replicated incorrectly elsewhere.
- **Study notes:** Mirrors full umbrella strategy used by `mtk.h`.

## `sources/desktop/mutter/mtk/mtk/mtk.h`
- **Purpose:** Primary umbrella header for MTK public API.
- **Important symbols/config:** defines `__MTK_H_INSIDE__` then includes all core public headers.
- **Dependencies:** all exported MTK modules (anonymous-file, dbus, dispose-bin, rectangle, region, macros, transform, time, utils).
- **Integration role:** Canonical consumer entrypoint; enforces macro-based direct-include policy in subheaders.
- **Risks:** Header-level API aggregation means changes here affect all consumers’ compile surface.
- **Study notes:** Any new public module should be added here (and guarded consistently with build feature flags if optional).

