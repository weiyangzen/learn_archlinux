# Research: sources/graphics/vulkan-validation-layers/tests/unit/imageless_framebuffer_positive.cpp

Source group: `group-022140-991a9aeecd6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/imageless_framebuffer.cpp`
- **Purpose:** Negative coverage for imageless framebuffer validation, especially `VkFramebufferAttachmentImageInfo`, render pass begin attachment matching, multiview, fragment shading rate, 3D view misuse, and pNext-chain validity.
- **Important symbols/config:** `NegativeImagelessFramebuffer`; heavy use of `CreateRenderPassBeginTest(...)` with explicit VUID expectations; toggles extensions/features (`VK_KHR_IMAGELESS_FRAMEBUFFER`, `VK_KHR_CREATE_RENDERPASS_2`, `VK_KHR_MULTIVIEW`, `VK_KHR_FRAGMENT_SHADING_RATE`, `VK_KHR_DYNAMIC_RENDERING`, etc.).
- **Dependencies:** `layer_validation_tests.h`, `render_pass_helper.h`, wrappers (`vkt::Framebuffer/Image/ImageView/CommandBuffer`), `vku::InitStructHelper`, error monitor (`SetDesiredError/VerifyFound`).
- **Integration role:** Acts as spec-conformance guardrails for many imageless VUs (creation-time and begin-render-pass-time), including secondary command buffer inheritance behavior.
- **Risks:** High maintenance burden because VUID strings and rule boundaries can shift with spec/layer updates; many tests mutate shared structs inline, so accidental state leakage can cause brittle failures.
- **Study notes:** This file is a practical VUID map for imageless framebuffer rules (count/usage/flags/format/sample/layer/extent/view-type/pNext), including nuanced cases like mip-level-sized framebuffers and 3D image-view restrictions.

## `sources/graphics/vulkan-validation-layers/tests/unit/imageless_framebuffer_positive.cpp`
- **Purpose:** Positive (no-error) scenarios for imageless framebuffer usage, including 3D-image-backed compatible views, secondary command buffer inheritance, and fragment shading rate/multiview valid combinations.
- **Important symbols/config:** `PositiveImagelessFramebuffer`; tests `BasicUsage`, `Image3D`, `SecondaryCmdBuffer`, `FragmentShadingRateDimensionsMultiview`.
- **Dependencies:** Same framework/helpers as negative file; relies on feature gates (`imagelessFramebuffer`, `attachmentFragmentShadingRate`, `multiview`) and physical device FSR properties.
- **Integration role:** Prevents regressions where validation becomes overly strict and rejects legal imageless configurations.
- **Risks:** “Positive” tests may still depend on subtle platform support details (formats/properties/features), so skip logic quality is important.
- **Study notes:** Useful contrast against negative file: it documents what *must* remain allowed (not just what must be rejected).

## `sources/graphics/vulkan-validation-layers/tests/unit/instance_positive.cpp`
- **Purpose:** Positive instance-lifecycle and instance-query sanity checks.
- **Important symbols/config:** `PositiveInstance`; covers multi-instance create/destroy sequencing, validation layer instance extension enumeration, enum usage before logical device creation, and empty layer settings pNext case.
- **Dependencies:** Core framework, `vk::CreateInstance/DestroyInstance`, `vk::EnumerateInstanceExtensionProperties`, helper `IsImageFormatSupported`.
- **Integration role:** Baseline assurance that common instance operations and validation-layer extension surfacing behave correctly.
- **Risks:** Extension list expectations can drift if validation layer advertised extension set changes.
- **Study notes:** `ValidationInstanceExtensions` effectively enforces the layer’s advertised extension contract.

## `sources/graphics/vulkan-validation-layers/tests/unit/instanceless.cpp`
- **Purpose:** Negative tests for `vkCreateInstance`/`vkDestroyInstance` and related behavior before full framework state, including extension dependency chains, pNext validity, enum validation in settings structs, allocation callback compatibility, and race-style destruction coverage.
- **Important symbols/config:** `NegativeInstanceless`; global `dummy_instance`; helper alloc/free callbacks (`DummyAlloc` etc.); platform guards and several disabled tests.
- **Dependencies:** Threading (`<thread>`), framework monitor API, direct Vulkan instance/device calls.
- **Integration role:** Exercises stateless/entry-point validation paths and loader/layer boundary behavior that can be missed by device-centric tests.
- **Risks:** Platform-conditional behavior (Windows allocator caveat, MockICD-only/disabled tests) can hide regressions on some CI matrices.
- **Study notes:** Good reference for dependency VUID `01388`, pNext structural VUID patterns, and destroy-time callback compatibility (`00631`).

