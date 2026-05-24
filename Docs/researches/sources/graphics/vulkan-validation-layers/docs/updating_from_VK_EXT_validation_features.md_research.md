# Research: sources/graphics/vulkan-validation-layers/docs/updating_from_VK_EXT_validation_features.md

Source group: `group-021996-67882c753d5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/docs/README.md`
- **Purpose:** Index page for validation-layer source docs; maps the architecture/docs surface area.
- **Important symbols/config:** Primary anchor is `VK_LAYER_KHRONOS_validation`; links to subsystem docs (core, syncval, GPU-AV, stateless, thread safety, etc.).
- **Dependencies:** Depends on the referenced markdown files being current and coherent.
- **Integration role:** Entry-point for contributors to navigate design, usage, and development guidance.
- **Risks/study notes:** If this map drifts from actual docs/features, onboarding and maintenance degrade quickly.

## `sources/graphics/vulkan-validation-layers/docs/best_practices.md`
- **Purpose:** Describes Best Practices validation scope (performance pitfalls, questionable usage, common mistakes).
- **Important symbols/config:** Best Practices is part of `VK_LAYER_KHRONOS_validation`; configured via layer settings, VkConfig, and documented layer options.
- **Dependencies:** References LunarG docs and project tracking board for current checks.
- **Integration role:** Complements strict VU validation with advisory diagnostics early in development cycles.
- **Risks/study notes:** Advisory checks can evolve rapidly; contributors should cross-check project board/issues before assuming coverage.

## `sources/graphics/vulkan-validation-layers/docs/chassis.md`
- **Purpose:** Explains modern chassis architecture: dispatch objects, validation object lifecycle, shared state tracker.
- **Important symbols/config:** `vvl::dispatch::{Instance,Device}`, `PreCallValidate/PreCallRecord/PostCallRecord`, `vvl::{InstanceState,DeviceState}`, proxies/substates.
- **Dependencies:** Depends on generated interception flow and ordering rules, plus shared state object model.
- **Integration role:** Core execution pipeline coordinating all validators and dispatch to ICD.
- **Risks/study notes:** Ordering-sensitive behavior (especially destroy paths, command-buffer locking/state fanout) is a major regression risk.

## `sources/graphics/vulkan-validation-layers/docs/core_checks.md`
- **Purpose:** Defines Core Validation scope for deep stateful Vulkan correctness checks.
- **Important symbols/config:** Covers descriptor/pipeline/cmd buffer/memory/swapchain validation; emits errors and warnings.
- **Dependencies:** Requires substantial tracked state from state tracker and command recording/submission contexts.
- **Integration role:** Main “heavy” validator for runtime object/state interactions.
- **Risks/study notes:** High coupling and broad scope make performance and false-positive control key maintenance concerns.

## `sources/graphics/vulkan-validation-layers/docs/creating_tests.md`
- **Purpose:** Practical guide for writing/targeting validation-layer tests.
- **Important symbols/config:** `VK_LOADER_DEBUG=layer`, `VK_LAYER_PATH`, gtest fixtures (`TEST_F`), `VkRenderFramework`, `ErrorMonitor`, extension/version setup helpers.
- **Dependencies:** gtest framework, test harness utilities, optional device profile layer APIs.
- **Integration role:** Standardizes test setup patterns and VUID-focused assertions across validation modules.
- **Risks/study notes:** Wrong layer path/version assumptions create misleading test results; keep tests small and one-call-per-assert where possible.

## `sources/graphics/vulkan-validation-layers/docs/debug_printf.md`
- **Purpose:** User/developer guide for shader `printf` via validation layer and RenderDoc.
- **Important symbols/config:** `VK_LAYER_PRINTF_ONLY_PRESET`, `VK_LAYER_PRINTF_ENABLE`, `VK_LAYER_PRINTF_TO_STDOUT`, verbose/buffer-size settings, message hash `0x4fe1fef9`.
- **Dependencies:** `VK_KHR_shader_non_semantic_info`, compiler support (`glslang`/`dxc`/`slangc`), required Vulkan features.
- **Integration role:** Runtime shader introspection tool adjacent to GPU-AV workflows.
- **Risks/study notes:** Output volume and buffer/memory pressure can explode; descriptor-slot and feature requirements can disable functionality unexpectedly.

