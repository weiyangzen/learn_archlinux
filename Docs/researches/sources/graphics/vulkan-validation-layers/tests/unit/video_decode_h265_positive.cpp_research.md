# Research: sources/graphics/vulkan-validation-layers/tests/unit/video_decode_h265_positive.cpp

Source group: `group-022166-17adb226ee67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode.cpp`

- **Purpose**: Core negative decode validation suite across codec-agnostic Vulkan video decode rules (session creation, DPB/resource binding, layouts, buffer bounds/alignment, protected memory, query behavior, inline-query maintenance1 paths).
- **Important symbols/configuration**: `NegativeVideoDecode`, `VideoConfig`, `VideoContext`, `VideoDecodeInfo`, `m_errorMonitor`; frequent config shaping via `maxDpbSlots`, `maxActiveReferencePictures`, `SupportsDecodeOutputDistinct/Coincide`, protected content toggles, and inline-query session flag `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`.
- **Dependencies**: `../framework/video_objects.h`, Vulkan video decode KHR APIs, query pool/result-status support checks, maintenance1 extension/feature, protected memory feature.
- **Integration role**: Acts as broad baseline for VVL decode VUID coverage independent of codec-specific parsing rules; other codec files specialize on top.
- **Risks**: High coupling to spec VUID strings (brittle on spec churn), frequent `SetAllowedFailureMsg` can mask primary failure ordering changes, and stateful DPB tests depend on precise command submission/reset sequencing.
- **Study notes**: Useful map of decode invariants: slot activation lifecycle, layout constraints (`DECODE_DST` vs `DECODE_DPB`), reference/resource identity rules, and query lifecycle semantics (availability/reset/out-of-bounds/profile matching).

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_av1.cpp`

- **Purpose**: Negative AV1-specific decode validation (profile/capability chains, AV1 session-params policy, AV1 picture-info correctness, film grain constraints, inline-session-params requirements with maintenance2).
- **Important symbols/configuration**: `NegativeVideoDecodeAV1`; AV1 structs `VkVideoDecodeAV1PictureInfoKHR`, `StdVideoDecodeAV1PictureInfo`, `VkVideoDecodeAV1SessionParametersCreateInfoKHR`; checks around `referenceNameSlotIndices`, tile offsets/sizes, `frameHeaderOffset`, film grain bit.
- **Dependencies**: AV1 decode profile helpers (`GetConfigDecodeAV1*`), maintenance2 extension/feature for inline session params behavior.
- **Integration role**: Codec-layer enforcement for AV1 decode semantic rules beyond generic decode checks.
- **Risks**: AV1 field-level validation is dense (offset/range/index interactions), so maintenance burden is high when AV1 decode spec language evolves.
- **Study notes**: Clear separation between “generic decode object validity” and “AV1 payload validity”; good reference for how AV1 reference-name indices must map to actual reference slots.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_av1_positive.cpp`

- **Purpose**: Positive AV1 decode flow coverage for framework sanity and no-false-positive checks.
- **Important symbols/configuration**: `PositiveVideoDecodeAV1`; multi-step DPB workflows (`DecodeReferenceFrame`, `DecodeFrame`, slot invalidation/rebinding), inline session params with maintenance2, film grain distinct/coincide behavior.
- **Dependencies**: AV1 decode profile support, maintenance2 for inline params scenario.
- **Integration role**: Ensures AV1 negative checks are not over-strict by validating representative legal command sequences.
- **Risks**: Positive tests may be sensitive to driver capability permutations (distinct/coincide support branches).
- **Study notes**: Good template for minimal “known-good” AV1 decode sequencing and feature-gated path construction.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_h264.cpp`

- **Purpose**: Negative H.264 decode coverage including parameter-set creation/update semantics, interlaced-specific rules, inline-params validation, and H.264 picture-info correctness.
- **Important symbols/configuration**: `NegativeVideoDecodeH264`; heavy use of `VkVideoDecodeH264SessionParameters*` create/update chains and `StdVideoH264*` SPS/PPS payloads; interlaced helpers (`DecodeTopField`, `AddReferenceBothFields`, etc.).
- **Dependencies**: H.264 decode/interlaced config providers, maintenance2 for inline session params, Vulkan session-parameters APIs.
- **Integration role**: Main H.264 spec conformance guardrail, especially around SPS/PPS key uniqueness/capacity and field/frame behavior.
- **Risks**: Complex mutable vectors of SPS/PPS IDs increase accidental-test-bug risk; interlaced invalidation scenarios are state-heavy and fragile to helper behavior changes.
- **Study notes**: Most valuable for understanding H.264-specific DPB field semantics and parameter DB lifecycle (create template + update constraints).

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_h264_positive.cpp`

