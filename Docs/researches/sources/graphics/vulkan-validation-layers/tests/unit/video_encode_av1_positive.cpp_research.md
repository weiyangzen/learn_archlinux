# Research: sources/graphics/vulkan-validation-layers/tests/unit/video_encode_av1_positive.cpp

Source group: `group-022167-28636a793ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/video_encode.cpp`

- **Purpose:** Negative unit coverage for generic Vulkan video encode validation (`VK_KHR_video_encode_queue` + related paths). Each test intentionally violates one rule and asserts the expected VUID.
- **Important symbols/config:**
  - `NegativeVideoEncode : VkVideoLayerTest`
  - Core helpers: `VideoConfig`, `VideoContext`, `VideoEncodeInfo`, `VideoEncodeRateControlInfo`, `VideoEncodeRateControlLayerInfo`
  - Validation harness: `m_errorMonitor->SetDesiredError/SetAllowedFailureMsg/VerifyFound`
  - Config selectors: `GetConfigEncode`, `GetConfigDecode`, `GetConfigsWithReferences`, `GetConfigsWithRateControl`, `FilterConfigs`, etc.
  - Heavy use of per-profile caps (`EncodeCaps()`, `Caps()`) to construct boundary-invalid values.
- **Dependencies:**
  - `../framework/video_objects.h` test framework abstractions
  - `generated/enum_flag_bits.h` (flag aggregates like `AllVkVideoEncodeRateControlModeFlagBitsKHR`)
  - Vulkan video encode commands (`vkCmdEncodeVideoKHR`, `vkCmdControlVideoCodingKHR`, `vkCreateVideoSessionKHR`, query pool APIs, etc.)
- **Integration role:**
  - Acts as the broad negative compliance matrix for non-codec-specific encode rules: session creation, session params/quality level interactions, DPB slot/resource state, image layouts/usages, buffer bounds/alignment, protected memory constraints, rate-control semantics, query/inline-query behavior.
- **Risks:**
  - High fragility to spec/VUID renumbering and wording changes.
  - Many capability-gated `GTEST_SKIP`s can hide regressions on limited hardware.
  - `SetAllowedFailureMsg` can mask primary failure source if overused.
  - Stateful command-buffer/session interactions are complex; false positives/negatives possible if helper behavior changes.
- **Study notes:**
  - Read this file by thematic blocks (quality level, session params, begin/control coding, encode resource checks, queries) rather than test-by-test sequentially.
  - Track VUID families (`082xx`, `083xx`, `103xx`) to map spec area quickly.
  - Compare with positive tests to understand intended valid state transitions.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_av1.cpp`

- **Purpose:** Negative unit coverage for AV1-specific encode validation (`videoEncodeAV1` feature, AV1 codec chains/structures, AV1 capability flags, AV1 rate-control and prediction semantics).
- **Important symbols/config:**
  - `NegativeVideoEncodeAV1 : VkVideoLayerTest`
  - AV1 config path: `GetConfigEncodeAV1`, `GetConfigsEncodeAV1`, `EncodeCapsAV1()`
  - AV1 codec structs and fields: `VkVideoEncodeAV1*`, `StdVideoAV1*`, prediction modes, reference-name masks, tile constraints, OBU extension headers, temporal/spatial IDs, Q-index controls.
  - Utility path: `VideoEncodeRateControlTestUtils` for state/info mismatch validation patterns.
- **Dependencies:**
  - `../framework/video_objects.h`
  - Vulkan AV1 encode extension types/commands and AV1 standard structs
  - Generic test harness (`m_errorMonitor`, `VideoContext`, command buffer wrappers)
- **Integration role:**
  - Codec-specialization layer on top of generic encode tests, validating AV1-only rules: required pNext chains, AV1 session parameter limitations, AV1 capability-bit feature gating, AV1 prediction/reference combinatorics, AV1 tile and quantizer constraints.
- **Risks:**
  - Very capability-dependent; many branches only run on specific AV1 hardware profiles.
  - Complex reference-name mask logic can be hard to maintain and easy to break silently.
  - Multiple allowed-failure VUIDs in some tests reduce strictness of failure attribution.
  - Tight coupling to AV1 spec details (flags, masks, frame types) increases maintenance cost when spec evolves.
- **Study notes:**
  - Group mental model into: profile/feature enablement, session/session-params constraints, rate control, prediction mode/reference mask rules, tile limits, extension-header temporal/spatial checks.
  - Pay attention to tests that intentionally vary supported/unsupported capability bits; these encode expected fallback behavior.
  - Cross-check with AV1 positive file to understand legal counterparts.

---

## FILE: `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_av1_positive.cpp`

- **Purpose:** Positive AV1 encode tests verifying the framework and validation layer accept representative legal AV1 workflows.
- **Important symbols/config:**
  - `PositiveVideoEncodeAV1 : VkVideoLayerTest`
  - Baseline success flow in `Basic` (session/resource setup, rate control, DPB references, multi-submit usage)
  - Focused legal cases: temporal layer count behavior, frame-size override, motion-vector scaling, single/unidirectional/bidirectional compound prediction combinations, `vkGetEncodedVideoSessionParametersKHR`.
- **Dependencies:**
  - `../framework/video_objects.h`
  - Same wrapper stack (`VideoConfig`, `VideoContext`, encode/rate-control helper builders)
  - AV1 capability fields/masks to select only supported valid paths
- **Integration role:**
  - Counterbalance to negative AV1 tests; prevents over-validation regressions by asserting acceptance of valid AV1 usage patterns under capability constraints.
- **Risks:**
  - Mostly “no error expected” assertions; limited explicit output verification beyond successful recording/submission.
  - Hardware/capability filtering may skip many scenarios, weakening continuous coverage.
  - If helpers auto-normalize state, tests may pass without exercising raw API edge behavior.
- **Study notes:**
  - Use this file as the “known-good” reference when debugging failures in `video_encode_av1.cpp`.
  - The prediction-mode tests are useful templates for constructing compliant reference-name slot mappings.
  - `Basic` gives the best end-to-end sequence for AV1 encode state transitions in this test framework.