## `sources/graphics/vulkan-validation-layers/docs/error_messages.md`
- **Purpose:** Explains validation error message structure, callbacks, JSON output, and file logging.
- **Important symbols/config:** `PFN_vkDebugUtilsMessengerCallbackEXT`, `VkDebugUtilsMessengerCallbackDataEXT`, `VK_VALIDATION_MESSAGE_FORMAT_JSON`, `VK_LAYER_DEBUG_ACTION`, `VK_LAYER_LOG_FILENAME`.
- **Dependencies:** Debug utils callback flow and layer settings/env var plumbing.
- **Integration role:** Defines external error-consumption contract for humans and tooling.
- **Risks/study notes:** Custom callback filters can accidentally suppress critical severities; JSON consumers should rely on structured fields, not text parsing.

## `sources/graphics/vulkan-validation-layers/docs/error_object.md`
- **Purpose:** Documents `ErrorObject`/`Location` design for richer, less error-prone error context propagation.
- **Important symbols/config:** `ErrorObject`, `Location::dot()`, `Location::pNext()`, generated `Func/Struct/Field` enums.
- **Dependencies:** Chassis-created initial location and codegen-backed enum space.
- **Integration role:** Shared mechanism for precise parameter-path reporting across validators.
- **Risks/study notes:** `Location` temporary/lifetime misuse (`dot().dot()` copies) can cause runtime errors; follow safe patterns shown.

## `sources/graphics/vulkan-validation-layers/docs/fine_grained_locking.md`
- **Purpose:** Deep design doc for replacing global validator lock with finer-grained concurrency.
- **Important symbols/config:** `validation_object_mutex`, optional disable via `VK_LAYER_FINE_GRAINED_LOCKING` / setting, `Get<>`/`GetRead<>`/`GetWrite<>`, shared_ptr lifetime rules.
- **Dependencies:** Concurrent maps, per-object locks, state-object construction/destruction discipline, command buffer locking model.
- **Integration role:** Foundation for multithreaded performance improvements across core/state tracking.
- **Risks/study notes:** Deadlock/race risks are central; many TODOs indicate partially hardened areas (atomics/encapsulation gaps).

## `sources/graphics/vulkan-validation-layers/docs/fine_grained_locking_usage.md`
- **Purpose:** User-facing enable/disable and debugging guidance for fine-grained locking.
- **Important symbols/config:** Configurable via standard layer settings; notes current non-support through `VK_EXT_validation_features`.
- **Dependencies:** Works with selected validators (core/BP/GPU-AV/DebugPrintf), not syncval yet.
- **Integration role:** Operational control plane for concurrency optimization rollout.
- **Risks/study notes:** Must triage with locking off/on to localize issues; thread-safety validator should be clean first.