- **Purpose**: Positive H.264 decode scenarios for progressive and interlaced flows, including partial invalidation behavior and maintenance2 inline params success case.
- **Important symbols/configuration**: `PositiveVideoDecodeH264`; DPB slot orchestration in two-pass submissions; interlaced reference combinations (top/bottom/frame) in legal patterns.
- **Dependencies**: H.264 decode (and interlaced profile variants), maintenance2 for inline mode.
- **Integration role**: Confirms accepted H.264 decode patterns remain valid while negative tests tighten constraints.
- **Risks**: Interlaced positive paths rely on nuanced DPB state transitions; regressions may appear as flaky capability-dependent failures.
- **Study notes**: Good canonical examples for valid interlaced reference usage and partial slot invalidation without full DPB teardown.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_h265.cpp`

- **Purpose**: Negative H.265 decode validation for codec info chaining, VPS/SPS/PPS session-params constraints, decode picture-info correctness, and inline-params mismatch cases.
- **Important symbols/configuration**: `NegativeVideoDecodeH265`; `VkVideoDecodeH265SessionParameters*`, `StdVideoH265*` vectors for VPS/SPS/PPS keys/capacity, `VkVideoDecodeH265PictureInfoKHR` plus slice-segment offsets.
- **Dependencies**: H.265 decode profile helpers, maintenance2 for inline params.
- **Integration role**: H.265 counterpart to H.264 tests, ensuring validator enforces hierarchical parameter dependencies and ID constraints.
- **Risks**: Multi-level ID relationships (VPS->SPS->PPS) make update-conflict tests easy to mis-specify when helpers change defaults.
- **Study notes**: Strong reference for how H.265 parameter-store limits and key-collision rules are expected to be validated in create/update paths.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_h265_positive.cpp`

- **Purpose**: Positive H.265 decode smoke coverage and inline-session-params success path with maintenance2.
- **Important symbols/configuration**: `PositiveVideoDecodeH265`; same two-pass DPB workflow pattern as AV1/VP9 positives; inline params with generated `StdVideoH265*` sets.
- **Dependencies**: H.265 decode support, maintenance2 for session-params-inline flow.
- **Integration role**: Ensures H.265 validator path accepts expected legal command streams.
- **Risks**: Similar capability sensitivity as other positive decode tests (reference counts/DPB support constraints).
- **Study notes**: Use as baseline “known-good” HEVC decode script for debugging regressions introduced by negative-rule additions.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_positive.cpp`

- **Purpose**: Generic positive decode checks for profile-independent resources (maintenance1) and unified-image-layout decode behavior.
- **Important symbols/configuration**: `PositiveVideoDecode`; `EnableProfileIndependentResources()`, extension/feature gates for `VK_KHR_video_maintenance1` and `VK_KHR_unified_image_layouts`.
- **Dependencies**: Generic decode configs with references/DPB, maintenance1 and unified layout feature flags.
- **Integration role**: Cross-codec positive coverage of newer cross-cutting video extensions.
- **Risks**: Snippet appears partial/truncated at end; visible `m_errorMonitor->VerifyFound()` in a positive layout branch merits checking full file context for intended expectation wiring.
- **Study notes**: Key file for extension-era behavior that is not codec-specific (resource profile independence + unified layouts).

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_vp9.cpp`

- **Purpose**: Negative VP9 decode validation, including feature-disable gating, capability-chain correctness, unsupported session-parameters creation, and VP9 picture-info/reference-index checks.
- **Important symbols/configuration**: `NegativeVideoDecodeVP9`; forced feature-off tests via `ForceDisableFeature(videoDecodeVP9)`, VP9-specific struct `VkVideoDecodeVP9PictureInfoKHR`, header/tile offsets, `referenceNameSlotIndices`.
- **Dependencies**: VP9 decode profile helpers, queue result-status query capability checks for query pool case.
- **Integration role**: Covers VP9 enablement and codec-specific decode metadata validation; complements generic decode file.
- **Risks**: Comments/messages include a few “encode support” strings in decode tests (likely copy/paste), which can confuse failure triage logs.
- **Study notes**: Useful for understanding VP9’s lighter parameter model (no session params) and strict offset/index validation expectations.

---

## `sources/graphics/vulkan-validation-layers/tests/unit/video_decode_vp9_positive.cpp`

- **Purpose**: Positive VP9 decode baseline workflow.
- **Important symbols/configuration**: `PositiveVideoDecodeVP9`; standard two-submit DPB lifecycle pattern with references, reset/invalidate, and decode frame/reference mixes.
- **Dependencies**: VP9 decode with sufficient DPB/reference capabilities.
- **Integration role**: Ensures VP9 legal flows pass and guards against regressions from VP9-specific negative checks.
- **Risks**: Minimal scope (single “Basic” case) may leave edge valid patterns under-covered compared with H.264/H.265.
- **Study notes**: Good starting script when reproducing VP9 validation behavior before drilling into negative tests.

