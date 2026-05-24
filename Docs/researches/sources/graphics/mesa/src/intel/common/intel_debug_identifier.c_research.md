# Research: sources/graphics/mesa/src/intel/common/intel_debug_identifier.c

Source group: `group-021466-ecc7cb040c05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/common/intel_aux_map.c`
- **Purpose:** Implements Intel AUX-map page-table management (L3/L2/L1) that maps main-surface GPU VAs to aux-surface metadata addresses for compression metadata lookup.
- **Important symbols/config:** `intel_aux_map_context`, `intel_aux_level`, format enum (`INTEL_AUX_MAP_GFX12_64KB`, `INTEL_AUX_MAP_GFX125_1MB`), address masks, `INTEL_AUX_MAP_ENTRY_VALID_BIT`, `state_num` change tracking, per-L1-entry `ref_counts`.
- **Dependencies/integration:** Uses `intel_buffer_alloc` callbacks for pinned mapped buffers, `intel_device_info` for format selection, ISL format/tiling helpers for format bits, `intel_canonical_address`, Mesa util list/ralloc/atomics, and pthread mutex for thread safety.
- **Risks/study notes:** No upper-level table reclamation on unmap can grow table memory over time; conflict mapping returns failure and partial mappings are rolled back; behavior varies by platform-specific page sizes/index split; `state_num` increments indicate when external aux-table flush/rebind may be required.

### `sources/graphics/mesa/src/intel/common/intel_aux_map.h`
- **Purpose:** Public API for aux-map lifecycle, address conversion, format bits, mapping add/remove, and BO enumeration.
- **Important symbols/config:** `INTEL_AUX_MAP_MAIN_PITCH_SCALEDOWN`, `INTEL_AUX_MAP_MAIN_SIZE_SCALEDOWN`, `INTEL_AUX_MAP_META_ALIGNMENT_B`, `INTEL_AUX_MAP_ENTRY_VALID_BIT`.
- **Dependencies/integration:** Exposes opaque `intel_aux_map_context`; drivers provide `intel_mapped_pinned_buffer_alloc`; ISL types used in format-bit helpers.
- **Risks/study notes:** Contract assumes callers align main/aux addresses/sizes to format-dependent granularity; caller must size BO array from `intel_aux_map_get_num_buffers()` before `fill_bos()`.

### `sources/graphics/mesa/src/intel/common/intel_bind_timeline.c`
- **Purpose:** Minimal wrapper around DRM timeline syncobj for bind/unbind sequencing.
- **Important symbols/config:** `syncobj` handle, monotonically increasing `point`, `intel_bind_timeline_bind_begin/end`.
- **Dependencies/integration:** Uses `DRM_IOCTL_SYNCOBJ_CREATE/TIMELINE_WAIT/DESTROY`, `intel_ioctl`, `simple_mtx`.
- **Risks/study notes:** `finish()` blocks until last point signals (`INT64_MAX` timeout) to avoid KMD timeout side effects from unsignaled unbind work.

### `sources/graphics/mesa/src/intel/common/intel_bind_timeline.h`
- **Purpose:** Struct and function declarations for bind timeline synchronization.
- **Important symbols/config:** `struct intel_bind_timeline { mutex, syncobj, point }`.
- **Dependencies/integration:** Shared by components submitting bind-related work that need consistent wait-point semantics.
- **Risks/study notes:** Call order matters: `init` before use, paired `bind_begin`/`bind_end` for mutex correctness.

### `sources/graphics/mesa/src/intel/common/intel_buffer_alloc.h`
- **Purpose:** Defines generic mapped+pinned buffer abstraction used by shared Intel common code.
- **Important symbols/config:** `struct intel_buffer` (`gpu`, `gpu_end`, `map`, `driver_bo`), allocator vtable `alloc/free`.
- **Dependencies/integration:** Driver backends implement callbacks; consumed by aux-map and other common alloc users.
- **Risks/study notes:** Lifetime and pinning guarantees are external; misuse can break GPU VA stability assumptions.

