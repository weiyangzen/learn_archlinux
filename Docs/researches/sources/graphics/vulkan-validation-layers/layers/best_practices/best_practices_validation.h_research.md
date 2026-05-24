# Research: sources/graphics/vulkan-validation-layers/layers/best_practices/best_practices_validation.h

Source group: `group-022003-cec7841d61c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `best_practices_validation.h`
- **Purpose:** Main declaration hub for Best Practices validation layer logic (instance-level and device-level), including pre-call validation hooks, post-call recording hooks, and helper validators used across many compilation units.
- **Important symbols/config:** `bp_state::Instance`, `BestPractices`, `LogResult<>`, vendor gate `VendorCheckEnabled(BPVendorFlags)`, stateful trackers (`memory_free_events_`, `clear_colors_`, `pipelines_used_in_frame_`), and helper predicates `RenderPassUsesAttachmentOnTile` / `RenderPassUsesAttachmentAsImageOnly`.
- **Dependencies:** Heavily depends on core layer infrastructure (`validation_object`, state tracker types, generated method headers, SPIR-V module types, container utils, locking primitives).
- **Integration role:** Defines the contract that all `bp_*.cpp` files implement; also bridges generated chassis dispatch hooks with custom best-practice checks.
- **Risks:** Very broad surface area means signature drift and behavior coupling are easy; concurrent data members rely on correct lock usage; vendor-specific branches can silently diverge in quality.
- **Study notes:** Treat this as the index: map each declared `PreCallValidate*`/`PostCallRecord*` method to its corresponding `bp_*.cpp` implementation first.

## `bp_buffer.cpp`
- **Purpose:** Buffer creation best-practice check.
- **Important symbols/config:** `PreCallValidateCreateBuffer`; warns when `queueFamilyIndexCount > 1` with `VK_SHARING_MODE_EXCLUSIVE`.
- **Dependencies:** `BestPractices` logger + Vulkan create info fields.
- **Integration role:** Early creation-time quality signal for queue sharing misuse patterns.
- **Risks:** Warning-only heuristic; valid advanced ownership-transfer workflows may intentionally use this pattern.
- **Study notes:** Pairs conceptually with analogous image sharing-mode warning in `bp_image.cpp`.

## `bp_cmd_buffer.cpp`
- **Purpose:** Command-buffer lifecycle and submission-oriented checks, plus event signaling consistency across primary/secondary command buffers.
- **Important symbols/config:** `Created(vvl::CommandBuffer&)`, `PreCallValidateAllocateCommandBuffers`, `PreCallValidateBeginCommandBuffer`, `PreCallValidateGetQueryPoolResults`, `PreCallValidateCmdExecuteCommands`, local `EventValidator`.
- **Dependencies:** `bp_state::CommandBufferSubState`, queue family flags, query pool state, event signaling metadata.
- **Integration role:** Initializes per-command-buffer BP substate and enforces usage hints before submit-time execution.
- **Risks:** Event-state analysis is heuristic and order-sensitive; secondary command buffer assumptions can produce noisy warnings in complex engines.
- **Study notes:** Key pattern: pre-call checks consume substate accumulated earlier and from prior submissions (`num_submits`).

## `bp_cmd_buffer_nv.cpp`
- **Purpose:** NVIDIA-focused command-buffer performance checks (Z-cull behavior and clear-color compression guidance).
- **Important symbols/config:** `ValidateZcullScope`, `ValidateZcull`, `RecordClearColor`, `ValidateClearColor`, constants `kZcullDirectionBalanceRatioNVIDIA`, `kMaxRecommendedNumberOfClearColorsNVIDIA`, and format allowlist `kCustomClearColorCompressedFormatsNVIDIA`.
- **Dependencies:** Format utility helpers (`vkuFormatHas*`, `vkuFormatIs*`), command buffer NV substate, thread-safe `clear_colors_` cache.
- **Integration role:** Called from clear/depth-clear paths to issue vendor tuning warnings tied to attachment usage history.
- **Risks:** Compression heuristics are format- and value-sensitive; string-building for format lists is runtime overhead but minor.
- **Study notes:** Understand `GetRawClearColor` + normalization logic first; many warnings depend on raw-bit interpretation, not float semantic equality.

## `bp_constants.h`
- **Purpose:** Central constants/enums for BP heuristics and vendor toggles.
- **Important symbols/config:** Thresholds for AMD/NVIDIA/Arm/IMG (`kMaxRecommendedBarriersSizeAMD`, `kPipelineLayoutFastDescriptorSpaceNVIDIA`, etc.), `BPVendorFlagBits`, `IMAGE_SUBRESOURCE_USAGE_BP`, `ZcullDirection`, `SpecialUseVUIDs`.
- **Dependencies:** Vulkan core types and `<chrono>`.
- **Integration role:** Shared tuning layer for warnings emitted across all BP modules.
- **Risks:** Hardcoded thresholds can age poorly across architectures/drivers; comments indicate some are “ball park” values.
- **Study notes:** Any warning behavior change likely starts here; track constant usage sites with global search before edits.

## `bp_copy_blit_resolve.cpp`
- **Purpose:** Best-practice checks for clears, blits, resolves, and image copies.
- **Important symbols/config:** `ClearAttachmentsIsFullClear`, `ValidateClearAttachment`, `PreCallValidateCmdClearAttachments`, `ValidateCmdResolveImage`, templated `ValidateCmdBlitImage`, clear-image/depth-stencil-image checks, AMD/NVIDIA/Arm vendor branches.
- **Dependencies:** Render pass state, dynamic rendering info, image/view state lookup, NV clear-color and Z-cull validators.
- **Integration role:** Enforces efficient clear/load-store patterns and flags bandwidth-heavy operations (especially tile-based and vendor-specific cases).
- **Risks:** Full-clear inference in secondary CBs is deferred and heuristic; dynamic rendering path has TODO for full-clear attachment validation.
- **Study notes:** Split analysis into two regimes: render-pass attachment semantics vs standalone image command semantics.

## `bp_descriptor.cpp`
- **Purpose:** Descriptor allocation/update/pool/template/sampler best-practice checks.
- **Important symbols/config:** `PreCallValidateAllocateDescriptorSets`, `PreCallValidateCreateSampler`, `PreCallValidateUpdateDescriptorSets`, `PreCallValidateCreateDescriptorUpdateTemplate`, `PreCallValidateCreateDescriptorPool`.
- **Dependencies:** Descriptor pool/layout state, maintenance1 extension behavior, mutable descriptor `pNext` parsing.
- **Integration role:** Catches descriptor resource pressure and vendor-preferred sampler/template usage patterns.
- **Risks:** Some recommendations are vendor-opinionated and may conflict with app architecture; maintenance-dependent warnings can differ by feature enablement.
- **Study notes:** The `ads_state_data.required_descriptors_by_type` path is important for actionable pool exhaustion diagnostics.

## `bp_device_memory.cpp`
- **Purpose:** Memory allocation/free/bind best-practice checks and tracking.
- **Important symbols/config:** `PreCallRecordAllocateMemory`, `PreCallValidateAllocateMemory`, `PreCallRecordFreeMemory`, `ValidateBindBufferMemory`, `ValidateBindImageMemory`, `ValidateBindMemory`, partial-failure diagnostics in `ManualPostCallRecordBind*Memory2`.
- **Dependencies:** Device memory/image/buffer state, memory property tables, NV pageable-memory extension, mutex-protected free-event deque.
- **Integration role:** Warns on reallocation churn, missing memory priority hints, small dedicated allocations, transient image lazy-memory mismatches, and partial bind failures.
- **Risks:** Reuse detection compares allocation sizes with threshold logic; message text may over-assume reuse feasibility in allocator designs.
- **Study notes:** Distinguish pre-call validation from pre/post-call recording; this file depends on temporal history.

## `bp_drawdispatch.cpp`
- **Purpose:** Draw/dispatch command validation and associated state recording (push constants, small draw patterns, Arm index-buffer quality analysis).
- **Important symbols/config:** `ValidateCmdDrawType`, `ValidateCmdDispatchType`, `ValidatePushConstants`, `RecordCmdDrawType`, `ValidateIndexBufferArm`, `PostTransformLRUCacheModel`, many `PreCallValidate*` and `PostCallRecord*` draw variants.
- **Dependencies:** Command buffer substate, bound index buffer memory visibility, last-bound pipeline state, vendor constants.
- **Integration role:** Central runtime-quality layer for draw/dispatch command streams; updates metrics used by other BP warnings.
- **Risks:** `ValidateIndexBufferArm` can be CPU-expensive (index scans, bitsets) and depends on mapped driver data availability; warnings may be skipped when memory unavailable.
- **Study notes:** The LRU cache model is a key heuristic artifact; treat results as estimations, not hardware-truth.

## `bp_framebuffer.cpp`
- **Purpose:** Framebuffer attachment transient/non-transient suitability checks.
- **Important symbols/config:** `ValidateAttachments`, `PreCallValidateCreateFramebuffer`.
- **Dependencies:** Render pass attachment load/store ops, image view -> image usage flags, physical memory type properties.
- **Integration role:** Ensures attachment behavior aligns with transient/lazy allocation opportunities and avoids mismatched usage.
- **Risks:** Heuristic around “should be transient” depends on load/store ops only; advanced multi-pass reuse can intentionally violate recommendation.
- **Study notes:** Skips imageless framebuffers; only validates when concrete attachments are supplied.

## `bp_image.cpp`
- **Purpose:** Image creation best-practice checks and queue-time image subresource usage tracking/validation.
- **Important symbols/config:** `PreCallValidateCreateImage`, `QueueValidateImageView`, overloaded `QueueValidateImage`, `ValidateImageInQueueArmImg`, `ValidateImageInQueue`, `Created(vvl::Image&)`.
- **Dependencies:** Queue/device/image state, maintenance9 behavior, queue-family transfer properties query, usage-history substate.
- **Integration role:** Combines creation-time heuristics (tiling, sample count, formats, usage flags) with runtime cross-queue ownership and tile-memory efficiency checks.
- **Risks:** Queue ownership warnings are nuanced (maintenance9 exceptions); usage history correctness is critical for downstream warning quality.
- **Study notes:** This is the core for image usage chronology; many other modules enqueue callbacks that end up here.

## `bp_instance_device.cpp`
- **Purpose:** Instance/device creation-time checks, queue family property retrieval sanity checks, submit-time event-state checks, and sparse binding validation.
- **Important symbols/config:** `ValidateSpecialUseExtensions`, `PreCallValidateCreateInstance`, `PreCallValidateCreateDevice`, `ValidateCommonGetPhysicalDeviceQueueFamilyProperties`, `PreCallRecordQueueSubmit`, `PreCallValidateQueueSubmit*`, `PreCallValidateQueueBindSparse`, `ManualPostCallRecordQueueBindSparse`, `ManualPostCallRecordQueueSubmit`.
- **Dependencies:** Dispatch queries for properties/extensions, physical-device state bookkeeping, event state, sparse image metadata tracking.
- **Integration role:** Entry-point policy layer for API usage hygiene before deeper per-command checks.
- **Risks:** Extension recommendation quality depends on runtime extension enumeration completeness; sparse-binding checks intentionally warn rather than fail for missing requirement queries.
- **Study notes:** There are two `EventValidator` structs in different files (`bp_cmd_buffer.cpp` and here) covering different lifecycle stages (execute vs submit).

## `bp_pipeline.cpp`
- **Purpose:** Graphics/compute pipeline creation and shader-stage best-practice checks, including vendor-specific shader/workgroup and layout guidance.
- **Important symbols/config:** `ValidateCreateGraphicsPipeline`, `PreCallValidateCreateGraphicsPipelines`, `PreCallValidateCreateComputePipelines`, `ValidateShaderStage`, `ValidateComputeShaderArm`, `ValidateComputeShaderAmd`, `PreCallValidateCreatePipelineLayout`, `PreCallValidateCmdBindPipeline`, plus cache tracking (`pipeline_cache_`, `num_pso_`).
- **Dependencies:** Pipeline/render-pass/descriptor layout/shader SPIR-V state, mesh shader device properties, extension/feature flags.
- **Integration role:** High-impact pipeline quality gate tying static pipeline metadata to runtime vendor tuning recommendations.
- **Risks:** Threshold-based warnings (dynamic state count, layout size, PSO count) may be noisy for engines with deliberate high-variance pipelines; mesh/task checks rely on preferred limits, not hard validity.
- **Study notes:** Separate “correctness-adjacent” warnings (e.g., missing rendering info with null render pass) from pure performance guidance when triaging output.

