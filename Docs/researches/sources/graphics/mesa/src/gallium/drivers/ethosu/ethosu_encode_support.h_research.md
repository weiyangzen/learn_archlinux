# Research: sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_encode_support.h

Source group: `group-021025-636f0b0b58a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/.clang-format`
- **Purpose:** Local formatting policy entry; inherits parent style.
- **Important symbols/config:** `BasedOnStyle: InheritParentConfig`, `DisableFormat: false`.
- **Dependencies:** Relies on parent `.clang-format` higher in tree.
- **Integration role:** Ensures Ethos-U driver files follow repo-wide formatting.
- **Risks / study notes:** Minimal risk; behavior changes if parent config changes.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/decode.py`
- **Purpose:** Decodes binary command dumps into readable `EMIT(...)` register-style output using XML register metadata.
- **Important symbols/config:** `Parser`, `Reg`, `Enum`, `mask`; parses `--xml` and `--dump`; unpacks records as `struct.unpack("<hIh", cmd)`.
- **Dependencies:** `gen_parser.py` types/parsing; `registers.xml`-compatible schema.
- **Integration role:** Debug/analysis utility for validating generated Ethos-U command streams.
- **Risks / study notes:** Assumes fixed 8-byte command record format and `target` enum presence; unknown offsets are printed raw.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_cmd.c`
- **Purpose:** Core command-stream emitter: converts lowered/scheduled operations into Ethos-U CMD0/CMD1 register writes and op triggers.
- **Important symbols/config:** `EMIT0/EMIT1`, `ethosu_cmd0_changed/ethosu_cmd1_changed` dedup, `ethosu_emit_cmdstream`, scaling helpers (`pooling_emit_ofm_scaling`, `eltwise_emit_ofm_scaling*`), dependency/wait logic (`get_wait_dependency`), block dependency (`calc_blockdep`).
- **Dependencies:** `ethosu_ml.h` data model, generated `ethosu_registers.h` macros, scheduler output (`block_config`), coefficient layout, Mesa util dynarray/macros.
- **Integration role:** Final compile stage before submission; consumes operations from lowering/scheduling and produces executable NPU program.
- **Risks / study notes:** High complexity and U65/U85 divergence; potential subtle bugs in dedup/state carry, scalar detection (`ifm2.scalar != 0`), memory conflict approximation, and blockdep overlap heuristics.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_cmd.h`
- **Purpose:** Public interface for command emission.
- **Important symbols/config:** `void ethosu_emit_cmdstream(struct ethosu_subgraph *subgraph);`
- **Dependencies:** `ethosu_ml.h` for `ethosu_subgraph`.
- **Integration role:** Used by ML pipeline after lowering to generate hardware commands.
- **Risks / study notes:** Thin header; correctness depends entirely on `ethosu_cmd.c`.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_coefs.c`
- **Purpose:** Builds coefficient blobs (bias/scale + encoded weights + LUT storage) placed in `COEFS_REGION`.
- **Important symbols/config:** `encode_bias_scale_u65/u85`, `fill_scale_and_biases`, `fill_coefs`, `fill_lut`; 10-byte per-channel entries with arch-specific packing/alignment.
- **Dependencies:** `ethosu_quantize_scale`, `ml_reorder_encode_weights`, operation/tensor quant metadata.
- **Integration role:** Produces buffers later referenced by command registers (`NPU_SET_SCALE_*`, `NPU_SET_WEIGHT_*`).
- **Risks / study notes:** Realloc-heavy growth and hardcoded packing assumptions; U65/U85 format mismatch would break inference silently.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_coefs.h`
- **Purpose:** Declares coefficient and LUT fill entry points.
- **Important symbols/config:** `fill_coefs(...)`, `fill_lut(...)`.
- **Dependencies:** `ethosu_ml.h` structures.
- **Integration role:** Called during lowering for conv/LUT-backed ops.
- **Risks / study notes:** API assumes caller-prepared operation fields and valid tensor data.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_device.c`
- **Purpose:** Gallium/DRM device glue: screen/context/resource management and ML callback wiring.
- **Important symbols/config:** debug flags via `ETHOSU_DEBUG`; BO create/map/wait ioctl flow; `set_device_arch` (U65 vs U85 ublock/capability setup); `ethosu_screen_create`, `ethosu_ml_device_create`.
- **Dependencies:** libdrm Ethos-U ioctls (`drm-uapi/ethosu_accel.h`), Gallium `pipe_*` interfaces, `ethosu_ml.c` callbacks.
- **Integration role:** Runtime platform layer that exposes Ethos-U as a Gallium ML device.
- **Risks / study notes:** Heavy `assert` usage for ioctl failures; limited graceful error handling; arch detection override (`force_u85`) can mask hardware-specific issues.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_device.h`
- **Purpose:** Core device-side types/macros and debug controls.
- **Important symbols/config:** `enum ethosu_dbg`, `DBG_ENABLED`, `ethosu_ml_device` (arch traits), `ethosu_screen`, `ethosu_resource`.
- **Dependencies:** Gallium pipe headers + Ethos-U DRM UAPI.
- **Integration role:** Shared ABI between device, ML pipeline, and scheduler/command code.
- **Risks / study notes:** Central place for hardware capability assumptions (`max_concurrent_blocks`, ublock geometry).

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_encode.cpp`
- **Purpose:** C++ bridge around Arm MLW encoder to reorder/encode raw weights for Ethos-U.
- **Important symbols/config:** `ml_reorder_encode_weights`, traversal selection (`Depthwise/PartKernel/DepthFirst`), zero-point transforms (`apply_zero_point_*`), U65 vs U85 ordering class selection.
- **Dependencies:** `ethosu_encode_support.h` classes, `mlw_encode.h` API, operation block config/kernel metadata.
- **Integration role:** Called by `fill_weights` in coefficient path before command emission.
- **Risks / study notes:** Dynamic allocation + external encoder error handling path; correctness is sensitive to tensor layout/shape and traversal mode.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_encode.h`
- **Purpose:** C-facing declaration for weight reorder/encode function.
- **Important symbols/config:** `ml_reorder_encode_weights(...)` in `extern "C"` guard.
- **Dependencies:** `ethosu_ml.h`.
- **Integration role:** Connects C code (`ethosu_coefs.c`) to C++ implementation.
- **Risks / study notes:** Interface exposes raw pointers/lengths; ownership contract (`weights` allocated by encoder) must be followed.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_encode_support.h`
- **Purpose:** Large helper framework implementing detailed weight traversal/order generation for U65/U85.
- **Important symbols/config:** `WeightTransformParam`, `EthosU85WeightOrdering`, `EthosUWeightOrdering`, sparsity tracker, stateful `GetNext` iteration and padding logic.
- **Dependencies:** STL + math utilities; consumed by `ethosu_encode.cpp`.
- **Integration role:** Encapsulates architecture-specific stream ordering logic expected by hardware encoder path.
- **Risks / study notes:** Very stateful and branch-heavy; high regression risk in save/restore iteration state, padding, sparse/depthwise edge conditions.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_lower.c`
- **Purpose:** Lowers Gallium ML ops into internal Ethos-U operations, allocates tensor addresses, prepares coefficients/LUT/DMA.
- **Important symbols/config:** `ethosu_lower_graph`, per-op lowerers (`*_convolution`, `*_pooling`, `*_eltwise`, `*_lut`, etc.), layout choice (`NHCWB16` heuristic), feature-map stride/address setup.
- **Dependencies:** `pipe_ml_operation` API, scheduler (`ethosu_sched_operation`), coefficient builder (`fill_coefs/fill_lut`), tensor registry in `ethosu_ml.c`.
- **Integration role:** Front half of compile pipeline; transforms generic ML graph into hardware-ready op list.
- **Risks / study notes:** Many operation-specific rules and special cases (PAD/RESHAPE/CONCAT offsets, scalar-vs-buffer IFM2, LUT quant math); easy place for shape/offset bugs.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_lower.h`
- **Purpose:** Declares graph lowering entry point.
- **Important symbols/config:** `ethosu_lower_graph(...)`.
- **Dependencies:** `ethosu_ml.h`.
- **Integration role:** Called during subgraph creation prior to cmdstream emission.
- **Risks / study notes:** Minimal surface; behavior concentrated in `.c`.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_ml.c`
- **Purpose:** End-to-end ML subgraph lifecycle: support checks, compile (lower+emit), serialize/deserialize, submission, IO readback, destruction.
- **Important symbols/config:** `ethosu_ml_operation_supported`, `ethosu_ml_subgraph_create`, `ethosu_ml_subgraph_serialize/deserialize`, `ethosu_ml_subgraph_invoke`, `ethosu_quantize_scale`.
- **Dependencies:** `ethosu_lower.c`, `ethosu_cmd.c`, device/screen ioctls, Gallium buffer APIs.
- **Integration role:** Main runtime/control-plane implementation exposed via `pipe_ml_device`.
- **Risks / study notes:** Mixed ownership states (pre/post submission) and manual memory management; `assert`-centric error paths; quantization edge handling is critical shared primitive.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_ml.h`
- **Purpose:** Central data model/constants for Ethos-U backend.
- **Important symbols/config:** memory region IDs (`COEFS_REGION`, `IO_REGION`, `SCRATCH_REGION`, `LUT_REGION`), op/tensor/feature-map/block-config structs, `ETHOSU_MAX_REG_INDEX`, subgraph structure with cmd dedup arrays.
- **Dependencies:** `ethosu_device.h`, Gallium dynarray.
- **Integration role:** Common contract across lowering, scheduling, encoding, command emission, and runtime submission.
- **Risks / study notes:** Any struct field semantic change ripples across all modules; duplicate macro (`IFM_GRANULE`) suggests minor hygiene debt.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_public.h`
- **Purpose:** Public creation API for software-created Ethos-U ML device by spec string.
- **Important symbols/config:** `ethosu_ml_device_create(const char *spec)`.
- **Dependencies:** `pipe_ml_device` forward decl.
- **Integration role:** External entry point outside DRM-screen path.
- **Risks / study notes:** Supported spec format is strict (`GEN-MACS-SRAM`, currently only `65|85-256-*`).

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_sched.c`
- **Purpose:** Scheduler for U65 path: searches SHRAM-fitting block configs and chooses cost-effective tiling.
- **Important symbols/config:** `try_block_config`, `find_block_config`, cost model (IFM/weight fetch), part-kernel heuristic, `ethosu_sched_operation` dispatch to U65/U85 scheduler.
- **Dependencies:** `ethosu_ml.h` shapes/configs, U85 scheduler header.
- **Integration role:** Produces `block_config` consumed later by weight encoding and command emission.
- **Risks / study notes:** Heuristic-heavy optimization with many implicit architecture assumptions; wrong block choice harms performance or invalidates memory layout.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_sched.h`
- **Purpose:** Scheduler API declaration.
- **Important symbols/config:** `ethosu_sched_operation(...)`.
- **Dependencies:** `ethosu_ml.h`.
- **Integration role:** Called by lowering per generated operation.
- **Risks / study notes:** Thin boundary only.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_sched_u85.c`
- **Purpose:** U85-specific scheduler (ported from Vela), including ublock selection and block search for conv/pool/depthwise/eltwise.
- **Important symbols/config:** `find_block_config_u85`, `find_ublock`, `area_fit_u85`, `find_depthwise_config_u85`, `try_block_config_u85`, architecture constants (RAM partitions, granules).
- **Dependencies:** `ethosu_ml.h`, math/float utilities.
- **Integration role:** Provides U85 block configs used by encode+command stages.
- **Risks / study notes:** Contains TODO/hardcoded RAM/macs values and compatibility tables; sensitive to operation validity rules and kernel-first heuristic.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/ethosu_sched_u85.h`
- **Purpose:** U85 scheduler declaration.
- **Important symbols/config:** `find_block_config_u85(...)`.
- **Dependencies:** `ethosu_ml.h`.
- **Integration role:** Included by generic scheduler dispatch.
- **Risks / study notes:** None beyond implementation coupling.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/gen_header.py`
- **Purpose:** Codegen frontend to produce C headers / struct packers / Python enums from XML register definitions.
- **Important symbols/config:** subcommands `c-defines`, `c-pack-structs`, `py-defines`; uses `Parser` from `gen_parser.py`.
- **Dependencies:** register XML + rules-ng parser conventions.
- **Integration role:** Generates `ethosu_registers.h` in build.
- **Risks / study notes:** Build-time dependency; malformed XML/parser errors fail generation.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/gen_parser.py`
- **Purpose:** XML parser and emitter for rules-ng-style register databases; generates macros, enums, packing helpers, command-name lookup.
- **Important symbols/config:** classes `Parser`, `Reg`, `Bitset`, `Field`, `Enum`; validation support via `lxml`; emit functions `dump`, `dump_structs`, `dump_regs_py`.
- **Dependencies:** Expat XML parser; optional `lxml` for schema validation.
- **Integration role:** Shared generator backend for both command decoding tools and compile-time register header generation.
- **Risks / study notes:** Complex parser state machine; variant handling and field type semantics are critical to generated correctness.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/meson.build`
- **Purpose:** Build wiring for Ethos-U Gallium driver components.
- **Important symbols/config:** `custom_target('ethosu_registers.h', ...)`, static library `libethosu`, source list `files_ethosu`, dependency exposure `driver_ethosu`.
- **Dependencies:** Python, `mlw_codec` subdir, libdrm, Mesa util libs.
- **Integration role:** Ensures generated register header and all backend sources build and link into Gallium driver.
- **Risks / study notes:** Codegen target ordering is critical; build breaks if generator scripts or XML change incompatibly.

### `sources/graphics/mesa/src/gallium/drivers/ethosu/registers.xml`
- **Purpose:** Authoritative Ethos-U register database for CMD0/CMD1 definitions and bitfields.
- **Important symbols/config:** Domains `CMD0`/`CMD1`; op codes (`NPU_OP_*`), config regs (`NPU_SET_*`), field masks/shifts used by generated macros.
- **Dependencies:** Parsed by `gen_parser.py` and consumed by `decode.py`.
- **Integration role:** Single source of truth for generated `ethosu_registers.h` and debug decode mapping.
- **Risks / study notes:** Any offset/bitfield error propagates to emitted command stream construction and decode tooling; versioning with hardware spec is essential.