### `sources/graphics/mesa/src/intel/common/intel_common.c`
- **Purpose:** Common device-info post-processing and compute-thread throttling heuristics/tables.
- **Important symbols/config:** `intel_common_update_device_info`, `intel_compute_engine_async_threads_limit`, `intel_compute_threads_group_dispatch_size`.
- **Dependencies/integration:** Pulls engine info via `intel_engine_*`, sets `devinfo` fields used broadly by drivers; reads debug flag `DEBUG_NO_VRT`.
- **Risks/study notes:** Throttle logic is spec-table encoded with generation splits (`verx10 >= 200` vs older); incorrect limits can affect perf/stability of async compute behavior.

### `sources/graphics/mesa/src/intel/common/intel_common.h`
- **Purpose:** Declarations for device-info update and compute throttling helpers.
- **Important symbols/config:** API surface for async thread limit outputs and dispatch size categorization.
- **Dependencies/integration:** Called by driver init/state programming paths.
- **Risks/study notes:** Output values are hardware-encoded settings, not raw thread counts.

### `sources/graphics/mesa/src/intel/common/intel_compute_slm.c`
- **Purpose:** Encodes/rounds Shared Local Memory sizes for different generations, including Xe2 non-power-of-two tables.
- **Important symbols/config:** `intel_compute_slm_calculate_size`, `intel_compute_slm_encode_size`, preferred SLM allocation tables and `intel_compute_preferred_slm_calc_encode_size`.
- **Dependencies/integration:** Uses `intel_device_info` limits and EU/thread topology helpers.
- **Risks/study notes:** Gen>=20 uses lookup tables with explicit allowed sizes/encodings; earlier gens enforce power-of-two/minimums; wrong encode can misprogram interface descriptors.

### `sources/graphics/mesa/src/intel/common/intel_compute_slm.h`
- **Purpose:** Public declarations for SLM sizing/encoding utilities.
- **Important symbols/config:** Three APIs: calculate bytes, encode size, compute preferred per-subslice encode.
- **Dependencies/integration:** Used by compiler/backend state emission.
- **Risks/study notes:** Callers must pass generation consistent with programming model (`ver` vs `verx10` conventions in call sites).

### `sources/graphics/mesa/src/intel/common/intel_debug_identifier.c`
- **Purpose:** Writes/parses tagged debug identifier blocks into buffers for hang/debug correlation.
- **Important symbols/config:** 32-byte magic identifier array, block types (`DRIVER`, `FRAME`, `END`), `intel_debug_write_identifiers`, `intel_debug_get_identifier_block`.
- **Dependencies/integration:** Uses `PACKAGE_VERSION` and `MESA_GIT_SHA1`; linked with debug frame-range globals (`intel_debug_batch_frame_start/stop`).
- **Risks/study notes:** Relies on caller-provided output buffer capacity; asserts guard overflow but runtime robustness depends on build/assert config.

### `sources/graphics/mesa/src/intel/common/intel_debug_identifier.h`
- **Purpose:** Defines on-buffer debug block format and APIs.
- **Important symbols/config:** `enum intel_debug_block_type`, block structs with length-prefixed records.
- **Dependencies/integration:** Shared between producers and consumers of debug/hang metadata streams.
- **Risks/study notes:** Binary layout compatibility matters; changing struct semantics affects tooling parsers.

### `sources/graphics/mesa/src/intel/common/intel_engine.c`
- **Purpose:** Dispatch layer for engine queries/counts across i915 and Xe backends.
- **Important symbols/config:** `intel_engine_get_info`, `intel_engines_count`, `intel_engines_supported_count`, class-string conversion.
- **Dependencies/integration:** Calls backend-specific engine query + GuC semaphore capability checks.
- **Risks/study notes:** Compute engine support is gated by semaphore functionality, not only enumeration presence.

### `sources/graphics/mesa/src/intel/common/intel_engine.h`
- **Purpose:** Common engine info structures and API declarations.
- **Important symbols/config:** `intel_engine_class_instance`, flexible-array `intel_query_engine_info`.
- **Dependencies/integration:** Used by context creation/scheduler setup code.
- **Risks/study notes:** `num_engines` controls flex-array bounds; backend allocators must size correctly.

