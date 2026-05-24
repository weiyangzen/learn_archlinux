# Research: sources/graphics/mesa/src/gallium/winsys/virgl/common/virgl_resource_cache.h

Source group: `group-021377-005552d391b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/common/meson.build`

- **Purpose**: Builds a small static helper library (`virglcommon`) for shared virgl winsys logic, currently centered on resource caching.
- **Important symbols/configuration**:
  - `static_library('virglcommon', 'virgl_resource_cache.c', ...)`
  - `gnu_symbol_visibility : 'hidden'` limits exported symbols (good for ABI hygiene in internal libs).
  - `dep_libvirglcommon = declare_dependency(...)` exposes link target + local include dir to downstream Meson targets.
- **Dependencies**:
  - Include dirs: `inc_include`, `inc_src`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`.
  - Build dep: `idep_mesautil` (utility layer used by cache code, e.g., lists/time helpers).
- **Integration role**: Acts as a reusable internal module consumed by virgl winsys components that need cache behavior without duplicating logic.
- **Risks**:
  - Only one C source currently; future shared logic may accidentally bypass this target and fragment behavior.
  - Hidden symbols can break ad-hoc external linking if someone incorrectly expects public visibility.
- **Study notes**:
  - Track where `dep_libvirglcommon` is consumed to map cache call sites.
  - If behavior changes, this build unit is the right boundary for common virgl resource-lifecycle policy.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/common/virgl_resource_cache.c`

- **Purpose**: Implements a timeout-based cache of reusable virgl resource objects, with caller-provided busy/release callbacks.
- **Important symbols/configuration**:
  - `virgl_resource_cache_entry_is_compatible(...)`:
    - `PIPE_BUFFER`: allows size-flexible reuse with constraints (`>= requested`, `<= 2x requested`) plus bind/format/flags/width/target checks.
    - Non-buffer targets: strict `memcmp` equality on full `virgl_resource_params`.
  - `virgl_resource_cache_init(...)`: installs timeout + callback function pointers.
  - `virgl_resource_cache_add(...)`: appends entry, timestamps expiration (`timeout_start/end`), asserts entry not already linked.
  - `virgl_resource_cache_remove_compatible(...)`: scans in list order for first compatible entry; skips busy entry and stops early; opportunistically frees expired entries.
  - `virgl_resource_cache_flush(...)`: releases all entries.
  - Internal ordering assumption: list is in non-decreasing timeout order (used for early-break expiry checks).
- **Dependencies**:
  - `virgl_resource_cache.h` contracts/types.
  - `util/os_time.h` (`os_time_get`, `os_time_timeout`) for microsecond expiry checks.
  - Mesa list utilities via header (`list_for_each_entry_safe`, `list_del`, `list_addtail`).
- **Integration role**: Central reuse policy for virgl resource allocations; reduces churn by reusing compatible idle resources while cleaning stale ones.
- **Risks**:
  - **Ordering invariant sensitivity**: expiry logic assumes append-only chronological order; external misuse of list nodes would break cleanup behavior.
  - **Busy short-circuit behavior**: once a compatible busy entry is found, search stops; can miss later potentially reusable entries if compatibility classes are broad.
  - **`memcmp` on struct params**: relies on fully initialized fields and stable layout; uninitialized padding/fields would cause false mismatches.
  - **Thread-safety**: no locking in this unit; concurrent access must be serialized by caller.
- **Study notes**:
  - Validate how callers set `virgl_resource_params` (especially all fields for non-buffer paths).
  - Confirm timeout units match `os_time_get()` expectations at call sites.
  - Review callback implementations (`entry_is_busy_func`, `entry_release_func`) for lifetime correctness.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/virgl/common/virgl_resource_cache.h`

- **Purpose**: Public interface for virgl resource cache entries, parameters, callbacks, and operations.
- **Important symbols/configuration**:
  - `struct virgl_resource_params`: reuse key (size/bind/format/flags/sampling/dimensions/mips/target).
  - `struct virgl_resource_cache_entry`: intrusive list node + timeout window + params.
  - Callback typedefs:
    - `virgl_resource_cache_entry_is_busy_func`
    - `virgl_resource_cache_entry_release_func`
  - `struct virgl_resource_cache`: resource list + timeout + callbacks + opaque `user_data`.
  - API:
    - `virgl_resource_cache_init`
    - `virgl_resource_cache_add`
    - `virgl_resource_cache_remove_compatible`
    - `virgl_resource_cache_flush`
    - inline `virgl_resource_cache_entry_init` (params assignment only).
- **Dependencies**:
  - `util/list.h` for intrusive linked-list mechanics.
  - `gallium/include/pipe/p_defines.h` for `enum pipe_texture_target` and related Gallium constants.
  - Standard `<stdint.h>` and `bool`-using types (via included headers).
- **Integration role**: Defines the contract between generic cache logic and backend-specific resource objects managed through embedding/wrapping `virgl_resource_cache_entry`.
- **Risks**:
  - API docs warn that adding an already-cached entry is undefined; misuse can corrupt list state.
  - Entry init helper does not initialize list pointers/time fields; caller must ensure proper lifecycle before add/remove.
  - No explicit ownership/threading annotations; integration must establish them externally.
- **Study notes**:
  - Map which concrete virgl resource structs embed `virgl_resource_cache_entry`.
  - Check whether all param fields are deterministically filled before cache lookup/add to avoid compatibility drift.

