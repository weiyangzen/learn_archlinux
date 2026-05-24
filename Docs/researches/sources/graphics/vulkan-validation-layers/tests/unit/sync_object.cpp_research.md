# Research: sources/graphics/vulkan-validation-layers/tests/unit/sync_object.cpp

Source group: `group-022158-ebe77ec47c57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/unit/sync_object.cpp`

**Purpose**
- Large negative-test suite for Vulkan synchronization validation.
- Verifies that invalid sync usage triggers expected VUIDs across:
  - `vkCmdPipelineBarrier` / `vkCmdPipelineBarrier2`
  - queue-family ownership transfers
  - semaphore/fence submit semantics (binary + timeline)
  - image layout/access/stage compatibility
  - feature/extension-gated sync behavior (sync2, maintenance, video, ray tracing, descriptor heap, etc.).

**Important symbols/configuration**
- Test fixture: `NegativeSyncObject : SyncObjectTest`.
- Core testing pattern:
  - Configure API version/extensions/features (`SetTargetApiVersion`, `AddRequiredExtensions`, `AddRequiredFeature`).
  - Build invalid command/submit scenario.
  - Expect validation error with `m_errorMonitor->SetDesiredError("VUID-...")`.
  - Call API and `VerifyFound()`.
- Heavy helper usage:
  - `BarrierQueueFamilyTestHelper` and `Barrier2QueueFamilyTestHelper` for repeatable barrier + ownership transfer cases.
  - `RenderPassSingleSubpass`, `vkt::Image`, `vkt::Buffer`, `vkt::CommandBuffer`, `vkt::Semaphore`, etc.
- Contains many sync1/sync2 mirrored tests (`Barriers` vs `Sync2Barriers`, depth-stencil non-separate variants, queue-family variants).
- Includes regression-style tests referencing known issues (e.g., comments with GitHub/GitLab links).

**Dependencies**
- GoogleTest (`gtest`).
- Vulkan-ValidationLayers test framework headers:
  - `layer_validation_tests.h`, `sync_helper.h`, `render_pass_helper.h`, `external_memory_sync.h`.
- Vulkan feature/extension matrix heavily affects executed branches (many `GTEST_SKIP`/optional extension gates).

**Integration role**
- Acts as a high-coverage conformance guard for synchronization validation logic.
- Encodes expected VUID mapping for many spec rules; catches regressions when validation rules or spec mappings change.
- Serves as behavioral reference for both legacy sync1 and synchronization2 paths.

**Risks / maintenance hotspots**
- **Spec churn sensitivity**: VUID IDs and exact trigger conditions can change; this file will break often after spec/layer updates.
- **High combinatorial complexity**: many optional extension branches and queue-family prerequisites can mask failures/skips.
- **Duplication drift**: sync1/sync2 parallel tests may diverge unintentionally.
- **Flaky timing potential**: a few timeline/in-use tests use sleeps and multi-queue ordering assumptions.
- **Readability burden**: very long file with repeated setup patterns; harder to isolate root cause when failures occur.

**Study notes**
- Best read by thematic blocks:
  1. Barrier validity inside/outside render pass and subpass self-dependency.
  2. Queue-family ownership transfer correctness (exclusive vs concurrent sharing).
  3. Access-mask vs stage-mask compatibility (sync1 and sync2).
  4. Layout/usage/aspect-mask legality (including depth/stencil, multi-planar, video layouts).
  5. Semaphore timeline/binary submit invariants (signal/wait order, value monotonicity, feature gating).
- For debugging failed tests, track:
  - enabled API version/features/extensions,
  - queue family topology (`graphics/compute/transfer-only`),
  - expected VUID string used in `SetDesiredError`.