### `sources/graphics/mesa/src/intel/common/intel_gem.c`
- **Purpose:** GEM utility wrappers and backend dispatch for capabilities/context/timestamp operations.
- **Important symbols/config:** `intel_gem_supports_syncobj_wait`, context APIs (mostly i915), timestamp/correlation APIs (Xe path), `intel_gem_wait_on_get_param`.
- **Dependencies/integration:** Uses `intel_ioctl`, i915 and Xe backend modules, `os_time` for polling deadlines.
- **Risks/study notes:** Some features are backend-specific (e.g., correlate timestamps unsupported on i915); polling loops depend on timeout and kernel responsiveness.

### `sources/graphics/mesa/src/intel/common/intel_gem.h`
- **Purpose:** Public GEM helper declarations and shared inline helpers.
- **Important symbols/config:** `intel_canonical_address`, `intel_48b_address`, robust `intel_ioctl` retry loop, context flags, exec retry tuning constants.
- **Dependencies/integration:** Included widely by command submission paths and common utilities.
- **Risks/study notes:** Address canonicalization assumptions are 48-bit VA model based; misuse in nonconforming address spaces could be problematic.

### `sources/graphics/mesa/src/intel/common/intel_genX_state_brw.h`
- **Purpose:** Gen-parameterized helper to program PS dispatch enable fields with PRM rule handling.
- **Important symbols/config:** `intel_set_ps_dispatch_state` logic for SIMD8/16/32, fast-clear/resolve restrictions, per-sample dispatch constraints, multi-polygon dispatch (Gfx12+/20+ paths).
- **Dependencies/integration:** Requires generated GENX structs/macros and `brw_fs_prog_data`.
- **Risks/study notes:** Heavily spec-conditional by `GFX_VER`; wrong combination can violate hardware requirements and cause rendering issues/hangs.

### `sources/graphics/mesa/src/intel/common/intel_genX_state_elk.h`
- **Purpose:** ELK counterpart of PS dispatch state setup for older pipeline data types.
- **Important symbols/config:** Similar SIMD dispatch gating, but with `elk_fs_prog_data` and older feature scope (up to Gfx8).
- **Dependencies/integration:** Guarded to prevent inclusion on unsupported generations.
- **Risks/study notes:** Compile-time generation guards are strict; misuse across gen families is intentionally blocked.

### `sources/graphics/mesa/src/intel/common/intel_guardband.h`
- **Purpose:** Inline computation of clipper guardband bounds in NDC based on viewport/drawing rectangle transform.
- **Important symbols/config:** `intel_calculate_guardband_size`, gen-based guardband limits (8K SNB vs 16K Gfx7+), SNB odd-dimension workaround disabling guardband clip.
- **Dependencies/integration:** Uses `GFX_VER`, min/max macros.
- **Risks/study notes:** Mathematical edge case when `m00`/`m11` is zero returns degenerate bounds; workaround is correctness/stability critical on SNB.

### `sources/graphics/mesa/src/intel/common/intel_hang_dump.h`
- **Purpose:** Binary format definitions for Intel hang dump capture/replay blocks.
- **Important symbols/config:** magic/version, block enums (`HEADER`, `BO`, `MAP`, `EXEC`, `HW_IMAGE`, `VM_FLAGS`), VM property enums/structs.
- **Dependencies/integration:** Shared contract between dump producers and replay/simulation consumers.
- **Risks/study notes:** Versioning discipline required; no compression yet; structure packing/ABI assumptions should stay consistent across tools.

### `sources/graphics/mesa/src/intel/common/intel_l3_config.c`
- **Purpose:** Selects validated L3 cache partition configs per platform/gen and computes closest config by weight metrics.
- **Important symbols/config:** Per-platform config tables, `intel_get_l3_config`, `intel_get_default_l3_config`, `intel_diff_l3_weights`, partition/URB size helpers.
- **Dependencies/integration:** Depends on `intel_device_info` platform IDs and helper predicates (`intel_device_info_is_*`).
- **Risks/study notes:** Some platforms intentionally use empty config list (fixed/all-way allocation); compatibility metric is asymmetric for required partitions (SLM/DC/URB).

