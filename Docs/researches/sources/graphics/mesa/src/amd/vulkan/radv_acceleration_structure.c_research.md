# Research: sources/graphics/mesa/src/amd/vulkan/radv_acceleration_structure.c

Source group: `group-020768-a6193249ea8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vulkan/.clang-format`
- **Purpose:** Local C/C++ formatting policy override for RADV Vulkan subtree.
- **Key config:** Inherit parent style, formatting enabled, `AccessModifierOffset: -3`, `ColumnLimit: 120`.
- **Dependencies:** Consumed by `clang-format`; relies on parent config existing.
- **Integration role:** Keeps local style consistent with RADV conventions while staying anchored to Mesa-wide base style.
- **Risks:** Drift vs `.editorconfig` line width (`120` here vs `100` there) can create formatter/editor churn.
- **Study notes:** Check parent `.clang-format` to understand all effective rules.

## FILE: `sources/graphics/mesa/src/amd/vulkan/.editorconfig`
- **Purpose:** Editor behavior hints for C-family files.
- **Key config:** `indent_style=space`, `indent_size=3`, `max_line_length=100` for `*.{c,h,cpp}`.
- **Dependencies:** Editor/IDE support for EditorConfig.
- **Integration role:** Human-editing guardrails independent of build system.
- **Risks:** Conflicts with `.clang-format` column limit and common 3/4-space expectations.
- **Study notes:** Verify whether CI enforces one style source of truth.

