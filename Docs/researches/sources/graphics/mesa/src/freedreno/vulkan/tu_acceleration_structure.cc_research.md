# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_acceleration_structure.cc

Source group: `group-020954-de76477370bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/.clang-format`
- **Purpose:** Local clang-format policy for Freedreno Vulkan sources.
- **Important config:** Inherits parent style, `ColumnLimit: 120`, top-level return type wrapping, no parameter bin-pack, include regrouping with custom priority regexes (notably `tu_common.h` first), and spacing preferences for C-style casts/braced lists.
- **Dependencies:** Relies on clang-format and parent config presence.
- **Integration role:** Keeps code style deterministic across generated/manual edits; include ordering policy reflects project layering (`tu_`, `common/`, `vk_`, system headers).
- **Risks:** Style drift if parent config changes; include-category regex mistakes can silently reorder includes in undesirable ways.
- **Study notes:** Include priority map is worth reusing when adding new module prefixes.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/.dir-locals.el`
- **Purpose:** Emacs directory-local editing defaults.
- **Important config:** Spaces (no tabs), `tab-width 8`, `c-basic-offset 3`, K&R C style, `fill-column 78`.
- **Dependencies:** Emacs `dir-locals`.
- **Integration role:** Aligns editor behavior with Mesa/Freedreno indentation conventions.
- **Risks:** Conflicts with global user editor settings can cause mixed-format commits.
- **Study notes:** 3-space indent is intentional and consistent with `.editorconfig`.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/.editorconfig`
- **Purpose:** Cross-editor formatting baseline for C/C++ headers/sources.
- **Important config:** `indent_size=3`, spaces, `tab_width=8`, `max_line_length=78`.
- **Dependencies:** EditorConfig-aware tools/editors.
- **Integration role:** Reinforces style consistency beyond Emacs-specific settings.
- **Risks:** Mismatch with `.clang-format` line limit (`120`) vs editor line length (`78`) may create developer confusion.
- **Study notes:** Treat 78 as authoring guidance; clang-format may still wrap differently.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/TODO`
- **Purpose:** Minimal reminder to query open TODOs.
- **Important config/symbols:** `git grep TODO src/freedreno/vulkan`.
- **Dependencies:** Git tooling.
- **Integration role:** Lightweight entry point for technical debt scanning.
- **Risks:** Not actionable by itself; no prioritization/ownership metadata.
- **Study notes:** Use as a periodic triage command, not a backlog.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/meson.build`
- **Purpose:** Build graph for the `vulkan_freedreno` driver (Turnip).
- **Important symbols/configuration:**  
  - Generates Vulkan entrypoints (`tu_entrypoints`) from XML/templates.  
  - Builds shader headers (`float32_spv.h`, `float64_spv.h`) via glslang/python.  
  - Conditionally includes platform WSI, KMD backends (`kgsl`, `msm`, `virtio`), Perfetto, tracepoints.  
  - Compiles shared library `vulkan_freedreno` with hidden symbols and ICD link args.  
  - Generates install/devenv ICD JSON manifests with Vulkan API version `1.4`.
