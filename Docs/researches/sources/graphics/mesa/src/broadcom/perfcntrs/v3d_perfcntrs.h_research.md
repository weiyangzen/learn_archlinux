# Research: sources/graphics/mesa/src/broadcom/perfcntrs/v3d_perfcntrs.h

Source group: `group-020822-9c2d84ba0eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/perfcntrs/meson.build`
- **Purpose**: Defines how Broadcom V3D performance-counter support is built, including per-GPU-version static libs and an aggregate `broadcom_perfcntrs` static library.
- **Important symbols/config**:
  - `files_per_version = files('v3dx_counter.c')` is compiled once per `v3d_versions`.
  - `-DV3D_VERSION=<ver>` drives macro-specialized symbols from shared source.
  - `per_version_libs` collects `v3d-perfcntrs-v<ver>` static libraries.
  - `libbroadcom_perfcntrs` links base file (`v3d_perfcntrs.c`) with all per-version libs.
  - `build_by_default : false` means this target is opt-in via dependency graph.
  - `idep_broadcom_perfcntrs` exports link/include dependency.
- **Dependencies**:
  - Build deps: `dep_v3d_hw`, `dep_libdrm`, `dep_valgrind`, `idep_mesautil`.
  - Include dirs: `inc_src`, `inc_include`, `inc_broadcom`.
- **Integration role**:
  - Appended to `v3d_libs`, so V3D stack can consume perf counter functionality.
  - Per-version codegen pattern avoids duplicate source files while producing versioned entry points.
- **Risks**:
  - Missing/incorrect `v3d_versions` entries can silently omit support for a hardware generation.
  - Version macro mismatch can break `v3d_X(...)` dispatch expectations at link/runtime.
- **Study notes**:
  - Track where `v3d_versions`, `v3d_xml_pack`, and `v3d_X` are defined to understand full dispatch chain.

---

### `sources/graphics/mesa/src/broadcom/perfcntrs/v3d_perfcntrs.c`
- **Purpose**: Implements lifecycle for `v3d_perfcntrs` container and pre-populates index and name lookup structures.
- **Important symbols/config**:
  - Dual include trick:
    - `#define v3dX(x) v3d42_##x` + `#include "v3dx_counter.h"`
    - `#define v3dX(x) v3d71_##x` + `#include "v3dx_counter.h"`
  - `v3d_perfcntrs_init(devinfo, fd)` allocates object, hash table, per-counter pointer array, and fills all counters.
  - `v3d_perfcntrs_fini()` destroys hash table and ralloc tree.
  - Uses `v3d_X(devinfo, perfcounters_num/get)` for device-version-specific behavior.
- **Dependencies**:
  - Mesa utils: hash table, `ralloc`, logging.
  - V3D helpers: device info and dispatch utility macros.
- **Integration role**:
  - Central entry point for clients needing counter metadata by index or name.
  - Bridges versioned counter providers (`v3dx_counter.c`) into one uniform object.
- **Risks**:
  - `v3d_X(..., perfcounters_get)` return is not null-checked before hash insertion; a failed counter fetch could lead to invalid dereference.
  - Assumes all counters are fetchable during init; partial failures currently abort only on earlier allocation failures.
- **Study notes**:
  - Confirm how `v3d_X` chooses between `v3d42_*`/`v3d71_*` (likely by `devinfo->ver`).

---

### `sources/graphics/mesa/src/broadcom/perfcntrs/v3d_perfcntrs.h`
- **Purpose**: Public interface and data model for V3D perf-counter descriptor storage and lookup.
- **Important symbols/config**:
  - `struct v3d_perfcntr_desc`: `index`, `name`, `category`, `description`.
  - `struct v3d_perfcntrs`: fd, device info, max count, descriptor array, hash table.
  - API: `v3d_perfcntrs_init`, `v3d_perfcntrs_fini`.
  - Inline lookup helpers:
    - `v3d_perfcntrs_get_by_index` with bounds check.
    - `v3d_perfcntrs_get_by_name` via `_mesa_hash_table_search`.
- **Dependencies**:
  - `util/hash_table.h` and forward-declared `v3d_device_info`.
- **Integration role**:
  - Defines stable contract for other Broadcom/V3D components querying counter metadata.
- **Risks**:
  - Lookup helpers assume `perfcounters` and internal members are initialized; callers must enforce lifecycle correctness.
- **Study notes**:
  - `fd` presence in struct indicates runtime kernel-query path is first-class, not just static table mode.

---

### `sources/graphics/mesa/src/broadcom/perfcntrs/v3dx_counter.c`
- **Purpose**: Implements per-version counter-count and counter-fetch functions generated through `v3dX(...)` macro substitution.
- **Important symbols/config**:
  - `v3dX(perfcounters_num)`:
    - Uses `devinfo->max_perfcnt` when available.
    - Falls back to compile-time `v3d_performance_counters` table size.
  - `v3dX(perfcounters_get)`:
    - Allocates descriptor, fills from either kernel ioctl or static table.
    - Runtime path: `DRM_IOCTL_V3D_PERFMON_GET_COUNTER`.
    - Fallback path: `v3d_performance_counters[index][...]`.
    - Stores descriptor in `perfcounters->perfcnt[index]`.
- **Dependencies**:
  - Kernel UAPI: `drm-uapi/v3d_drm.h`.
  - V3D common tables/macros/utilities.
  - Mesa logging + allocation.
- **Integration role**:
  - Backend provider used by `v3d_perfcntrs_init` to materialize descriptors.
  - Supports both modern kernel-exposed metadata and legacy static metadata.
- **Risks**:
  - On ioctl failure, function returns `NULL` after allocating `counter` (potential leak within ralloc tree until global cleanup).
  - `ralloc_strdup` results are not individually checked for allocation failure.
  - Uses `perfcounters->perfcnt` as parent context for strdup while descriptor is allocated under `perfcounters`; ownership is still within same tree but worth validating intent.
- **Study notes**:
  - `devinfo->max_perfcnt` acts as capability switch between dynamic-kernel and static-table metadata modes.

---

### `sources/graphics/mesa/src/broadcom/perfcntrs/v3dx_counter.h`
- **Purpose**: Template header for generating per-version function prototypes via `v3dX` macro.
- **Important symbols/config**:
  - Declares:
    - `unsigned v3dX(perfcounters_num)(...)`
    - `struct v3d_perfcntr_desc *v3dX(perfcounters_get)(...)`
  - Requires includer to define `v3dX(x)` before inclusion.
- **Dependencies**:
  - Forward declarations only (`v3d_device_info`, `v3d_perfcntrs`, descriptor type).
- **Integration role**:
  - Enables one source/header pair to produce multiple symbol sets (`v3d42_*`, `v3d71_*`, etc.) without code duplication.
- **Risks**:
  - Inclusion without defining `v3dX` will produce invalid declarations or build errors.
  - Macro-based API generation can reduce readability for new contributors.
- **Study notes**:
  - Read together with Meson `-DV3D_VERSION=` and callsite `v3d_X(...)` to understand full compile-time + runtime dispatch layering.