## `sources/graphics/vulkan-validation-layers/docs/generated_code.md`
- **Purpose:** Describes why/how codegen is used and maintained in VVL.
- **Important symbols/config:** `scripts/generate_source.py`, CMake target `vvl_codegen`, deps `pyparsing` and `clang-format`, `BaseGenerator`, `VulkanObject`.
- **Dependencies:** Vulkan `vk.xml`, SPIR-V grammar JSON, Vulkan-Headers registry tooling.
- **Integration role:** Keeps large API/enum/grammar-dependent surfaces consistent and up to date.
- **Risks/study notes:** Script changes must check in both script and generated outputs; readability over cleverness is an explicit policy.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_descriptor_buffer.md`
- **Purpose:** Design tradeoffs for supporting `VK_EXT_descriptor_buffer` in GPU-AV/DebugPrintf.
- **Important symbols/config:** Key limits/properties (`maxResourceDescriptorBufferBindings`, range/alignment/descriptor size constraints).
- **Dependencies:** Descriptor buffer feature behavior and GPU memory visibility characteristics.
- **Integration role:** Narrows implementation strategy to preserve GPU-AV practicality under descriptor-buffer constraints.
- **Risks/study notes:** Non-host-visible memory and limited binding counts are major blockers; chosen approach intentionally sacrifices edge-device compatibility.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_descriptor_indexing.md`
- **Purpose:** Explains descriptor-indexing (bindless) validation model and GPU-AV instrumentation split.
- **Important symbols/config:** `PARTIALLY_BOUND`, `UPDATE_AFTER_BIND`, robustness features, runtime descriptor arrays, three-stage checks (OOB/class/post-process).
- **Dependencies:** Shader instrumentation, post-submit CPU validation, descriptor metadata/state tracking.
- **Integration role:** Core conceptual model for GPU-time descriptor correctness.
- **Risks/study notes:** CPU validation of huge descriptor sets is intentionally avoided for perf; correctness relies on robust instrumentation paths.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_development.md`
- **Purpose:** Developer setup guidance for GPU-AV “self validation”.
- **Important symbols/config:** `-DBUILD_SELF_VVL=ON`, `VK_LAYER_DEV_self_validation`, `VK_INSTANCE_LAYERS`, `VK_LAYER_PATH`, `VK_LOADER_DEBUG=layer`.
- **Dependencies:** Dual-layer loading order and additional build artifact manifest.
- **Integration role:** Enables validating GPU-AV’s own Vulkan calls.
- **Risks/study notes:** Wrong layer ordering invalidates self-validation coverage; debug builds can be prohibitively slow.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_post_process.md`
- **Purpose:** Documents lightweight GPU→CPU post-process channel for accessed-descriptor data.
- **Important symbols/config:** `DescriptorValidator`, `PostProcessDescriptorIndexSlot`, LUT per bound descriptor sets, unique shader ID + `OpVariable` mapping.
- **Dependencies:** Instrumented shaders, descriptor-set state buffers, pipeline SPIR-V variable maps.
- **Integration role:** Reuses descriptor validation logic at submit/post-submit time with execution-time access evidence.
- **Risks/study notes:** Correct mapping between GPU markers and CPU state is critical; errors here can misattribute diagnostics.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_selective_shader.md`
- **Purpose:** Defines selective instrumentation mode for GPU-AV.
- **Important symbols/config:** `khronos_validation.gpuav_select_instrumented_shaders` / `VK_LAYER_GPUAV_SELECT_INSTRUMENTED_SHADERS`; per-shader `VkValidationFeaturesEXT` opt-in.
- **Dependencies:** Shader module creation or `vkCreateShadersEXT` `pNext` path.
- **Integration role:** Reduces instrumentation surface and performance cost during focused debugging.
- **Risks/study notes:** Default becomes “no instrumentation” when enabled, so coverage can be unintentionally incomplete.

## `sources/graphics/vulkan-validation-layers/docs/gpu_av_shader_instrumentation.md`
- **Purpose:** Internal mechanics for SPIR-V rewriting/linking used by GPU-AV.
- **Important symbols/config:** `InstBindlessCheckPass`, offline instrumentation function modules, `gpuav::spirv::Module::LinkFunction`, Safe/Unsafe mode behavior.
- **Dependencies:** Generated shader instrumentation assets, runtime SPIR-V module linking.
- **Integration role:** Core execution-time guardrail for unsafe runtime shader operations.
- **Risks/study notes:** Driver compile-time blowups and crash-avoidance tradeoffs are explicit; unsafe mode improves perf but reduces protection.

## `sources/graphics/vulkan-validation-layers/docs/gpu_dump.md`
- **Purpose:** Introduces GPU Dump (preview) as GPU-state/data visibility tool.
- **Important symbols/config:** Preview warning for SDK evolution; `VK_LAYER_GPU_DUMP_*` settings and stdout option.
- **Dependencies:** Validation state tracking plus command-record-time buffer data capture.
- **Integration role:** Fills gap between verbose API dump and expensive GPU-AV, especially as supplemental warnings.
- **Risks/study notes:** Preview feature likely to change; captured data may be stale if app/GPU mutates later.

## `sources/graphics/vulkan-validation-layers/docs/gpu_validation.md`
- **Purpose:** High-level user guide for GPU-Assisted Validation.
- **Important symbols/config:** GPU-AV enable/config via layer settings, descriptor-slot reservation, required features (`timelineSemaphore`, atomics-related features), safe/robustness toggles.
- **Dependencies:** Shader instrumentation pipeline, GPU readback, dedicated state tracking.
- **Integration role:** Runtime-only validator for cases CPU validation cannot determine.
- **Risks/study notes:** Significant overhead and feature constraints; doc’s safe/debug mode wording should be followed carefully per use case.

## `sources/graphics/vulkan-validation-layers/docs/handle_wrapping.md`
- **Purpose:** Describes handle aliasing for non-dispatchable objects to stabilize tracking/uniqueness behavior.
- **Important symbols/config:** Handle wrapping toggle in validation layer settings/VkConfig.
- **Dependencies:** Interception and handle substitution path in chassis/state tracking.
- **Integration role:** Improves robustness on platforms with non-unique raw handles.
- **Risks/study notes:** Can interfere with extension development involving dispatchables; doc explicitly flags disable path.

## `sources/graphics/vulkan-validation-layers/docs/khronos_validation_layer.md`
- **Purpose:** Main configuration and usage overview for `VK_LAYER_KHRONOS_validation`.
- **Important symbols/config:** Four configuration paths (VkConfig, app-defined `VK_EXT_layer_settings`, settings file, environment vars).
- **Dependencies:** Layer JSON settings metadata and Vulkan-Utility-Libraries settings parser path.
- **Integration role:** Canonical operator-facing config entry point.
- **Risks/study notes:** Multiple config channels can conflict; recommend VkConfig/default generated docs for current setting names.

## `sources/graphics/vulkan-validation-layers/docs/legacy_detection.md`
- **Purpose:** Documents warning-only detection of superseded (“legacy”) API usage.
- **Important symbols/config:** Generated from `vk.xml` `<deprecate>` metadata into generated `legacy.cpp`; setting `legacy_detection` / env var variants.
- **Dependencies:** Vulkan registry metadata and generated code pipeline.
- **Integration role:** Migration aid toward modern Vulkan patterns without breaking compatibility.
- **Risks/study notes:** Warning visibility depends on callback severity filters; only reports when superseding capabilities are enabled.

## `sources/graphics/vulkan-validation-layers/docs/limitations.md`
- **Purpose:** Explains practical/architectural limits of layer-based validation.
- **Important symbols/config:** `unimplementable_validation.h` catalog; examples around `sType/pNext` ambiguity and pointer dereference limits.
- **Dependencies:** Layer position in stack and safety constraints around untrusted pointers/metadata.
- **Integration role:** Sets realistic expectations for validation coverage and failure modes.
- **Risks/study notes:** Critical for triage: absence of an error is not proof of correctness in these classes of issues.

## `sources/graphics/vulkan-validation-layers/docs/object_lifetimes.md`
- **Purpose:** Short overview of object tracking/lifetime validation.
- **Important symbols/config:** Tracks dispatchable and non-dispatchable handles; validates known-object usage and destruction.
- **Dependencies:** Global object maps and lifecycle hooks.
- **Integration role:** Baseline integrity validator for resource ownership/cleanup correctness.
- **Risks/study notes:** Minimal detail here; deeper behavior must be studied in code/docs for edge cases.

## `sources/graphics/vulkan-validation-layers/docs/portability_validation.md`
- **Purpose:** Notes prerequisites and test flow for `VK_KHR_portability_subset` validation.
- **Important symbols/config:** Requires portability-supporting driver or `VK_LAYER_KHRONOS_profiles`; test filter `VkPortability*`; env var for profile behavior.
- **Dependencies:** Profiles layer and test-driver exposure configuration.
- **Integration role:** Enables portability-subset rule verification in CI/dev.
- **Risks/study notes:** Misconfigured profile emulation can hide portability coverage gaps.

## `sources/graphics/vulkan-validation-layers/docs/python_scripts_code_style.md`
- **Purpose:** House style for Python codegen/helper scripts.
- **Important symbols/config:** Type annotations, f-strings preference, `''.join(...)` assembly pattern, line-level newline discipline.
- **Dependencies:** Python tooling conventions for script maintainability.
- **Integration role:** Reduces churn and ambiguity in script-heavy generation workflow.
- **Risks/study notes:** Style consistency directly affects review/debug speed for non-Python-focused contributors.

## `sources/graphics/vulkan-validation-layers/docs/settings.md`
- **Purpose:** Developer note on settings generation and legacy context.
- **Important symbols/config:** `scripts/generate_settings.py` from `VkLayer_khronos_validation.json.in`.
- **Dependencies:** Generated settings artifacts and historical compatibility constraints.
- **Integration role:** Centralizes settings metadata propagation across files.
- **Risks/study notes:** Legacy naming support constrains cleanup/refactor simplicity.

## `sources/graphics/vulkan-validation-layers/docs/shader_sanitizer.md`
- **Purpose:** Defines “sanitizer” category between standalone SPIR-V validity and Vulkan-runtime checks.
- **Important symbols/config:** Two-phase approach: CPU warning for constant-detectable cases + GPU-AV runtime error for executed invalid behavior.
- **Dependencies:** Core shader validation and GPU-AV instrumentation/reporting.
- **Integration role:** Conceptual framework for undefined-behavior checks like divide-by-zero.
- **Risks/study notes:** Boundary with `spirv-val` is nuanced; avoid duplicating checks or misclassifying VUs.

## `sources/graphics/vulkan-validation-layers/docs/shader_validation.md`
- **Purpose:** Detailed architecture and taxonomy of CPU-side shader validation.
- **Important symbols/config:** `spirv-val`, validation cache (`VK_EXT_validation_cache` behavior), optional `spirv-opt` passes, key source files (`shader_module`, `cc_spirv`, generated helpers).
- **Dependencies:** SPIRV-Tools, generated Vulkan/SPIR-V helpers, pipeline/shader-module state tracking.
- **Integration role:** Primary static/semi-static shader correctness engine before GPU execution.
- **Risks/study notes:** Complex cross-object timing (entry points, pipeline libraries, identifiers) makes “what to validate when” the key maintenance hazard.

## `sources/graphics/vulkan-validation-layers/docs/stateless_validation.md`
- **Purpose:** Documents parameter-level validation without deep mutable state dependency.
- **Important symbols/config:** Structure recursion, enum checks, null checks, static limit/property checks.
- **Dependencies:** Generated parameter metadata and API schema awareness.
- **Integration role:** Frontline validator; runs before core checks and can short-circuit deeper paths on failure.
- **Risks/study notes:** Early-return behavior affects downstream diagnostics and should be considered during debugging.

## `sources/graphics/vulkan-validation-layers/docs/syncval_design.md`
- **Purpose:** Comprehensive synchronization validation design/algorithm document.
- **Important symbols/config:** Hazard types (RAW/WAR/WAW/WRW/RRW), `ResourceAccessState`, `AccessContext`, fake global address space, range maps, queue batch contexts.
- **Dependencies:** Extensive state tracking, stage/access normalization (`VK_KHR_synchronization2` model), command/renderpass/queue semantics.
- **Integration role:** Theoretical/architectural basis for syncval implementation decisions.
- **Risks/study notes:** Contains explicit TODO/known limitations; some sections are design-phase and may diverge from current code behavior.

## `sources/graphics/vulkan-validation-layers/docs/syncval_development.md`
- **Purpose:** Practical developer notes for modifying syncval safely.
- **Important symbols/config:** Error diff workflow (`--gtest_filter=NegativeSyncVal*`, `--print-vu`), optional handle-normalization patch, `VVL_ENABLE_SYNCVAL_STATS`.
- **Dependencies:** Test suite, build flags, optional mimalloc stats integration.
- **Integration role:** Regression-control and profiling playbook for syncval development.
- **Risks/study notes:** Message shared-code edits can cause broad unintended output changes; diff strategy is important.

## `sources/graphics/vulkan-validation-layers/docs/syncval_usage.md`
- **Purpose:** User guide for enabling, understanding, and debugging synchronization validation.
- **Important symbols/config:** `validate_sync` setting/env vars, optional extra properties namespace, known limitations list.
- **Dependencies:** Syncval engine, debug utils messaging, layer configuration infrastructure.
- **Integration role:** Operational guidance for finding race hazards in real applications.
- **Risks/study notes:** No VUID-based identity for hazards; downstream suppression should parse stable “extra properties”.

## `sources/graphics/vulkan-validation-layers/docs/thread_safety.md`
- **Purpose:** Brief overview of thread-safety validator and config path.
- **Important symbols/config:** Managed under `VK_LAYER_KHRONOS_validation` settings.
- **Dependencies:** Layer-level threading checks and synchronization requirement metadata.
- **Integration role:** Detects external synchronization misuse in multithreaded API usage.
- **Risks/study notes:** Minimal internal detail in this doc; pair with fine-grained-locking docs for concurrency debugging context.

## `sources/graphics/vulkan-validation-layers/docs/updating_from_VK_EXT_validation_features.md`
- **Purpose:** Migration guide from deprecated `VK_EXT_validation_features` enables/disables to modern layer settings.
- **Important symbols/config:** Warning example, one-to-one mapping table (old feature enums → new settings/env vars), `VkLayerSettingsCreateInfoEXT` replacement snippet.
- **Dependencies:** Validation layer settings infrastructure and generated setting catalog.
- **Integration role:** Prevents mixed legacy/new config ambiguity and improves access to newer features.
- **Risks/study notes:** Mixed old/new settings keep deprecated precedence; migration should remove old knobs entirely.