- **Dependencies:** Meson, Python generators, Vulkan XML, glslang, libdrm/wayland/xcb/xlib/perfetto, internal Mesa libs (`nir`, Vulkan runtime/util/wsi, freedreno IR3/layout/perfcntrs).
- **Integration role:** Central composition point connecting source files, generated code, platform features, and runtime ICD packaging.
- **Risks:** Feature gating complexity can cause config-specific regressions; generator or XML schema changes can break entrypoint/ICD generation.
- **Study notes:** KMD conditionals (`TU_HAS_*`) and `tu_wsi` toggles are key for platform bring-up debugging.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/msm_kgsl.h`
- **Purpose:** UAPI header for Qualcomm KGSL kernel interface (ioctls, flags, structs) used by userspace driver paths.
- **Important symbols/configuration:**  
  - Context/cmdbatch flags (`KGSL_CONTEXT_*`, `KGSL_CMDBATCH_*`).  
  - Memory flags/types/alignment (`KGSL_MEMFLAGS_*`, `KGSL_MEMTYPE_*`).  
  - Large ioctl surface (`IOCTL_KGSL_*`) for submit, memory, sync, timeline, sparse binding, gpuobj, fault reports, calibrated timestamps, DCVS profile, etc.  
  - Perf counter groups (`KGSL_PERFCOUNTER_GROUP_*`), timestamp domains, constraint enums.
- **Dependencies:** Linux UAPI types/ioctl macros; KGSL kernel driver ABI stability.
- **Integration role:** ABI contract for `kgsl` backend behavior in Freedreno Vulkan.
- **Risks:** ABI/version drift across vendor kernels, deprecated ioctl coexistence, 32/64-bit compat pitfalls, fragile struct packing/field-size assumptions.
- **Study notes:** This is a copied syscall-facing contract; changes require strict backward-compat awareness and kernel/userspace coordination.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_acceleration_structure.cc`
- **Purpose:** Turnip Vulkan ray-tracing acceleration-structure (AS) build/copy/serialization implementation and support utilities.
- **Important symbols/configuration:**  
  - SPIR-V blobs: `encode_spv`, `header_spv`, `copy_spv`; pipeline cache path via `get_pipeline_spv`.  
  - Layout math: `get_bvh_layout`, `get_bvh_size`, header/instance/BVH offsets with alignment constraints.  
  - Build ops: `tu_as_build_ops` (`get_build_config`, size, encode/header stages).  
  - Radix sort init/config (`tu_radix_sort_config_{64,128}`, `init_radix_sort`) based on subgroup capability.  
  - Public Vulkan entrypoints: build/copy/to-from-memory/get-size/compatibility.  
  - Debug helpers: `dump_as`, `dump_leaf`, `dump_internal`, enabled via `TU_DEBUG(DUMPAS)`.
- **Dependencies:** `vk_acceleration_structure` helpers, meta pipeline cache API, command buffer/CS emit APIs, generated BVH shader headers, radix sort module.
- **Integration role:** Core RT path for building and manipulating AS buffers, with compute-pipeline assisted encode/header/copy phases and command-stream writes.
- **Risks:** Synchronization hazards around shader writes/readbacks, header/offset correctness, compaction-mode conditional behavior, latent TODO tuning in radix-sort params.
- **Study notes:** Follow the two-phase encode/header flow and saved/restored compute state handling to understand interaction with app pipelines.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_acceleration_structure.h`
- **Purpose:** Public declarations for Turnip AS module.
- **Important symbols:** `tu_init_null_accel_struct`, `tu_as_build_ops`.
- **Dependencies:** Vulkan AS framework types and `tu_device`.
- **Integration role:** Bridge between device init and generic Vulkan AS build framework.
- **Risks:** Minimal; mostly interface stability.
- **Study notes:** `tu_as_build_ops` is the key hook consumed by shared Vulkan AS code.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_autotune.cc`
- **Purpose:** Dynamic render-mode autotuner (GMEM vs SYSMEM, tile-size/preemption optimization) with GPU-side metric collection and history-based decisioning.
- **Important symbols/configuration:**  
  - Config stack: algorithms (`BANDWIDTH`, `PROFILED`, etc.), modifier flags (`BIG_GMEM`, `TUNE_SMALL`, `PREEMPT_OPTIMIZE`), metric flags, atomic packed config.  
  - Per-RP tracking: `rp_key`, `rp_history`, EMA/adaptive averages, sampled/timestamp metrics, hash-based history map with reaping.  
  - Submission/fence pipeline: `submission_entry`, `on_submit`, active batch processing gated by global fence monotonicity.  
  - Preemption latency path: CP perf counter setup/readback, spike tracking window, latency-sensitive RP marking, tile-size divisor adaptation.  
  - CS emission APIs used from renderpass/tile lifecycle.