## `sources/graphics/vulkan-validation-layers/tests/unit/layer_settings.cpp`
- **Purpose:** Primarily negative/warning-path validation for `VkLayerSettingsCreateInfoEXT` parsing and behavior, plus duplicate-message throttling behavior.
- **Important symbols/config:** `NegativeLayerSettings`; custom `CustomStruct` sType tests; settings keys like `custom_stype_list`, `duplicate_message_limit`, `enable_message_limit`, `message_id_filter`, `debug_action`, `report_flags`, `log_filename`.
- **Dependencies:** Layer settings extension types, framework monitor warnings/errors, repeated stateless trigger via invalid `VkPhysicalDeviceProperties2KHR` pNext.
- **Integration role:** Verifies robustness and user-facing diagnostics of runtime layer configuration parsing.
- **Risks:** Some tests labeled “Positive Test” live in a negative suite; wording drift and mixed intent can confuse maintainers.
- **Study notes:** Strong source for how message filtering accepts VUID string, hex ID, and decimal ID forms; also shows duplicate warning suppression semantics including “last warning” message.

## `sources/graphics/vulkan-validation-layers/tests/unit/layer_settings_positive.cpp`
- **Purpose:** Positive acceptance tests for recognized layer settings and valid values.
- **Important symbols/config:** `PositiveLayerSettings`; `AllSettings` enumerates many supported setting names/types; focused `ReportFlags` and `DebugAction` valid combinations.
- **Dependencies:** Framework init with `VkLayerSettingsCreateInfoEXT`, warning/error monitor in “expect success” mode.
- **Integration role:** Contract test for layer settings schema: detects accidental removal/type changes for supported options.
- **Risks:** `AllSettings` is a large static list that can become stale as settings evolve (high update churn).
- **Study notes:** Best inventory snapshot of currently expected public settings (excluding deprecated/internal, per comment).

## `sources/graphics/vulkan-validation-layers/tests/unit/layer_utils_positive.cpp`
- **Purpose:** Unit-style positive checks for internal utility logic not requiring full Vulkan runtime setup.
- **Important symbols/config:** `PositiveLayerUtils`; tests `GetEffectiveExtent`, plane-aspect helpers (`IsOnlyOneValidPlaneAspect`, `IsValidPlaneAspect`, `IsMultiplePlaneAspect`), and layout classifiers (`IsImageLayoutDepthOnly`, `IsImageLayoutStencilOnly`).
- **Dependencies:** `utils/image_utils.h` plus framework test harness.
- **Integration role:** Protects low-level helper correctness that higher-level validators depend on.
- **Risks:** Enum-space growth in Vulkan can make exhaustive “all layouts except X” arrays stale, causing false assumptions.
- **Study notes:** `GetEffectiveExtent` corner-sampled + mip-rounding edge cases are especially valuable for reasoning about image subresource validation math.

## `sources/graphics/vulkan-validation-layers/tests/unit/legacy.cpp`
- **Purpose:** Negative/warning tests for legacy-usage detection feature and warning muting behavior.
- **Important symbols/config:** `NegativeLegacy : LegacyTest`; static `legacy_detection` setting enable (`kLegacySettingCreateInfo`); warning IDs like `WARNING-legacy-renderpass2`, `WARNING-legacy-dynamicrendering`, `WARNING-legacy-gpdp2`, `WARNING-legacy-extension`.
- **Dependencies:** `LegacyTest` utilities (implemented in positive legacy file), layer settings, platform-specific skip guards, extension/API-version setup.
- **Integration role:** Ensures deprecated/promoted-path usage emits intended advisory warnings and respects one-time/report filtering behavior.
- **Risks:** Several tests skip on MockICD/Android/macOS due static warning-state reset behavior, leaving coverage gaps in shared CI.
- **Study notes:** Highlights distinction between “supported vs enabled” extension warning pathways and promoted-extension warning behavior at device creation.

## `sources/graphics/vulkan-validation-layers/tests/unit/legacy_positive.cpp`
- **Purpose:** Positive legacy-detection behavior and shared legacy helper implementation.
- **Important symbols/config:** Defines `LegacyTest::CreateRenderPass()` helper; `PositiveLegacy` tests verify no warnings when legacy detection off/default or warnings are filtered.
- **Dependencies:** Vulkan render pass/framebuffer wrappers, layer settings (`legacy_detection`, `message_id_filter`), inherited `LegacyTest`.
- **Integration role:** Counterpart to `legacy.cpp`, proving configurable suppression/disable paths function correctly.
- **Risks:** Shared helper changes can affect both positive and negative legacy suites; warning-state behavior may vary by test environment unloading semantics.
- **Study notes:** `CreateRenderPass()` is the canonical trigger path for legacy renderpass2 warning tests across the legacy suite.

