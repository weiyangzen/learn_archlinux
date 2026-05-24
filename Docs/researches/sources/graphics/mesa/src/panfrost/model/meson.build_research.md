# Research: sources/graphics/mesa/src/panfrost/model/meson.build

Source group: `group-021742-0be9648c4e2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/model/meson.build`
- **Purpose:** Defines build wiring for the Panfrost GPU model module (`pan_model.h` + `pan_model.c`).
- **Important configuration:**
  - Builds `panfrost_model_lib` as a **static library**.
  - `gnu_symbol_visibility : 'hidden'` reduces exported symbol surface.
  - `build_by_default : false` means it is built only when pulled in by dependents.
  - Applies `no_override_init_args` in `c_args` (project-level compile policy hook).
- **Dependencies exposed:** `libpanfrost_model_dep` exports link target plus include dirs: `inc_include`, `inc_src`, `inc_panfrost`.
- **Integration role:** Provides a reusable dependency object for other Panfrost/Mesa subcomponents that need GPU model lookup/capabilities.
- **Risks:** If include-dir contract changes upstream, dependents can break subtly; static-only linkage means no runtime symbol-level validation.

### `sources/graphics/mesa/src/panfrost/model/pan_model.c`
- **Purpose:** Implements the canonical table of supported Mali models and lookup API `pan_get_model()`.
- **Important symbols/configuration:**
  - Macro families (`MIDGARD_MODEL`, `BIFROST_MODEL`, `VALHALL_MODEL`, `FIFTHGEN_MODEL`) normalize table entry construction.
  - Revision sentinels:
    - `GPU_REV_NONE` (`~0`) = anisotropy unsupported on all revs.
    - `GPU_REV_ALL` (`PAN_REV(0,0)`) = anisotropy supported on all revs.
  - Per-model data includes:
    - marketing name (`name`)
    - perf-counter set string (`performance_counters`)
    - tilebuffer color/z defaults
    - optional throughput rates (pixel/texel/fma)
    - quirks (`no_hierarchical_tiling`, `max_4x_msaa`)
  - `pan_get_model(uint64_t gpu_id, uint32_t gpu_variant)`:
    - derives `gpu_prod_id` via `pan_prod_id(gpu_id)`
    - linear scans `pan_model_list`
    - matches both `gpu_prod_id` and `gpu_variant`.
- **Dependencies:** Uses `pan_model.h` inline helpers/macros (`pan_prod_id`, `PAN_PROD_ID`, `PAN_REV`, `ARRAY_SIZE`).
- **Integration role:** Acts as a hardware capability registry used to gate driver behavior by exact GPU model/revision/variant.
- **Risks:**
  - Manual table maintenance; stale/missing entries cause unsupported GPUs or wrong tuning defaults.
  - Same product ID with multiple variants (e.g., `G310`) increases mismatch risk if variant parsing upstream is wrong.
  - Linear lookup is fine now (small table) but assumes bounded growth.

### `sources/graphics/mesa/src/panfrost/model/pan_model.h`
- **Purpose:** Public model interface and GPU-ID decoding utilities for Panfrost.
- **Important symbols/configuration:**
  - Bitfield extractors for GPU ID layout: `PAN_ARCH_*`, `PAN_PRODUCT_MAJOR`, `PAN_VERSION_*`.
  - ID constructors:
    - `MIDGARD_PROD_ID(x)` for legacy IDs.
    - `PAN_PROD_ID(arch_major, arch_minor, prod_major)` for Bifrost+ style IDs.
    - `PAN_REV(ver_major, ver_minor)` for `rXpY` revision encoding.
  - Core struct `pan_model` captures:
    - identity (`gpu_prod_id`, `gpu_variant`, `name`)
    - perf counter namespace
    - revision-gated anisotropy support
    - tilebuffer defaults
    - approximate shader-core rates
    - architecture quirks flags.
  - Inline helpers:
    - `pan_arch(gpu_id)` maps old Midgard IDs to arch 4/5; otherwise uses encoded major arch.
    - `pan_prod_id(gpu_id)` chooses Midgard vs new-style product ID path.
    - `pan_rev(gpu_id)` extracts revision.
- **Dependencies:** `<stdbool.h>`, `<stdint.h>`, and Mesa `util/macros.h` (`BITFIELD_RANGE`).
- **Integration role:** Shared contract between lookup table implementation and driver call sites that classify hardware and gate features.
- **Risks:**
  - Hardcoded Midgard switch in `pan_arch()` must stay in sync with supported legacy IDs.
  - Incorrect assumptions about GPU ID bit layout would cascade into wrong model selection/features.
- **Study notes:** Understanding `pan_prod_id()` + `gpu_variant` pairing is key; product ID alone is not always sufficient to identify capabilities.

