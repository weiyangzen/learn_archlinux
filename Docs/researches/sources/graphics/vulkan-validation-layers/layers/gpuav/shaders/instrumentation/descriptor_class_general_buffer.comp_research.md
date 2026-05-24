# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/shaders/instrumentation/descriptor_class_general_buffer.comp

Source group: `group-022039-f593a01391b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `buffer_device_address.comp`
- **Purpose:** GPUAV helper checks for buffer device address (BDA) validity: range containment and alignment before instrumented memory accesses.
- **Important symbols/config:** `Range`, `BufferDeviceAddressRanges`, `bda_range_count`, global `index_cache`, `inst_buffer_device_address_range()`, `inst_buffer_device_address_align()`.
- **Dependencies:** `common_descriptor_sets.h` (descriptor bindings/constants), `error_payload.h` (writes `ErrorPayload`), GLSL buffer-reference + scalar layout.
- **Integration role:** Called from instrumented shader code paths that touch BDA-backed pointers; emits encoded error (`kErrorGroup_InstBufferDeviceAddress`) for host-side decoding.
- **Risks/edge cases:** `index_cache` must be explicitly zero-initialized during SPIR-V link patching (comment says non-zero can crash drivers); assumes sorted/non-overlapping ranges; `addr + access_byte_size` arithmetic can be sensitive to overflow semantics.
- **Study notes:** Fast-path cache optimizes common “single-struct poke” behavior; invalid path packs low/high 32-bit address into payload params.

### `common_descriptor_sets.h`
- **Purpose:** Central shared descriptor-set/buffer declarations used by instrumentation shader fragments.
- **Important symbols/config:** `inst_errors_buffer`, `inst_action_index_buffer`, `inst_error_logger_index_buffer`, `inst_cmd_errors_count_buffer`, specialization constants `SpecConstantLinkShaderId` and `SpecConstantInstErrorBufferLengthId`.
- **Dependencies:** Requires buffer-reference/scalar/int64 extensions; includes `gpuav_error_header.h` and `gpuav_shaders_constants.h`.
- **Integration role:** Defines ABI between GPU shader instrumentation and CPU-side GPUAV runtime (error record layout, counters, IDs).
- **Risks/edge cases:** ABI drift (offset constants vs host parser) would corrupt diagnostics; spec-constant length must match actual buffer capacity.
- **Study notes:** Comment explains avoiding `data.length()` for descriptor-buffer/indirect-address workflows.

### `descriptor_class_general_buffer.comp`
- **Purpose:** Bounds-check byte offsets for descriptors classified as general buffers.
- **Important symbols/config:** `DescriptorEncodings`, `BoundDescriptorSetsSSBO gpuav`, `inst_descriptor_class_general_buffer()`, `inst_descriptor_class_general_buffer_coop_mat()`.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`, `descriptor_encoding.h`, subgroup extension for coop-mat path.
- **Integration role:** Invoked after descriptor indexing to validate in-buffer byte accesses; coop-mat variant rate-limits errors via `subgroupElect()`.
- **Risks/edge cases:** Assumes `dword_0` is authoritative resource size; relies on correct `binding_layout_offset + desc_index` mapping.
- **Study notes:** Separate subcode for coop-mat helps diagnostics distinguish subgroup-level access model.

### `descriptor_class_texel_buffer.comp`
- **Purpose:** Same pattern as general-buffer check, but for texel buffer descriptor class.
- **Important symbols/config:** `inst_descriptor_class_texel_buffer()`, `resource_size = descriptor_encodings.data[global_descriptor_index].dword_0`.
- **Dependencies:** Same as general-buffer variant (`common_descriptor_sets`, `error_payload`, `descriptor_encoding`).
- **Integration role:** Descriptor-class-specific OOB check path producing `kErrorSubCode_DescriptorClass_TexelBufferBounds`.
- **Risks/edge cases:** Correctness depends on host-populated encoding size; no explicit protection against malformed descriptor encoding table.
- **Study notes:** Minimal focused checker; likely selected by descriptor class dispatch in instrumentation pass.