## FILE: `sources/graphics/mesa/src/amd/vulkan/meson.build`
- **Purpose:** Builds RADV Vulkan ICD, generated sources, and optional tests.
- **Key symbols/config:** `radv_entrypoints` generator, `radv_drirc` generator, `libradv_files`, feature gates (`with_platform_*`, `amd_with_llvm`, `with_amdgpu_virtio`), shared lib target `vulkan_radeon`, ICD JSON targets (`radeon_icd`, `radeon_devenv_icd`), optional symbol check/tests.
- **Dependencies:** Python generators, Vulkan XML, LLVM, libdrm_amdgpu, thread/elf/dl/m, nir/util/vulkan internal deps, platform deps (X11/Wayland/Android).
- **Integration role:** Central assembly point for RADV compile units and runtime manifest installation.
- **Risks:** Large feature matrix means config skew risk; generated entrypoints/ICD version coupling (`--api-version 1.4`) must stay aligned with runtime capabilities.
- **Study notes:** Follow `custom_target` outputs first (entrypoints + drirc), then trace into `libvulkan_radeon` dependency graph.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_acceleration_structure.c`
- **Purpose:** Core RADV implementation for Vulkan acceleration structure build/update/copy/serialize flows.
- **Key symbols/config:** layout structs (`acceleration_structure_layout`, `update_scratch_layout`), encode keys (`RADV_ENCODE_KEY_*`), build ops wiring in `radv_device_init_accel_struct_build_state`, GFX12 vs non-GFX12 encode/update paths, embedded SPIR-V blobs (`encode_spv`, `update_spv`, `copy_spv`, etc.).
- **Dependencies:** Vulkan AS helpers (`vk_acceleration_structure*`), RADV meta pipeline cache/layout helpers, CP memory update helpers, radix sort backends, BVH interfaces/shaders.
- **Integration role:** Exposes KHR entrypoints (`CmdBuild*`, `CmdCopy*`, compatibility query, size query) and connects generic Vulkan AS framework to AMD-specific pipelines and memory layout.
- **Risks:** Heavy reliance on exact offsets/alignment and barrier ordering; host allocations during command recording (`malloc`) introduce OOM/error-path complexity; generation-specific flags can subtly alter layout compatibility.
- **Study notes:** Read in this order: build config selection → layout calculators → encode/update passes → device init ops table.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_aco_shader_info.h`
- **Purpose:** Inline conversion layer from RADV shader metadata to ACO compiler metadata.
- **Key symbols/config:** `radv_aco_convert_shader_info`, `radv_aco_convert_vs_prolog_key`, `radv_aco_convert_ps_epilog_key`, LDS sizing helper `radv_calculate_lds_size`.
- **Dependencies:** `aco_shader_info.h`, RADV shader info/args/compiler info structs and stage selection logic.
- **Integration role:** Bridges driver pipeline state into backend compiler input format.
- **Risks:** Field-copy macros are concise but easy to misuse when structs evolve; NGG/GFX-level conditionals are correctness-sensitive.
- **Study notes:** Track how `ngg_wave_id_en`, `preserve_s2`, and `lds_size` are derived across gfx generations.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_android.c`
- **Purpose:** Android interop for gralloc and AHardwareBuffer import/export and property queries.
- **Key symbols/config:** `radv_image_from_gralloc`, `radv_GetAndroidHardwareBufferPropertiesANDROID`, `radv_GetMemoryAndroidHardwareBufferANDROID`, `radv_import_ahb_memory`, `radv_create_ahb_memory`, format mapping helpers.
- **Dependencies:** Android NDK AHB APIs, Vulkan Android extensions, RADV BO/image/memory internals.
- **Integration role:** Enables external memory/image interop paths required on Android platforms.
- **Risks:** External handle validity and size checks are critical; dual format-properties variants must remain spec-consistent; import lifetime/refcount handling is subtle.
- **Study notes:** Compare import path (`radv_import_ahb_memory`) vs gralloc image creation path for metadata/stride handling differences.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_android.h`
- **Purpose:** Android interop declarations and compile-time feature gating.
- **Key symbols/config:** `RADV_SUPPORT_ANDROID_HARDWARE_BUFFER` gate (`DETECT_OS_ANDROID && ANDROID_API_LEVEL >= 26`), AHB-related function declarations.
- **Dependencies:** Vulkan Android headers, `util/detect_os.h`.
- **Integration role:** Public contract used by device memory/image code paths.
- **Risks:** Compile-time support doesn’t imply runtime kernel/device support; callers must still handle extension absence/errors.
- **Study notes:** Use this header to find all AHB entry points and their call sites.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_buffer.c`
- **Purpose:** Vulkan buffer object lifecycle, memory binding, requirements, and BO helpers.
- **Key symbols/config:** `radv_create_buffer`, `radv_BindBufferMemory2`, `radv_get_buffer_memory_requirements`, BO helpers (`radv_bo_create/destroy/from_fd/from_ptr/virtual_bind`), sparse/replay/descriptors flags handling.
- **Dependencies:** winsys BO API, Vulkan common requirement helpers, RMV logging, address binding reporting.
- **Integration role:** Core memory plumbing used across almost all RADV subsystems.
- **Risks:** Flag combinations are complex (sparse, replay, descriptor heap 32-bit); wrong memoryTypeBits/alignment impacts correctness/perf; binding size checks depend on accurate requirements.
- **Study notes:** Follow path: create/init → memory requirements logic → bind → BO allocation wrappers.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_buffer.h`
- **Purpose:** Buffer/BO interface declarations and `radv_buffer` structure.
- **Key symbols/config:** `struct radv_buffer` (`vk_buffer`, `bo`, `range`), BO helper prototypes.
- **Dependencies:** `radv_radeon_winsys.h`, `vk_buffer.h`.
- **Integration role:** Shared ABI between buffer management and subsystems needing BO operations.
- **Risks:** Thin wrapper; correctness depends on callers honoring bind-before-use and range semantics.
- **Study notes:** Pair with `radv_buffer.c` for semantics; header alone is declarative.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_buffer_view.c`
- **Purpose:** Buffer view creation/destruction and texel buffer descriptor encoding.
- **Key symbols/config:** `radv_make_texel_buffer_descriptor`, `radv_CreateBufferView`, `radv_DestroyBufferView`.
- **Dependencies:** format description/mapping helpers, AMD descriptor builder (`ac_build_buffer_descriptor`).
- **Integration role:** Converts Vulkan buffer view state into hardware descriptor words consumed by shaders.
- **Risks:** Stride/range handling differs by gfx generation (`GFX8` special case); incorrect format/swizzle mapping breaks texture reads.
- **Study notes:** Validate descriptor fields against `ac_buffer_state` expectations for each `VkFormat`.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_buffer_view.h`
- **Purpose:** Buffer view struct and descriptor helper declaration.
- **Key symbols/config:** `struct radv_buffer_view` with cached descriptor state[4].
- **Dependencies:** `vk_buffer_view.h`.
- **Integration role:** Shared object layout for view lifetime and shader-binding paths.
- **Risks:** Cached descriptor assumes immutable view params after init.
- **Study notes:** Minimal header; behavior lives in `.c`.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_check_va.py`
- **Purpose:** Offline utility to inspect BO history logs for a target virtual address.
- **Key symbols/config:** regex parsing of log lines, VA range membership check, virtual mapping resolution.
- **Dependencies:** Python stdlib (`re`, `sys`), expected log format.
- **Integration role:** Developer debugging aid for GPU VA/use-after-free investigation.
- **Risks:** Strict regexes can silently skip format variants; recompiling regex each line is inefficient (minor for debug tool).
- **Study notes:** Align expected input with `radv_debug` BO/address report output format before use.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cmd_buffer.h`
- **Purpose:** Central command buffer state model, dirty/flush enums, and helper APIs.
- **Key symbols/config:** dynamic/dirty/flush bit enums (`radv_dynamic_state_bits`, `radv_cmd_dirty_bits`, `radv_cmd_flush_bits`), massive `radv_cmd_state` and `radv_cmd_buffer` structs, dispatch/draw info structs, many inline helpers.
- **Dependencies:** device/pipeline/image/video headers, Vulkan command buffer base types.
- **Integration role:** Contract between command recording, state tracking, barrier logic, and backend emission.
- **Risks:** High state complexity; bitfield drift can cause hard-to-debug rendering or sync bugs.
- **Study notes:** Map each dirty bit to its emitter path in implementation files to understand invalidation lifecycle.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_constants.h`
- **Purpose:** Shared compile-time limits, sizes, IDs, and thresholds for RADV.
- **Key symbols/config:** max counts (`MAX_*`), allocation caps (`RADV_MAX_MEMORY_ALLOCATION_SIZE`), descriptor sizes, thresholds (`RADV_BUFFER_OPS_CS_THRESHOLD`), subgroup/RT constants.
- **Dependencies:** Used broadly across driver modules.
- **Integration role:** Single source of numeric policy and hardware-facing bounds.
- **Risks:** Changing constants can have broad ABI/perf effects; cross-module assumptions may be implicit.
- **Study notes:** Treat as reference while reading other files; many “magic numbers” trace back here.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cp_dma.c`
- **Purpose:** CP DMA packet emission for copy/fill/prefetch and synchronization behavior.
- **Key symbols/config:** packet flags (`CP_DMA_SYNC`, `RAW_WAIT`, `USE_L2`, `CLEAR`), `cp_dma_max_byte_count`, `radv_cp_dma_copy_memory`, `radv_cp_dma_fill_memory`, `radv_cp_dma_wait_for_idle`.
- **Dependencies:** cmd stream packet helpers, GPU generation info, cache flush infrastructure.
- **Integration role:** Fast small-buffer transfer path and cache warmup path used during command execution.
- **Risks:** Generation-specific packet semantics and alignment workarounds are fragile; sync/flush mistakes can produce data hazards.
- **Study notes:** Focus on pre-GFX9/GFX9+/GFX12 behavior differences and Carrizo/Stoney alignment workaround logic.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cp_dma.h`
- **Purpose:** Public CP DMA function declarations.
- **Key symbols/config:** prefetch, copy, fill, idle-wait API surface.
- **Dependencies:** referenced by command/buffer/meta paths.
- **Integration role:** Thin interface boundary for DMA operations.
- **Risks:** API is low-level; callers must sequence barriers/flushes correctly.
- **Study notes:** Pair with `radv_cp_dma.c` for semantic details.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cp_reg_shadowing.c`
- **Purpose:** Queue preamble creation/emission for CP register shadowing and initial shadow buffer state setup.
- **Key symbols/config:** `radv_create_shadow_regs_preamble`, `radv_emit_shadow_regs_preamble`, `radv_init_shadowed_regs_buffer_state`.
- **Dependencies:** winsys BO/cs APIs, `ac_shadowed_regs` PM4 generators, queue submit path.
- **Integration role:** Optional robustness/debug path for restoring register state and clear-state emulation.
- **Risks:** Multi-step resource creation has several failure paths; IB size and buffer mapping correctness are critical.
- **Study notes:** Trace lifecycle across queue init/destroy to ensure paired cleanup.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cp_reg_shadowing.h`
- **Purpose:** Declarations for register shadowing preamble helpers.
- **Key symbols/config:** create/destroy/emit/init function prototypes.
- **Dependencies:** queue/device/cmd stream forward declarations.
- **Integration role:** Interface consumed by queue initialization and preamble update logic.
- **Risks:** None beyond caller sequencing.
- **Study notes:** Use as call graph entry points into `.c`.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cs.c`
- **Purpose:** Command stream utilities: cache flush/event emission and cmd stream lifecycle.
- **Key symbols/config:** `radv_cs_emit_cache_flush` (with `gfx10_cs_emit_cache_flush` path), `radv_cs_emit_write_event_eop`, create/reset/finalize/destroy cmd stream helpers.
- **Dependencies:** winsys cmdbuf backend, register/event packet macros, gfx-level feature checks.
- **Integration role:** Core synchronization and packet emission backend shared by graphics/compute paths.
- **Risks:** Flush ordering and event selection are generation-sensitive; wrong combinations can deadlock or corrupt visibility guarantees.
- **Study notes:** Compare GFX10+ vs <=GFX9 paths; they diverge significantly in cache control model.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_cs.h`
- **Purpose:** Inline packet-building facade and utility helpers for command streams.
- **Key symbols/config:** `radeon_*` macro wrappers, optimized context-reg setters, GFX11/12 paired-reg helpers, `radv_cp_wait_mem`, `radv_cs_write_data*`.
- **Dependencies:** `ac_cmdbuf_*`, `sid.h`, cmd buffer/winsys types.
- **Integration role:** Common emission vocabulary used across RADV command generation code.
- **Risks:** Macro-heavy API can hide side effects (`__rcs` assumptions) and complicate debugging.
- **Study notes:** Understand `radeon_begin/end` scoping and tracked-reg optimizations before editing emit paths.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_debug.c`
- **Purpose:** GPU hang/trap diagnostics, report generation, shader/descriptor dumps, address binding tracking.
- **Key symbols/config:** trace init/finish, address-binding debug messenger callbacks, `radv_check_gpu_hangs`, hang report chunking, trap handler init/check, extensive dump helpers.
- **Dependencies:** winsys fault/BO logs, Vulkan debug utils, shader debug/disasm data, UMR/dmesg/system tools on non-Windows.
- **Integration role:** Postmortem observability layer for device loss, VM faults, and shader exceptions.
- **Risks:** Debug paths can abort process intentionally; large logging surface is sensitive to stale pointers and environment/tool availability.
- **Study notes:** Follow data flow from runtime tracking (`radv_trace_data`, address reports) to persisted report chunks.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_debug.h`
- **Purpose:** Debug/perf/experimental flag definitions and debug/tracing public interfaces.
- **Key symbols/config:** large `RADV_DEBUG_*` bitmask set, `RADV_PERFTEST_*`, `RADV_EXPERIMENTAL_*`, trap exception bits, queue-disable bits, trace/address report structs.
- **Dependencies:** device/instance/physical device definitions; used by option parsing and debug logic.
- **Integration role:** Central toggle registry for runtime behavior changes and diagnostics features.
- **Risks:** Bitmask expansion is high-impact; docs/envvar mapping must stay synchronized with flag table.
- **Study notes:** Use this as index when interpreting behavior gated in other modules (especially cache, RT, dump, and hang-related paths).