### `sources/graphics/mesa/src/intel/common/intel_l3_config.h`
- **Purpose:** Public types/APIs for L3 partition configs, weight selection, and URB-related sizing/config derivation.
- **Important symbols/config:** `enum intel_l3_partition`, `intel_l3_config`, `intel_l3_weights`, `intel_urb_config`, `intel_urb_deref_block_size`.
- **Dependencies/integration:** Consumed by URB programming and tiled rendering heuristics.
- **Risks/study notes:** Partition enum includes legacy and modern (`TC`) fields; callers must handle `NULL` L3 config on platforms with fixed behavior.

### `sources/graphics/mesa/src/intel/common/intel_measure.c`
- **Purpose:** Runtime GPU/CPU measurement framework driven by `INTEL_MEASURE` env, collecting timestamped snapshots and writing CSV.
- **Important symbols/config:** Global `config`, flags (`draw/rt/shader/batch/frame`), control FIFO runtime trigger, ringbuffer aggregation, frame interval logic, overflow warnings.
- **Dependencies/integration:** Uses `intel_device_info_timebase_scale`, util debug parsing, OS time, pthread/list, per-driver snapshot submission.
- **Risks/study notes:** Global static config is process-wide and initialized once; buffer/batch overflow drops data; FIFO control parsing errors disable capture; correctness depends on timestamp completion checks.

### `sources/graphics/mesa/src/intel/common/intel_measure.h`
- **Purpose:** Data model and API for measurement snapshots, batches, ringbuffered results, and collection entry points.
- **Important symbols/config:** snapshot/event enums, `intel_measure_config`, `intel_measure_device`, `intel_measure_batch`, callback for releasing processed batches.
- **Dependencies/integration:** Used by Vulkan/OpenGL Intel drivers (`device_type` distinguishes).
- **Risks/study notes:** Flexible-array structs require careful allocation sizing; odd formatting artifact (`;` line in buffered_result) is syntactically harmless but worth cleanup awareness.

### `sources/graphics/mesa/src/intel/common/intel_pixel_hash.h`
- **Purpose:** Inline algorithms to build 2/3/N-way pixel hashing tables for slice/subslice/pixel-pipe load distribution.
- **Important symbols/config:** `intel_compute_pixel_hash_table_3way`, generalized `intel_compute_pixel_hash_table_nway` with mask-based weighted frequencies and custom permutations.
- **Dependencies/integration:** Uses util math/bit helpers; intended for hardware hashing table programming paths.
- **Risks/study notes:** Algorithm relies on nontrivial permutation properties for locality/load balance; incorrect mask assumptions can skew distribution for small primitives.

### `sources/graphics/mesa/src/intel/common/intel_sample_positions.c`
- **Purpose:** Defines canonical MSAA sample locations for 1x/2x/4x/8x/16x.
- **Important symbols/config:** `intel_sample_positions_{1x,2x,4x,8x,16x}` arrays.
- **Dependencies/integration:** Referenced by sample-state programming for GL/Vulkan standard sample locations.
- **Risks/study notes:** Ordering constraints (notably 8x monotonic centroid-distance requirement) are intentional and hardware-sensitive.

### `sources/graphics/mesa/src/intel/common/intel_sample_positions.h`
- **Purpose:** Declarations and helper macros for consuming standard sample positions in GEN command structs.
- **Important symbols/config:** `intel_get_sample_positions(samples)`, `INTEL_SAMPLE_POS_*` macro families, clamped offset assignment macro.
- **Dependencies/integration:** Included by state emission code with GEN field-prefix variations.
- **Risks/study notes:** Invalid sample count triggers `UNREACHABLE`; macro expansion depends on exact field naming conventions.