### `descriptor_encoding.h`
- **Purpose:** Shared compact descriptor metadata structure used by instrumentation shaders.
- **Important symbols/config:** `struct DescriptorEncoding { uint id; uint dword_0; uvec2 dwords_1_2; }`.
- **Dependencies:** Header-only include, guarded by `DESCRIPTOR_ENCODINGS_H`.
- **Integration role:** Serialization contract with host-side `GetDescriptorEncoding` logic (comment references `gpuav_descriptor_set.cpp`).
- **Risks/edge cases:** Field reinterpretation changes require synchronized shader/CPU updates.
- **Study notes:** `dwords_1_2` currently documented for acceleration-structure-related payloads.

### `descriptor_indexing_oob.comp`
- **Purpose:** Validates descriptor indexing (bounds + bindless lifetime/initialization checks).
- **Important symbols/config:** `inst_descriptor_indexing_oob_non_bindless`, `..._bindless`, `..._bindless_combined_image_sampler`; `descriptor_init_status` bitset; `kNullDescriptor` masking and descriptor-type extraction.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`, `descriptor_encoding.h`.
- **Integration role:** Core safety guard for descriptor indexing instrumentation, with different semantics for classic vs bindless pipelines.
- **Risks/edge cases:** Variable shadowing of `desc_index` inside branches can reduce readability; depends on correct bit encoding of descriptor IDs/types and init-status map.
- **Study notes:** Combined-image-sampler path performs second validity check for sampler half (`dword_0`).

### `error_payload.h`
- **Purpose:** Defines per-invocation temporary error payload structure shared by check helpers and logger.
- **Important symbols/config:** `ErrorPayload` fields: `inst_offset`, `shader_error_encoding`, `parameter_0..2`; global variable `error_payload`.
- **Dependencies:** Included where checks set errors and where logger consumes them.
- **Integration role:** Lightweight in-shader handoff object before `inst_log_error` commits to global error buffer.
- **Risks/edge cases:** Global mutable payload implies last-writer-wins within invocation path; size (20 bytes) noted as performance pressure.
- **Study notes:** TODO indicates intent to shrink footprint (thread-local memory cost concern).

### `log_error.comp`
- **Purpose:** Commits populated `error_payload` to shared error output buffer with atomic accounting and limits.
- **Important symbols/config:** `inst_log_error(stage_info)`, `kMaxErrorsPerCmd`, `kErrorRecordSize`, buffer length spec constant.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`.
- **Integration role:** Central sink called by instrumented shaders after checks; writes standardized record header + stage/action metadata + 3 params.
- **Risks/edge cases:** Silent drop when per-command limit or global buffer capacity reached (expected but affects observability); correctness tied to offsets/constants.
- **Study notes:** Guard `error_payload.inst_offset != 0` acts as “error present” sentinel.

### `mesh_shading.comp`
- **Purpose:** Mesh/task-shader-specific validity checks.
- **Important symbols/config:** `inst_set_mesh_output()`, `inst_task_payload_always()`.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`.
- **Integration role:** Reports mesh output count violations and unconditional task-payload diagnostic events under `kErrorGroup_InstMeshShading`.
- **Risks/edge cases:** `inst_task_payload_always` always emits payload and returns `true`; caller must understand this is report-only/assert-like behavior.
- **Study notes:** Packs both output limits into `parameter_2` via bit shift for compact logging.

### `post_process_descriptor_index.comp`
- **Purpose:** Records descriptor index accesses for later CPU post-processing instead of immediate erroring.
- **Important symbols/config:** `DescriptorIndexPostProcess.slot[]` (`uvec3`), `inst_post_process_descriptor_index(...)`, metadata composition with `kPostProcessMetaMaskAccessed`, command id shift, shader id.
- **Dependencies:** `common_descriptor_sets.h`; bindless set-count constant `kDebugInputBindlessMaxDescSets`.
- **Integration role:** Telemetry path enabling deferred analysis (e.g., used-index tracking) across descriptor sets/bindings.
- **Risks/edge cases:** Aliased per-set pointers intentionally allowed; correctness relies on CPU using `variable_id` to disambiguate set context.
- **Study notes:** Writes are direct (non-atomic here), so interpretation likely assumes benign overwrite semantics for repeated access marking.

### `sanitizer.comp`
- **Purpose:** Reports invalid math/semantic conditions inserted by sanitizer instrumentation (divide-by-zero, pow/atan2/fminmax/cooperative-matrix alignment, etc.).
- **Important symbols/config:** `inst_sanitizer_divide_by_zero`, `..._image_gather`, `..._pow`, `..._atan2`, `..._fminman`, `..._coop_mat_alignment`.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`.
- **Integration role:** Generic report helpers so C++ pass can inject checks without many GLSL permutations.
- **Risks/edge cases:** Boolean-driven APIs rely on caller computing `is_invalid` correctly; coop-mat alignment checks use 32-bit arithmetic.
- **Study notes:** Designed for compiler-friendly folding/inlining; mostly branch-on-flag then emit payload.

