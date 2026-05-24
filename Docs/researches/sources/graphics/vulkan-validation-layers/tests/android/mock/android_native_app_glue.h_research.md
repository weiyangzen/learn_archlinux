# Research: sources/graphics/vulkan-validation-layers/tests/android/mock/android_native_app_glue.h

Source group: `group-022094-5ea0cd66bdf4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/android/mock/README.md`

### Purpose
Documents why the Android mock layer exists in test infrastructure: to locally simulate minimum Android Hardware Buffer (AHB)-related behavior needed for Vulkan extension testing without requiring real Android deployment.

### Important symbols / configuration
- `VK_ANDROID_external_memory_android_hardware_buffer`
- `VK_ANDROID_external_format_resolve`
- Mentions `MockICD` strategy decision:
  - Do **not** port/deploy MockICD on Android.
  - Instead, mock only minimal AHB calls.

### Dependencies
- Conceptual dependency on Vulkan Android extension behavior and AHB APIs.
- Test workflow dependency on existing MockICD-based infrastructure and CI runners (e.g., GitHub CI), but adapted through local AHB stubs.

### Integration role
- Serves as rationale/spec note for `tests/android/mock` fixtures.
- Aligns Android-specific extension testability with desktop/local CI environments.
- Defines boundaries: mock path is for logic coverage, not device-equivalent validation.

### Risks / limitations
- Explicitly not a replacement for physical Android hardware testing.
- Potential fidelity gap between mocked AHB calls and real Android driver/runtime behavior.
- Risk of false confidence if teams rely on mock-only validation for Android-specific edge cases.

### Study notes
- Treat this as a testing policy statement: “minimum viable Android API simulation.”
- When reading adjacent files, expect narrow mocks targeting AHB call surfaces rather than full Android runtime emulation.
- Validate which extension behaviors still require real-device integration tests.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/android/mock/android_native_app_glue.h`

### Purpose
Placeholder shim header to satisfy build/include expectations for Android-native glue in mock test contexts.

### Important symbols / configuration
- Only contains:
  - License header.
  - `#pragma once`.
- No types, functions, or macros defined in this snippet.

### Dependencies
- Compile-time dependency only: code may include this header path to mirror Android include structure.
- No runtime dependency evident from this file content.

### Integration role
- Likely acts as a stub to unblock non-Android/local builds of Android-targeted tests.
- Prevents missing-include failures where `android_native_app_glue.h` is expected.

### Risks / limitations
- If tests/source begin relying on real symbols from Android glue, this empty stub will break compilation or silently hide missing behavior until later.
- Can drift from upstream Android NDK expectations if not maintained alongside test needs.

### Study notes
- Confirm where this header is included and whether any symbol usage is currently guarded.
- Watch for future additions: this file is a likely extension point for minimal mock definitions.

