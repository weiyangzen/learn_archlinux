# Research: sources/graphics/vulkan-validation-layers/tests/unit/parent_positive.cpp

Source group: `group-022143-38d2a4da7573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/others.cpp`

- **Purpose**: Large negative-validation suite for generic/stateless Vulkan checks (API version gating, required/optional params, enum/flag ranges, `pNext` correctness, extension dependency logic, hash stability/collision checks, parent/object misuse, and selected feature/extension corner cases).
- **Important symbols/configuration**:
  - Test fixture: `VkLayerTest`.
  - Core harness calls: `SetTargetApiVersion`, `AddRequiredExtensions`, `AddRequiredFeature`, `Init/InitFramework/InitState/InitRenderTarget`.
  - Validation assertions: `m_errorMonitor->SetDesiredError/SetDesiredWarning/SetUnexpectedError`, `VerifyFound`.
  - Hash checks: `GetVuidMap()`, `hash_util::VuidHash(...)` with fixed expected constants.
  - Multiple platform/feature guards: `GTEST_SKIP`, `#ifdef VK_USE_PLATFORM_METAL_EXT`, `#if !defined(VK_USE_PLATFORM_ANDROID_KHR)`, maintenance5-dependent behavior.
- **Dependencies**:
  - Vulkan headers and generated VUID message map (`generated/vk_validation_error_messages.h`).
  - Test framework wrappers (`vkt::*`, `vku::InitStructHelper`, queue/device helpers, pipeline helpers).
- **Integration role**:
  - Regression safety net for validation-layer stateless/object-lifetime error reporting.
  - Verifies exact VUID/warning strings expected by downstream tooling and by users filtering diagnostics.
  - Covers extension XML dependency logic paths that are easy to regress in generated validation metadata.
- **Risks**:
  - Brittle to spec/VUID churn and message text changes.
  - Environment variance (driver, platform, supported extensions) can cause skips or behavioral divergence.
  - Some tests are explicitly disabled/TODO-linked, leaving known coverage gaps.
- **Study notes**:
  - Useful “index file” for how VVL expects malformed calls to be reported.
  - The maintenance5 branches are important for understanding changing validation semantics across API eras.
  - Hash stability tests imply external clients depend on stable VUID-hash mapping.

---

### `sources/graphics/vulkan-validation-layers/tests/unit/parent.cpp`

- **Purpose**: Focused negative tests for **common-parent** and cross-object ownership rules (instance/device/physical-device/surface/pipeline/descriptors/memory/display/data-graph objects created under one parent but used with another).
- **Important symbols/configuration**:
  - Fixture: `NegativeParent : ParentTest`.
  - Key pattern: create `m_second_device` (or second instance/physical device), then intentionally mix handles.
  - Extensions/features are selectively enabled per scenario (`VK_KHR_BIND_MEMORY_2`, swapchain/surface/display, shader object, map-memory-2, ARM data graph/tensors, etc.).
  - Expected failures are mostly `VUID-*-commonparent` or `*-parent` variants.
- **Dependencies**:
  - Parent/shared test harness (`ParentTest`, `layer_validation_tests.h`).
  - Helpers for shader, pipeline, and data-graph objects (`shader_helper.h`, `pipeline_helper.h`, `data_graph_objects.h`).
  - Wrapper types (`vkt::Device`, `vkt::Buffer/Image/Sampler/Swapchain/...`).
- **Integration role**:
  - Validates object-tracker and dispatch-parent bookkeeping across many API families.
  - Confirms VVL correctly detects wrong-parent handle usage even when handles are otherwise valid.
  - Extends coverage into newer domains (shader object, tensor/data-graph ARM paths), not just classic graphics objects.
- **Risks**:
  - High platform sensitivity for display/surface tests and multi-instance setup.
  - Disabled tests and spec-issue comments indicate evolving requirements and partial coverage.
  - False negatives possible if helper wrappers inadvertently normalize or hide misuse patterns.
- **Study notes**:
  - Repeated “second parent then misuse” structure makes this file a template for adding new common-parent regressions.
  - Good map of where Vulkan spec uses `commonparent` vs stricter explicit `*-parent` VUIDs.

---

### `sources/graphics/vulkan-validation-layers/tests/unit/parent_positive.cpp`

- **Purpose**: Positive counterpart for parent checks; confirms an **ignored parameter** case does not spuriously trigger common-parent validation.
- **Important symbols/configuration**:
  - `ParentTest::~ParentTest()` cleanup of `m_second_device` lifecycle.
  - `PositiveParent, ImagelessFramebuffer`: Vulkan 1.2 + `imagelessFramebuffer` feature, uses `VK_FRAMEBUFFER_CREATE_IMAGELESS_BIT`.
  - Intentionally provides `pAttachments` while imageless mode is enabled; test expects no error.
- **Dependencies**:
  - Same parent test framework (`layer_validation_tests.h`) and `vkt`/`vku` helpers.
- **Integration role**:
  - Guards against over-validation: ensures ignored fields are not incorrectly parent-checked.
  - Balances negative suite by proving valid usage path.
- **Risks**:
  - Narrow scope (single positive test) means limited protection against other false-positive parent checks.
- **Study notes**:
  - This file establishes the contract that “ignored by spec” fields should be ignored by parent validation too.

