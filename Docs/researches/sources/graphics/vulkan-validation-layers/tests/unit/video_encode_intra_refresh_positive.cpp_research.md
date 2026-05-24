# Research: sources/graphics/vulkan-validation-layers/tests/unit/video_encode_intra_refresh_positive.cpp

Source group: `group-022168-485b3e297b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_h264.cpp`
- **Purpose:** Negative validation suite for H.264 encode paths; intentionally builds invalid API usage and checks exact VUID hits.
- **Important symbols/config:** `NegativeVideoEncodeH264`, `VideoConfig`, `VideoContext`, `VideoEncodeRateControlInfo`, `VideoEncodeRateControlTestUtils`, many `m_errorMonitor->SetDesiredError(...)` checks. Heavy use of `GetConfigs*` filters to find capability-specific profiles.
- **Dependencies:** `../framework/video_objects.h`, Vulkan video encode KHR structs/commands, GTest fixture `VkVideoLayerTest`, helper `vku::InitStruct`.
- **Integration role:** Acts as spec-conformance guardrail for validation layers across profile chains, session/session-params lifecycle, rate control semantics, slice rules, DPB/reference-list correctness, and encoded-params extraction.
- **Risks/fragility:** Capability-driven skips can leave coverage gaps on limited hardware; some tests allow alternate VUIDs (`SetAllowedFailureMsg`) so regressions in primary/secondary error ordering can cause flakiness.
- **Study notes:** Organized roughly by pipeline stage: profile/caps queries → session/session-params create/update → begin/control coding → per-frame encode semantics. Many pairs have H.265 analogs with near-identical structure.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_h264_positive.cpp`
- **Purpose:** Positive H.264 encode smoke and regression tests to prove valid flows pass validation.
- **Important symbols/config:** `PositiveVideoEncodeH264`, `Basic`, `RateControlLayerCount`, `GetEncodedSessionParams`; explicit DPB/resource setup and multi-submit command-buffer sequence.
- **Dependencies:** Same framework helpers as negative tests (`VideoContext`, `VideoEncodeRateControlInfo`, `vkt::CommandBuffer`).
- **Integration role:** Baseline “known-good” coverage complementing negative VUID tests; confirms framework/resource choreography supports realistic H.264 encode operations.
- **Risks/fragility:** Hardware/profile variance may reduce exercised paths (via `GTEST_SKIP`), especially layer-count and rate-control combinations.
- **Study notes:** `Basic` is useful as reference recipe for correct layout transitions, begin/control/encode/end ordering, and DPB slot lifecycle across submissions.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_h265.cpp`
- **Purpose:** Negative validation suite for H.265 encode, parallel in scope to H.264 but with HEVC-specific constraints (VPS/SPS/PPS, tiles, slice segments, sub-layers).
- **Important symbols/config:** `NegativeVideoEncodeH265`; tests for profile chains, capability query chains, session-params capacity/uniqueness/conflicts, rate control, slice-segment limits, weight tables, reference typing, and invalid codec info.
- **Dependencies:** `video_objects.h` abstractions and Vulkan H.265 encode KHR structs/commands.
- **Integration role:** Extends validation-layer conformance coverage to HEVC-specific semantics and capability bits not present in H.264 (tiles, slice-segment behaviors).
- **Risks/fragility:** Similar to H.264: many capability filters/skips; multiple allowed VUIDs in some cases can mask strict ordering expectations.
- **Study notes:** Very close structural mirror of H.264 file; good candidate for cross-codec maintenance checks when spec/VUIDs change.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_h265_positive.cpp`
- **Purpose:** Positive HEVC encode coverage ensuring valid H.265 workflows pass.
- **Important symbols/config:** `PositiveVideoEncodeH265`, `Basic`, `RateControlLayerCount`, `GetEncodedSessionParams`; uses sub-layer count semantics in rate control.
- **Dependencies:** Same video test framework and Vulkan encode APIs.
- **Integration role:** Confirms end-to-end valid HEVC setup and encode command sequencing; complements negative HEVC VUID tests.
- **Risks/fragility:** Environment-dependent skips may hide regressions on platforms lacking richer HEVC capabilities.
- **Study notes:** `Basic` test is a practical template for legal HEVC DPB/reference usage and quality/rate-control control commands.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_intra_refresh.cpp`
- **Purpose:** Negative tests for `VK_KHR_video_encode_intra_refresh` across generic encode plus codec-specific H.264/H.265/AV1 interactions.
- **Important symbols/config:** `NegativeVideoEncodeIntraRefresh`; feature gating via `AddRequiredExtensions`, `AddRequiredFeature`, `ForceDisableFeature`; checks intra-refresh mode support, duration/index rules, dirty-region semantics, partition-count coupling, refreshed-slice type constraints, and unsupported prediction modes.
- **Dependencies:** `video_objects.h`, generated flag helper `generated/enum_flag_bits.h`, Vulkan intra-refresh extension types/flags.
- **Integration role:** Bridges core encode validation with new intra-refresh feature rules, including cross-feature conflicts (slice-type capabilities, AV1 compound prediction).
- **Risks/fragility:** High combinatorial dependence on codec + capability bits + mode; tests frequently allow incidental codec VUIDs, which can obscure primary failure in noisy environments.
- **Study notes:** Good map of extension contract: session-create mode selection, per-frame flag/pNext requirements, and mode-specific partition/region invariants.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_intra_refresh_positive.cpp`
- **Purpose:** Positive intra-refresh coverage proving legal cycles/modes pass for generic encode plus H.264/H.265 special cases.
- **Important symbols/config:** `PositiveVideoEncodeIntraRefresh`, helper method `TestIntraRefreshCycle(...)`, mode-specific tests (`BLOCK_BASED`, `BLOCK_ROW_BASED`, `BLOCK_COLUMN_BASED`, `PER_PICTURE_PARTITION`), plus “different slice type allowed when refreshed partition is intra”.
- **Dependencies:** Shared `video_objects.h` framework; intra-refresh extension feature/flags.
- **Integration role:** Serves as canonical valid usage for intra-refresh sequencing with dirty-region propagation and partitioned encodes.
- **Risks/fragility:** Assumes compatible capability combos (partition independence, slice-segment-per-tile support); heavy skip behavior on constrained drivers.
- **Study notes:** `TestIntraRefreshCycle` encapsulates key lifecycle pattern: seed reference frame, iterate refresh indices, feed dirty regions for refreshed-reference usage.

### `sources/graphics/vulkan-validation-layers/tests/unit/video_encode_positive.cpp`
- **Purpose:** General positive encode tests not tied to one codec: profile-independent resources and valid rate-control virtual-buffer values.
- **Important symbols/config:** `PositiveVideoEncode`, tests `ProfileIndependentResources` and `RateControlVirtualBufferSize`; uses `videoMaintenance1` feature and `EnableProfileIndependentResources()`.
- **Dependencies:** `video_objects.h`, Vulkan maintenance/encode features.
- **Integration role:** Provides foundational positive coverage for cross-codec encode behaviors and recently added feature interactions.
- **Risks/fragility:** Limited scope; does not deeply stress codec-specific branches, so regressions can still pass here while failing codec suites.
- **Study notes:** Useful lightweight sanity checks and minimal examples for valid control-coding parameter ranges and maintenance1-dependent resource mode.