### `shared_memory_data_race.comp`
- **Purpose:** Implements a shadow-memory state machine to detect shared-memory data races (load/store/atomic/coopmat) between barriers.
- **Important symbols/config:** Bit layout constants (`STORE_BIT`, `ATOMIC_BIT`, `MULTI_LOAD_BIT`, masks), `SENTINEL`, placeholder `shared uint shadow[99999]`, macros `PACK_SHADOW`/`REPORT_RACE`, handlers `inst_init_shadow`, `inst_do_store/load/atomic/coopmat_*`.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`, subgroup + memory-scope extensions.
- **Integration role:** Runtime race detector fragment called around instrumented shared-memory operations and barrier splitting logic.
- **Risks/edge cases:** Documented limitation with mixed atomic/non-atomic patterns; assumes barriers are used for synchronization; placeholder shadow array must be link-time replaced; thread id reserve scheme depends on capped workgroup size.
- **Study notes:** Cleverly packs offender inst offset/thread id into shadow words so the second racer can report both sides.

### `trace_ray.comp`
- **Purpose:** Validation helpers for ray tracing ops: AS validity, trace-ray parameter checks, hit-object/ray-query constraints, report-intersection constraints.
- **Important symbols/config:** Ray flag constants, `has_multiple_flags`, `is_nan_or_inf`, `inst_trace_ray_acceleration_structure`, `inst_trace_ray`, `inst_ray_hit_object`, `inst_ray_hit_object_sbt_index_check`, `inst_ray_query_comp`, `inst_report_intersection_comp`, pipeline flag bits.
- **Dependencies:** `common_descriptor_sets.h`, `error_payload.h`, `descriptor_encoding.h`, AS GPU-state header (`../setup/acceleration_structure_gpu_state_update.h`).
- **Integration role:** Encapsulates many Vulkan ray-tracing VUID-like constraints into GPU-side checks with compact error payloads.
- **Risks/edge cases:** Behavior differs when descriptor-buffer path yields zero AS gpu-state pointer (check skipped intentionally); many mutually-exclusive flag rules require tight parity with spec evolution.
- **Study notes:** Uses float bit-casting in payload params for preserving exact NaN/Inf/negative-t debug evidence.

### `vertex_attribute_fetch_oob.vert`
- **Purpose:** Vertex-stage-specific OOB detection for vertex/instance index against precomputed fetch limits.
- **Important symbols/config:** `VertexAttributeFetchLimits` SSBO fields (`has_max_*`, `vertex_attribute_fetch_limit_*`), `inst_vertex_attribute_fetch_oob(stage_info)`.
- **Dependencies:** `common_descriptor_sets.h`; directly writes `inst_errors_buffer` (does not use `error_payload` helper).
- **Integration role:** Specialized fast path for indexed draw validation in vertex shader instrumentation.
- **Risks/edge cases:** Chooses one error subtype when both vertex and instance are invalid (priority favors vertex-invalid branch logic); bounded by per-cmd/global error limits like logger path.
- **Study notes:** Encodes stage info directly; stage ID in record is forced from `stage_info[0]` with comment that shader stage is inherently vertex.