- **Dependencies:** `tu_cs`, `tu_cmd_buffer`, renderpass/framebuffer state, perf counter metadata, suballocator, xxhash/random utilities, global BO fields.
- **Integration role:** Runtime policy layer that feeds render path decisions and emits profiling commands, then processes asynchronous GPU results on submit.
- **Risks:** Concurrency/ordering complexity (locks + atomics + async fences), hash-collision or RP identity instability, heuristic oscillation, perf-counter availability variability by chip/kernel.
- **Study notes:** Start with `get_optimal_mode` + `on_submit` + `process_entries`; then trace preemption optimization toggles and cleanup/reaping logic.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_autotune.h`
- **Purpose:** Public and private class interface for autotune subsystem.
- **Important symbols/configuration:**  
  - `tu_autotune` class APIs: mode choice, tile divisor, renderpass/tile hooks, submit hook, preemption tracking hooks.  
  - Internal ownership model: `cmd_buf_ctx`, `rp_entry_batch`, fence CS pool, history maps with mutex strategy.
- **Dependencies:** `tu_cs`, `tu_suballoc`, Vulkan/Turnip command-buffer types.
- **Integration role:** Defines call contract with command buffer recording and queue submission paths.
- **Risks:** Header exposes many internals; misuse ordering constraints (e.g., single-thread assumptions) can break correctness.
- **Study notes:** Comments are strong and operationally important; they encode lifetime/threading contracts.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_buffer.cc`
- **Purpose:** Vulkan buffer lifecycle and memory-binding implementation for Turnip.
- **Important symbols/configuration:**  
  - `tu_CreateBuffer` handles sparse flags, replay/capture address pNext structs, sparse VMA init, address-binding reports.  
  - `tu_DestroyBuffer` handles sparse teardown and unbind reporting; RMV/Perfetto hooks.  
  - Requirement/query entrypoints: `tu_GetDeviceBufferMemoryRequirements`, external memory properties, bind API (`tu_BindBufferMemory2`).  
  - Capture/replay helpers: opaque capture address + descriptor data.
- **Dependencies:** Vulkan common buffer helpers, Android external buffer helper, debug utils, Turnip sparse VMA/BO, RMV/Perfetto instrumentation.
- **Integration role:** Core memory object bridge between Vulkan buffer abstraction and Freedreno BO/VMA internals.
- **Risks:** Null/memory binding edge cases, sparse replay address correctness, reporting with wrong size/address can desync tooling.
- **Study notes:** Sparse path and non-sparse bind path diverge significantly; verify both when debugging address issues.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_buffer.h`
- **Purpose:** `tu_buffer` object definition and Vulkan handle casts.
- **Important symbols:** `struct tu_buffer` union of `{bo, bo_size}` and `tu_sparse_vma`; `VK_DEFINE_NONDISP_HANDLE_CASTS`.
- **Dependencies:** Vulkan object/buffer headers, `tu_knl.h`.
- **Integration role:** Shared object layout consumed by buffer creation/binding/view code.
- **Risks:** Union requires correct mode discrimination via create flags; misuse can read invalid branch.
- **Study notes:** `bo_size` is tracked separately from `vk.size` for bound-memory reporting semantics.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_buffer_view.cc`
- **Purpose:** Vulkan buffer-view creation/destruction for Turnip with hardware descriptor initialization.
- **Important symbols/configuration:**  
  - `tu_CreateBufferView` (templated by `chip`) allocates vk object and calls `fdl6_buffer_view_init` with format/swizzle/address/range.  
  - `TU_GENX(tu_CreateBufferView)` chip-specific instantiation dispatch.  
  - `tu_DestroyBufferView` frees vk buffer-view object.
- **Dependencies:** `tu_buffer`, `tu_device`, freedreno layout descriptor init (`fdl6_*`).
- **Integration role:** Produces descriptor payload used for texel-buffer accesses.
- **Risks:** Format/swizzle/address mismatch can cause silent rendering corruption.
- **Study notes:** Address is `vk_buffer_address + offset`; range validity relies on upstream Vulkan validation/creation params.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_buffer_view.h`
- **Purpose:** Buffer-view object layout.
- **Important symbols:** `struct tu_buffer_view` with embedded `vk_buffer_view`, descriptor dwords (`FDL6_TEX_CONST_DWORDS`), and owning `tu_buffer*`.
- **Dependencies:** Vulkan buffer-view/object headers and freedreno layout constants.
- **Integration role:** Shared storage backing descriptor programming at creation time.
- **Risks:** Descriptor size constant must match hardware layout expectations.
- **Study notes:** Header is lean; behavior lives in `tu_buffer_view.cc` and descriptor init helpers.

