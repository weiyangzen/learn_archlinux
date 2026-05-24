# Research: sources/graphics/wlroots/include/util/rect_union.h

Source group: `group-022289-31441b210afb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/include/util/array.h`
- **Purpose:** Small helpers around `struct wl_array` for element removal and resizing.
- **Important symbols/configuration:** `array_remove_at(arr, offset, size)`, `array_realloc(arr, size) -> bool`.
- **Dependencies:** `wayland-util.h` (`wl_array`), C stdlib/bool.
- **Integration role:** Utility layer for internal dynamic-array mutation without repeating low-level pointer math.
- **Risks:** Caller must provide valid byte offsets/sizes; misuse can corrupt array contents. No bounds contract documented here.
- **Study notes:** Check implementation for whether removal compacts with `memmove`, and whether resize preserves existing data and zero-initialization behavior.

### `sources/graphics/wlroots/include/util/env.h`
- **Purpose:** Parse environment variables into typed config values.
- **Important symbols/configuration:** `env_parse_bool(option)`, `env_parse_switch(option, switches)`.
- **Dependencies:** POSIX env access via `unistd.h`, bool types.
- **Integration role:** Centralizes env-driven feature toggles/switch selection across wlroots components.
- **Risks:** `env_parse_switch` returns `0` on error, which is ambiguous with a valid first switch entry.
- **Study notes:** Verify accepted boolean/switch string formats and logging behavior on invalid values.

### `sources/graphics/wlroots/include/util/global.h`
- **Purpose:** Safe teardown for transient Wayland globals.
- **Important symbols/configuration:** `wlr_global_destroy_safe(struct wl_global *global)`.
- **Dependencies:** `wayland-server-core.h`.
- **Integration role:** Prevents registry race issues when globals are created/destroyed dynamically.
- **Risks:** Using raw `wl_global_destroy` instead of this helper for transient globals can create protocol race bugs.
- **Study notes:** Inspect implementation for deferred-destroy mechanism and event-loop synchronization strategy.

### `sources/graphics/wlroots/include/util/matrix.h`
- **Purpose:** 2D transform/projection math utilities (3x3 matrices) for rendering pipelines.
- **Important symbols/configuration:** identity/multiply/translate/scale/transform/project helpers; `matrix_projection`; `matrix_invert`.
- **Dependencies:** Wayland transform enum (`wl_output_transform`), `struct wlr_box`.
- **Integration role:** Shared math backend for output transforms, box projection, and coordinate mapping into normalized device space.
- **Risks:** `matrix_invert` requires invertible input; no failure return path is exposed. `matrix_projection` naming is inconsistent with `wlr_` prefix.
- **Study notes:** Confirm matrix convention (row-major vs column-major, multiplication order) in implementation and call sites.

### `sources/graphics/wlroots/include/util/mem.h`
- **Purpose:** Safe duplication helper with explicit success/failure return.
- **Important symbols/configuration:** `memdup(void *out, const void *src, size_t size) -> bool`.
- **Dependencies:** stddef/bool.
- **Integration role:** Internal allocation+copy primitive used to reduce repetitive malloc/memcpy/error handling.
- **Risks:** `out` is untyped (`void *`), so callers must pass correct pointer-to-pointer type; type misuse is possible.
- **Study notes:** Verify whether `size == 0` is handled and whether destination is left untouched on allocation failure.

### `sources/graphics/wlroots/include/util/rect_union.h`
- **Purpose:** Accumulate rectangles, then compute disjoint cover of their union efficiently.
- **Important symbols/configuration:** `struct rect_union` fields: `bounding_box`, `region`, `unsorted` (`wl_array` of `pixman_box32_t`), `alloc_failure`; APIs `init`, `finish`, `add`, `evaluate`.
- **Dependencies:** `pixman` regions/boxes, Wayland array utilities.
- **Integration role:** Damage/region aggregation helper for rendering and invalidation paths where many rects are merged.
- **Risks:** Documented fallback to bounding box on allocation failure or complexity limit can reduce precision and increase redraw work. Comment for invalid box condition appears suspicious (`x2 > x1 || y2 > y1`) and should be checked against implementation.
- **Study notes:** Examine complexity limit threshold and heuristics; confirm lifetime rules of returned `region` pointer across subsequent mutations.

### `sources/graphics/wlroots/include/util/set.h`
- **Purpose:** Fixed-capacity set operations for `uint32_t` arrays.
- **Important symbols/configuration:** `set_add(values, len, cap, target) -> ssize_t`, `set_remove(values, len, cap, target) -> ssize_t`.
- **Dependencies:** integer/sys types.
- **Integration role:** Lightweight ID/index tracking where full hash/set containers are unnecessary.
- **Risks:** O(n) membership checks; remove is unordered (swaps in last element), so index stability is not guaranteed.
- **Study notes:** `cap` in remove may be unused (API symmetry); verify implementation and call-site expectations.

### `sources/graphics/wlroots/include/util/shm.h`
- **Purpose:** Shared-memory file descriptor allocation helpers.
- **Important symbols/configuration:** `create_shm_file()`, `allocate_shm_file(size)`, `allocate_shm_file_pair(size, &rw_fd, &ro_fd)`.
- **Dependencies:** POSIX fd/memory primitives (not shown in header includes).
- **Integration role:** Supports wl_shm-style buffer paths and other memory-sharing needs in compositor internals.
- **Risks:** FD lifecycle/close discipline is critical; pair API introduces ownership complexity for two descriptors.
- **Study notes:** Check whether implementation uses `memfd_create`, `shm_open`, sealing, CLOEXEC, and robust fallback behavior.

### `sources/graphics/wlroots/include/util/time.h`
- **Purpose:** Time conversion and arithmetic helpers around `timespec`.
- **Important symbols/configuration:** `NSEC_PER_SEC`, `get_current_time_msec`, `timespec_to_msec`, `timespec_to_nsec`, `timespec_from_nsec`, `timespec_sub`.
- **Dependencies:** `<time.h>`, fixed-width ints.
- **Integration role:** Shared time math for scheduling, animation timing, frame pacing, and timeout logic.
- **Risks:** `int64_t` conversions can overflow for extreme values; negative intervals and normalization behavior need care.
- **Study notes:** Verify clock source used by `get_current_time_msec` (monotonic vs realtime) since it affects correctness for elapsed-time logic.

### `sources/graphics/wlroots/include/util/token.h`
- **Purpose:** Generate fixed-size random token strings.
- **Important symbols/configuration:** `TOKEN_SIZE 33`, `generate_token(char out[static TOKEN_SIZE]) -> bool`.
- **Dependencies:** bool types.
- **Integration role:** Internal identifiers/secrets for ephemeral auth or object tagging paths (exact usage depends on call sites).
- **Risks:** Security depends on RNG quality and token encoding entropy; fixed length can become an implicit protocol contract.
- **Study notes:** Confirm entropy source and encoding (hex/base64/custom) in implementation.

### `sources/graphics/wlroots/include/util/utf8.h`
- **Purpose:** UTF-8 validation helper.
- **Important symbols/configuration:** `is_utf8(const char *string) -> bool`.
- **Dependencies:** bool types.
- **Integration role:** Input sanitization gate for text-bearing protocol/state paths.
- **Risks:** Validation policy details matter (overlongs, surrogates, noncharacters); behavior on `NULL` not documented here.
- **Study notes:** Inspect implementation strictness and performance characteristics for long strings.

