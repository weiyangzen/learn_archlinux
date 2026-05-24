# Research: sources/graphics/wlroots/util/rect_union.c

Source group: `group-022323-548ef8fd1452`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wlroots/util/addon.c`
- **Purpose:** Lifecycle/lookup helpers for `wlr_addon` objects attached to a `wlr_addon_set` (Wayland list-backed registry).
- **Important symbols/config:** `wlr_addon_set_init`, `wlr_addon_set_finish`, `wlr_addon_init`, `wlr_addon_finish`, `wlr_addon_find`; uniqueness key is `(owner pointer, impl pointer)`.
- **Dependencies:** Wayland list API (`wl_list_*`, `wl_container_of`), addon interface callback (`impl->destroy`), wlroots logging.
- **Integration role:** Common attachment mechanism for extending wlroots objects without modifying their core structs.
- **Risks:** `wlr_addon_set_finish` aborts on dangling addon if destroy callback fails to unlink; duplicate addon prevention is `assert`-based (debug-time).
- **Study notes:** Contract is strict: `impl->destroy()` must eventually call `wlr_addon_finish()`.

## FILE: `sources/graphics/wlroots/util/array.c`
- **Purpose:** Internal helpers for mutating `wl_array` contents and capacity.
- **Important symbols/config:** `array_remove_at` (byte-range removal via `memmove`), `array_realloc` (growth/shrink with 1/4 hysteresis, min alloc 16, doubling growth).
- **Dependencies:** Wayland `wl_array` layout (`data/size/alloc`), libc memory routines.
- **Integration role:** Utility used by higher-level data structures to avoid repetitive buffer math.
- **Risks:** Size arithmetic overflow potential on extreme sizes; API assumes caller-maintained element semantics/alignment.
- **Study notes:** Realloc policy is tuned to avoid alloc/free thrash in add-remove oscillations.

## FILE: `sources/graphics/wlroots/util/box.c`
- **Purpose:** Geometry primitives for integer and floating boxes, containment/intersection, and output transform mapping.
- **Important symbols/config:** `wlr_box_closest_point`, `wlr_box_empty`, `wlr_box_intersection`, `wlr_box_contains_*`, `wlr_box_intersects`, `wlr_box_transform`; float counterparts and optional `wlr_*_equal` under `WLR_USE_UNSTABLE`.
- **Dependencies:** Wayland output transform enum/constants, math (`NAN`), wlroots box API contract (exclusive right/bottom edges).
- **Integration role:** Core coordinate math shared across input hit-testing, rendering bounds, and transform handling.
- **Risks:** No default switch case for invalid transform enum; integer edge arithmetic can overflow on pathological coordinates; `1/256` edge inset can surprise callers expecting exact edge clamp.
- **Study notes:** Empty boxes are normalized as “invalid/no geometry”; intersections reset `dest` to zero box when empty.

## FILE: `sources/graphics/wlroots/util/env.c`
- **Purpose:** Parse environment options into bool/switch index with logging.
- **Important symbols/config:** `env_parse_bool` accepts only `"0"`/`"1"`; `env_parse_switch` returns first matching index from null-terminated `switches[]`, default `0`.
- **Dependencies:** `getenv`, string compare, wlroots logging.
- **Integration role:** Uniform env configuration parsing in backend/features.
- **Risks:** Unknown values silently degrade to false/index 0 after error log; return value 0 can mean either default/unset or first switch.
- **Study notes:** Callers should treat logs as configuration validation and may need explicit “unset vs first value” disambiguation.

## FILE: `sources/graphics/wlroots/util/global.c`
- **Purpose:** Safe deferred destruction for Wayland globals.
- **Important symbols/config:** `wlr_global_destroy_safe`; 5-second timer (`wl_event_source_timer_update(..., 5000)`) before `wl_global_destroy`.
- **Dependencies:** Wayland globals/display/event loop/listener APIs, heap allocation.
- **Integration role:** Works around race where clients may bind just after global removal.
- **Risks:** Fixed 5000ms workaround is heuristic; allocation/timer setup failures fall back to immediate destroy.
- **Study notes:** Also installs display-destroy listener to guarantee cleanup if display exits before timer fires.

## FILE: `sources/graphics/wlroots/util/log.c`
- **Purpose:** Central logging backend with verbosity, timestamps, color, and Wayland log bridging.
- **Important symbols/config:** globals `colored`, `log_importance`, `start_time`; `wlr_log_init`, `_wlr_log`, `_wlr_vlog`, `wlr_log_get_verbosity`; static callback override.
- **Dependencies:** libc stdio/time/unistd, Wayland `wl_log_set_handler_server`, internal `timespec_sub`.
- **Integration role:** One logging path for wlroots and forwarded Wayland server logs (`[wayland]` prefix).
- **Risks:** Global mutable state is not synchronized (thread-safety concern); fixed 1024 buffer for bridged format string can truncate.
- **Study notes:** Timestamp is relative to first log init/start and uses `CLOCK_MONOTONIC`.

## FILE: `sources/graphics/wlroots/util/matrix.c`
- **Purpose:** 3x3 matrix math for 2D transforms, projection, box projection, and inversion.
- **Important symbols/config:** `wlr_matrix_identity/multiply/translate/scale/transform`, `matrix_projection`, `wlr_matrix_project_box`, `matrix_invert`; static transform matrices keyed by `wl_output_transform`.
- **Dependencies:** Wayland transform enum, wlroots box struct, libc `memcpy/memset`, `copysign`, `assert`.
- **Integration role:** Rendering pipeline math (mapping local box coords into output clip space).
- **Risks:** `matrix_invert` asserts on singular matrices; transform index must be valid; projection divides by width/height (zero invalid).
- **Study notes:** Transform application order is explicit: translate -> scale -> optional centered transform -> multiply by projection.

## FILE: `sources/graphics/wlroots/util/mem.c`
- **Purpose:** Small helper to allocate-and-copy arbitrary memory block.
- **Important symbols/config:** `memdup(void *out, const void *src, size_t size)` writes allocated pointer to caller-provided pointer slot.
- **Dependencies:** `malloc`, `memcpy`.
- **Integration role:** Convenience wrapper to reduce repeated alloc+copy boilerplate.
- **Risks:** API is type-unsafe (`void *out` expected to be pointer-to-pointer); caller owns free.
- **Study notes:** Returns `false` only on allocation failure.

## FILE: `sources/graphics/wlroots/util/meson.build`
- **Purpose:** Registers util module C sources into wlroots build (`wlr_files += files(...)`).
- **Important symbols/config:** Source list is authoritative for compilation inclusion.
- **Dependencies:** Meson build system.
- **Integration role:** Build-time integration point for util layer.
- **Risks:** New util files won’t compile/link unless added here.
- **Study notes:** Includes the full util set, not only files in this work item.

## FILE: `sources/graphics/wlroots/util/rect_union.c`
- **Purpose:** Incremental rectangle union accumulator with robustness fallback.
- **Important symbols/config:** `rect_union_init/add/evaluate/finish`; tracks `unsorted` array + `region` + `bounding_box`; hard cap of 1024 pending rects.
- **Dependencies:** Pixman regions/boxes, Wayland `wl_array`.
- **Integration role:** Efficiently batches many damage/rect updates, then materializes union region.
- **Risks:** On allocation failure or oversized pending set, it degrades to bounding-box-only (loss of precision).
- **Study notes:** `rect_union_evaluate` merges pending rects into existing `ru->region`, then clears pending buffer.

## FILE: `sources/graphics/wlroots/util/region.c`
- **Purpose:** Region operations: scale, transform, expand, rotated bounds, and motion confinement.
- **Important symbols/config:** `wlr_region_scale(_xy)`, `wlr_region_transform`, `wlr_region_expand`, `wlr_region_rotated_bounds`, `wlr_region_confine` + recursive helper `region_confine`.
- **Dependencies:** Pixman region APIs, Wayland transform enum, math functions.
- **Integration role:** Used by damage tracking, cursor confinement, and coordinate space conversions.
- **Risks:** Allocation failures return early without updating `dst`; recursion in confinement can be complex on fragmented regions; assumes `dst` is valid initialized pixman region for `fini/init` path.
- **Study notes:** Transform math is rectangle-wise; resulting region is normalized by `pixman_region32_init_rects`.

## FILE: `sources/graphics/wlroots/util/set.c`
- **Purpose:** Tiny unordered set helpers for `uint32_t` arrays with fixed capacity.
- **Important symbols/config:** `set_add` (dedupe or append), `set_remove` (swap-remove), returns index or `-1`.
- **Dependencies:** None beyond C types/macros from header.
- **Integration role:** Lightweight alternative to dynamic containers for small ID sets.
- **Risks:** Removal does not preserve order; signature includes unused `cap` in `set_remove`.
- **Study notes:** O(n) membership/remove; suitable only for small sets.

## FILE: `sources/graphics/wlroots/util/shm.c`
- **Purpose:** Create anonymous shared-memory files (single FD or RW/RO pair) for buffers.
- **Important symbols/config:** `allocate_shm_file`, `allocate_shm_file_pair`; random name pattern `"/wlroots-XXXXXX"`; retry loop in `excl_shm_open`.
- **Dependencies:** POSIX `shm_open/shm_unlink/ftruncate/fchmod/close`, time for name mutation.
- **Integration role:** Backend primitive for shm-backed buffer sharing.
- **Risks:** Name generator entropy is weak (time-derived) but mitigated by `O_EXCL` retries; failure paths must be handled by callers.
- **Study notes:** Pair API hardens RO handle by chmod-ing RW inode to mode 0 after opening both descriptors.

## FILE: `sources/graphics/wlroots/util/time.c`
- **Purpose:** Timespec conversion and arithmetic helpers plus monotonic “now ms”.
- **Important symbols/config:** `timespec_to_msec`, `timespec_to_nsec`, `timespec_from_nsec`, `get_current_time_msec`, `timespec_sub`.
- **Dependencies:** `clock_gettime(CLOCK_MONOTONIC)`, `NSEC_PER_SEC` macro from internal header.
- **Integration role:** Shared time math used by logging/scheduling/latency measurements.
- **Risks:** `timespec_from_nsec` assumes straightforward division/modulo behavior; callers should avoid invalid negative-normalization assumptions.
- **Study notes:** `timespec_sub` normalizes negative `tv_nsec` by borrowing 1 second.

## FILE: `sources/graphics/wlroots/util/token.c`
- **Purpose:** Generate fixed-size random hex token string.
- **Important symbols/config:** `generate_token(char out[TOKEN_SIZE])`; caches `/dev/urandom` `FILE*`; formats two `uint64_t` as 32 hex chars.
- **Dependencies:** `/dev/urandom`, stdio/fcntl, wlroots logging (`wlr_log_errno`).
- **Integration role:** Utility for capability/session-like opaque identifiers.
- **Risks:** Relies on static global stream state; any I/O failure returns false and logs.
- **Study notes:** `snprintf` length check enforces exact token size (`TOKEN_SIZE - 1` chars + NUL).

## FILE: `sources/graphics/wlroots/util/transform.c`
- **Purpose:** Compose/invert/output-coordinate helpers for Wayland output transforms.
- **Important symbols/config:** `wlr_output_transform_invert`, `wlr_output_transform_compose`, `wlr_output_transform_coords`.
- **Dependencies:** Wayland transform enum bit layout (`FLIPPED`, `90`, `180` masks).
- **Integration role:** Canonical transform algebra shared by render/input mapping code.
- **Risks:** Logic assumes enum values map to bitwise/group structure expected by formula.
- **Study notes:** `coords` only swaps axes for 90-degree class; translation/sign handling is done elsewhere.

## FILE: `sources/graphics/wlroots/util/utf8.c`
- **Purpose:** Validate whether a C string is well-formed UTF-8 per Unicode 15 table constraints.
- **Important symbols/config:** `is_utf8`; table-driven byte-range patterns for 1/2/3/4-byte sequences.
- **Dependencies:** Only fixed-width integer types and helper `in_range`.
- **Integration role:** Input sanitization helper for text-facing paths.
- **Risks:** Validation is strict-form only (not normalization-aware); truncated multibyte tails fail fast.
- **Study notes:** Explicitly excludes overlong and surrogate-invalid sequences via per-leading-byte continuation ranges.

## FILE: `sources/graphics/wlroots/util/version.c`
- **Purpose:** Expose compile-time wlroots semantic version components at runtime.
- **Important symbols/config:** `wlr_version_get_major/minor/micro` returning `WLR_VERSION_*` macros.
- **Dependencies:** `wlr/version.h`.
- **Integration role:** Runtime compatibility checks/diagnostics.
- **Risks:** Reflects build-time library version only.
- **Study notes:** Straight macro passthrough, no dynamic parsing.