### `sources/graphics/mesa/src/intel/common/intel_tiled_render.h`
- **Purpose:** Inline heuristics for tile-based rendering dimensions based on cache budget, framebuffer size, and estimated per-fragment footprint.
- **Important symbols/config:** `intel_calculate_tile_cache_size`, `intel_calculate_surface_pixel_size`, `intel_calculate_tile_dimensions`.
- **Dependencies/integration:** Uses L3 partition APIs and ISL surface format metadata.
- **Risks/study notes:** Heuristic targets half of `ALL` partition when no `TC`; assumes TBIMR pixel hashing mode; may underutilize/over-thrash if pixel-size estimate is inaccurate.

### `sources/graphics/mesa/src/intel/common/intel_urb_config.c`
- **Purpose:** Computes URB entry counts/start offsets for graphics pipeline stages, plus mesh/task URB partitioning.
- **Important symbols/config:** `intel_get_urb_config`, `intel_get_mesh_urb_config`, granularity/min-entry constraints, push-constant reservation, deref block-size selection rules.
- **Dependencies/integration:** Uses L3-derived URB size (`intel_get_l3_config_urb_size`), shader stage enums, debug option `INTEL_MESH_TASK_URB_SHARE`.
- **Risks/study notes:** Encodes many PRM constraints (alignment, minima, stage ordering); bad sizing can violate hardware limits; Gfx12LP compute-reserved URB subtraction is easy to miss.

### `sources/graphics/mesa/src/intel/common/intel_uuid.c`
- **Purpose:** Computes Vulkan-style device UUID and driver UUID.
- **Important symbols/config:** device UUID packed from PCI identity/location fields; driver UUID via BLAKE3 over `PACKAGE_VERSION + MESA_GIT_SHA1 + has_bit6_swizzle`.
- **Dependencies/integration:** `intel_device_info`, `mesa-blake3`, build-generated SHA/version macros.
- **Risks/study notes:** Device UUID format is cross-driver contract; changing struct layout/inputs can break interop expectations.

### `sources/graphics/mesa/src/intel/common/intel_uuid.h`
- **Purpose:** Declarations for UUID computation helpers.
- **Important symbols/config:** `intel_uuid_compute_device_id`, `intel_uuid_compute_driver_id`.
- **Dependencies/integration:** Used by API layers that expose UUIDs to userspace.
- **Risks/study notes:** Caller must provide correct output size (commonly 16 bytes).

### `sources/graphics/mesa/src/intel/common/meson.build`
- **Purpose:** Build manifest for `libintel_common` static library and related tests/dependencies.
- **Important symbols/config:** `files_libintel_common` source list, `libintel_common` static target, include dirs, link dependencies (`libisl`, `libdrm`, threads, genxml, mesautil, intel_dev), optional Android/test wiring.
- **Dependencies/integration:** Central integration point that assembles common Intel code for both i915/Xe paths and generates per-GFX `mi_builder_test` executables.
- **Risks/study notes:** Source list drift here can silently omit new common modules; test build gated by `with_tests` and install option consistency checks.

### `sources/graphics/mesa/src/intel/common/mi_builder.h`
- **Purpose:** Large header-only DSL for emitting MI command-stream operations, value abstraction, arithmetic/control-flow helpers, and self-modifying batch support.
- **Important symbols/config:** `mi_builder`, `mi_value` types (imm/mem/reg32/reg64), GPR refcount allocator, copy/store/memcpy/memset helpers, MI_MATH ops (`mi_iadd`, comparisons, shifts, div helpers), goto/loop macros, relocation tokens, generation-gated fencing/predication behavior.
- **Dependencies/integration:** Requires client-provided `__gen_*` hooks and GENXML pack macros; tightly coupled with `intel_device_info` and generation compile-time defines.
- **Risks/study notes:** High complexity and heavy `#if` matrix across gens; correctness depends on fencing/predication subtleties (especially Gfx12.5+/Gfx20 memory ordering); improper ref/unref of temporary GPR-backed values can corrupt emitted logic.

