# Research: sources/graphics/mesa/src/vulkan/runtime/vk_standard_sample_locations.c

Source group: `group-021833-efbe869cb3ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_shader.c`
- **Purpose:** Core runtime implementation for `VK_EXT_shader_object`: shader allocation/lifecycle, SPIR-V→NIR path, compile dispatch, binary serialize/deserialize, and shader bind entrypoints.
- **Important symbols/config:** `vk_shader_zalloc/multizalloc/free`, `vk_compile_shaders`, `vk_shader_to_nir`, `vk_shader_serialize`/`vk_shader_deserialize`, `vk_common_CreateShadersEXT`, `vk_common_GetShaderBinaryDataEXT`, `vk_common_CmdBindShadersEXT`; env switch `MESA_VK_VALIDATE_SHADER_BINARIES`.
- **Dependencies/integration:** Relies on `vk_device_shader_ops` driver callbacks (`compile`, `deserialize`, `cmd_bind_shaders`, NIR/SPIR-V options), NIR lowering (`vk_nir_lower_descriptor_heaps`), pipeline/descriptor state, blob I/O, BLAKE3.
- **Risks:** Heavy binary export path (intentional multi-serialize); linked-stage handling depends on strict stage ordering/sorting; compatibility checks are strict (`driver_id`, UUID, version, size, hash) and will reject stale/mismatched cache blobs.
- **Study notes:** Good reference for Mesa’s “common validates, driver deserializes” split and for Vulkan spec edge-case handling (`VK_INCOMPLETE`, linked SPIR-V constraints).

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_shader.h`
- **Purpose:** Public contract for runtime shader objects and driver shader hooks.
- **Important symbols/config:** `vk_shader_compile_info`, `vk_shader`, `vk_shader_ops`, `vk_device_shader_ops`, RT flag macro set (`MESA_VK_PIPELINE_RAY_TRACING_FLAGS`), `vk_robustness_disabled`.
- **Dependencies/integration:** Bridges common runtime and backend drivers; compile callback consumes NIR and optional graphics state/features for cacheable compilation.
- **Risks:** Callback contracts are strict (ownership/consumption, stage ordering, binary version semantics); violations likely fail later in opaque ways.
- **Study notes:** Read this first when implementing a new Vulkan driver backend for shader object support.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_shader_module.c`
- **Purpose:** Implements classic `VkShaderModule` create/destroy plus module identifier hashing.
- **Important symbols/config:** `vk_shader_module_init`, `vk_common_CreateShaderModule`, `vk_common_GetShaderModuleIdentifierEXT`, `vk_shader_module_spirv_version`, UUID string `vk_shaderModuleIdentifierAlgorithmUUID = "MESA-BLAKE3"`.
- **Dependencies/integration:** Uses device allocators, object base, BLAKE3 hash of raw SPIR-V bytes.
- **Risks:** Destroy path asserts `module->nir == NULL` (NIR-backed pseudo-modules are internal and must not go through external destroy path).
- **Study notes:** Distinct from `vk_shader.c`: module here is byte container/hash; actual compile path lives elsewhere.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_shader_module.h`
- **Purpose:** Data model and helpers for `vk_shader_module`.
- **Important symbols/config:** `struct vk_shader_module { nir, hash, size, data[] }`, stack-only helpers `vk_shader_module_handle_from_nir` / `vk_shader_module_from_nir`.
- **Dependencies/integration:** Used by both classic SPIR-V module workflows and internal NIR-as-module shortcut.
- **Risks:** NIR handle macro is explicitly temporary/stack-use only.
- **Study notes:** Helpful for understanding Mesa’s “fake VkShaderModule wrapping NIR” pattern.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_standard_sample_locations.c`
- **Purpose:** Hardcoded Vulkan-standard MSAA sample positions for 1/2/4/8/16x.
- **Important symbols/config:** Static `vk_sample_locations_state` tables and `vk_standard_sample_locations_state(sample_count)`.
- **Dependencies/integration:** Consumed by graphics state code when `standardSampleLocations` behavior is required.
- **Risks:** Switch uses numeric sample-count values; unsupported count hits `UNREACHABLE`.
- **Study notes:** Pure data/reference implementation; useful for spec conformance checks.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_standard_sample_locations.h`
- **Purpose:** Public declaration for standard sample location lookup.
- **Important symbols/config:** `vk_standard_sample_locations_state(VkSampleCountFlagBits)`.
- **Dependencies/integration:** Lightweight interface into graphics state/sample-location consumers.
- **Risks:** Caller must pass supported sample count.
- **Study notes:** Small API surface; behavior is entirely in `.c` tables.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync.c`
- **Purpose:** Common synchronization abstraction over backend sync primitives (binary/timeline, wait/signal/reset/import/export).
- **Important symbols/config:** `vk_sync_type_validate`, `vk_sync_*` lifecycle/ops wrappers, `vk_sync_wait_many`, unwrap helpers `vk_sync_wait_unwrap` / `vk_sync_signal_unwrap`, debug timeout cap `MESA_VK_MAX_TIMEOUT`.
- **Dependencies/integration:** Works with `vk_sync_binary`, `vk_sync_timeline`, `vk_sync_dummy`, device-supported sync type list, device-lost reporting.
- **Risks:** Wait-any fallback may spin for heterogeneous sync types; timeout cap can force device lost on long waits; relies on strong feature-bit/function-pointer consistency.
- **Study notes:** Central place to understand Mesa’s sync emulation and cross-platform external-handle semantics.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync.h`
- **Purpose:** Core sync API/ABI contracts and feature model.
- **Important symbols/config:** `enum vk_sync_features`, `struct vk_sync_type` callback vtable, `vk_sync_wait/signal` structs, sharing/timeline flags.
- **Dependencies/integration:** Implemented by per-platform sync backends and consumed by queues/semaphores/fences.
- **Risks:** Misdeclared feature bits vs callbacks break invariants; timeline/binary value semantics must be respected.
- **Study notes:** Treat as the authoritative contract doc; comments are detailed and normative for backend implementers.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_binary.c`
- **Purpose:** Emulates binary sync on top of timeline sync via per-object `next_point`.
- **Important symbols/config:** `vk_sync_binary_init`, `vk_sync_binary_wait_many`, `vk_sync_binary_get_type`.
- **Dependencies/integration:** Wraps a timeline `vk_sync_type`; used where native primitive is timeline-centric.
- **Risks:** Export/import sync-file behavior is limited (`import_sync_file` unsupported here); correctness depends on monotonic `next_point` handling.
- **Study notes:** Key adapter for platforms/APIs lacking true binary primitives.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_binary.h`
- **Purpose:** Type definitions/helpers for binary-on-timeline emulation.
- **Important symbols/config:** `vk_sync_binary_type`, `vk_sync_binary` struct layout, `vk_sync_as_binary`.
- **Dependencies/integration:** Used by unwrap logic in `vk_sync.c`.
- **Risks:** Header note: sharing APIs are generally incompatible with this emulation model.
- **Study notes:** Clarifies why emulated binary semaphores have extra state and constraints.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_dummy.c`
- **Purpose:** No-op sync type for cases where waits are trivially satisfied.
- **Important symbols/config:** `vk_sync_dummy_type` with minimal callbacks.
- **Dependencies/integration:** Recognized by unwrap path to drop unnecessary waits/signals.
- **Risks:** Must only be used where dummy semantics are valid; otherwise it can hide real synchronization needs.
- **Study notes:** Utility primitive for optimization/special modes.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_dummy.h`
- **Purpose:** Declaration and type-check helper for dummy sync.
- **Important symbols/config:** `vk_sync_type_is_dummy`.
- **Dependencies/integration:** Used in common unwrap flows.
- **Risks:** Identity check is pointer-based (`type == &vk_sync_dummy_type`).
- **Study notes:** Tiny but important for fast-path elimination.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_timeline.c`
- **Purpose:** Emulates timeline sync using ordered binary “point” syncs plus shared timeline state.
- **Important symbols/config:** `vk_sync_timeline_state` (`highest_past`, `highest_pending`, lists, refcount, condvar), point alloc/install/get/unref, GC path, wait/signal/get_value.
- **Dependencies/integration:** Depends on an underlying point sync type; coordinated through mutex + monotonic condvar; integrated via `vk_sync_wait/signal_unwrap`.
- **Risks:** Concurrency-sensitive refcount/list lifecycle; GC/drain assumptions require no in-flight misuse at destruction; timeline monotonicity violations trigger device-lost.
- **Study notes:** Most complex sync component; essential for understanding timeline emulation correctness and performance.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_sync_timeline.h`
- **Purpose:** Timeline emulation types and public helpers.
- **Important symbols/config:** `vk_sync_timeline_type`, `vk_sync_timeline_point`, `vk_sync_timeline_state`, `vk_sync_timeline_get_type`.
- **Dependencies/integration:** Backend exposes preferred binary point type; common code handles translation to points.
- **Risks:** API expects precise ownership of point references (`install` consumes ref).
- **Study notes:** Header comments explain intended driver integration pattern clearly.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_synchronization.c`
- **Purpose:** Sync utility + compatibility entrypoints (legacy barriers/events/submit mapped to synchronization2 paths).
- **Important symbols/config:** access/stage expansion/filter helpers, `vk_common_CmdPipelineBarrier` upgrade shims, event wrappers, `vk_common_QueueSubmit` -> `QueueSubmit2` translation.
- **Dependencies/integration:** Uses dispatch table forwarding, struct-chain helpers, semaphore type inspection, device-group/protected/perf-query submit extensions.
- **Risks:** Conversion correctness is spec-sensitive (stage/access semantics, timeline counts, device indices); subtle behavior differences would surface as sync bugs.
- **Study notes:** Good map of how Mesa preserves old Vulkan API behavior while internally standardizing on newer submit/sync2 forms.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_synchronization.h`
- **Purpose:** Declarations for stage/access expansion and dependency-info aggregation helpers.
- **Important symbols/config:** `vk_expand_src/dst_stage_flags2`, `vk_read/write_access2_for_pipeline_stage_flags2`, `vk_collect_dependency_info_*`.
- **Dependencies/integration:** Utility surface used by barrier validation/translation and command recording paths.
- **Risks:** Misuse of unexpanded group bits/top/bottom-of-pipe can produce incorrect hazards.
- **Study notes:** Read together with implementation and Vulkan sync2 spec tables.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_texcompress_astc.c`
- **Purpose:** GPU compute-based ASTC decode/emulation runtime: LUT setup, descriptor plumbing, per-block-format pipeline creation.
- **Important symbols/config:** LUT buffer creation (`astc_prepare_buffer`, `create_fill_all_luts_vulkan`), descriptor/pipeline layouts, embedded SPIR-V (`astc_spv`), lazy pipeline cache per partition table, descriptor-fill helpers for push descriptors and descriptor buffer mode.
- **Dependencies/integration:** Vulkan buffer/memory/buffer-view APIs, physical-device memory properties, format helpers, ASTC LUT generators from util, push-descriptor extension behavior.
- **Risks:** Error cleanup paths are thin in some helpers; memory-type selection uses `uint32_t` sentinel `-1`; relies on host-visible LUT upload and alignment rules.
- **Study notes:** Practical example of Mesa “meta compute pipeline” pattern with precomputed LUT assets and dynamic descriptor writes.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_texcompress_astc.h`
- **Purpose:** Public interface/state for ASTC decode emulation subsystem.
- **Important symbols/config:** constants for LUT/table counts, `vk_texcompress_astc_state`, init/get-pipeline/fill-descriptor APIs, `vk_texcompress_astc_emulation_format`.
- **Dependencies/integration:** Driver-provided allocator + pipeline cache; called by texture upload/copy paths that need ASTC software decode on unsupported HW.
- **Risks:** Format mapping intentionally constrained (`R8G8B8A8_*`), noted as quality/feature TODO vs extension defaults.
- **Study notes:** Use as integration checklist for enabling ASTC emulation in a backend.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_texcompress_etc2.c`
- **Purpose:** On-the-fly NIR compute shader generation for ETC2/EAC decode emulation, with lazy pipeline creation.
- **Important symbols/config:** decode helpers (`decode_etc2_alpha`, lookup tables, endian helpers), `etc2_build_shader_core`, direct vs indirect-offset variants, late init (`vk_texcompress_etc2_late_init`).
- **Dependencies/integration:** NIR builder APIs, fake shader-module-from-NIR path, push descriptors, compute pipeline creation via device dispatch table.
- **Risks:** Complex bitfield decode logic is bug-prone; late-init failure cleanup may destroy shared objects while other paths race if externally unsynchronized (internal mutex mitigates local races).
- **Study notes:** Valuable reference for implementing format decode algorithms directly in generated NIR instead of static SPIR-V blobs.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_texcompress_etc2.h`
- **Purpose:** API/state definitions and format/view mapping helpers for ETC2/EAC emulation.
- **Important symbols/config:** `vk_texcompress_etc2_state`, init/late-init/finish APIs, inline format helpers (`emulation`, `load`, `store`, view type).
- **Dependencies/integration:** Consumed by copy/upload/meta paths selecting decode pipelines based on source format and image type.
- **Risks:** Assumptions in comments about usage/tiling/create flags must be upheld by callers for correctness/safety.
- **Study notes:** Header comments document operational constraints better than many call sites; treat them as required preconditions.

