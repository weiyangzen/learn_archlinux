# Research: sources/graphics/vulkan-validation-layers/tests/framework/video_objects.h

Source group: `group-022102-3c9b215129b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/tests/framework/video_objects.h`

**Purpose**
- Central test helper layer for Vulkan video validation tests.
- Encapsulates video profile/capability discovery, resource creation, encode/decode command payload construction, and reusable test fixtures.
- Reduces repetitive low-level Vulkan `pNext`/std-parameter wiring across negative/positive layer tests.

**Important symbols and configuration**
- `VideoConfig`: core mutable descriptor of one codec/profile configuration.
- Stores `VkVideoProfileInfoKHR`, capabilities chain, session/session-params create infos, selected picture/DPB/quant-map formats.
- Provides codec-specific helpers for limits and defaults (`MaxPartitionCount`, QP/QIndex clamps, intra-refresh mode, AV1 prediction mode).
- Creates baseline std headers/params for H264/H265/AV1 and updates them when coded extent changes.
- `BitstreamBuffer`, `VideoPictureResource`, `VideoDecodeOutput`, `VideoEncodeInput`, `VideoDPB`, `VideoEncodeQuantizationMap`: RAII wrappers for buffers/images/views/memory plus prebuilt sync2 barriers.
- `VideoOpParams<T>`: generic builder base for command structs with safe `pNext` chaining utilities (`ChainInfo`, `ChainEntireChain`).
- `VideoEncodeRateControlLayerInfo`, `VideoEncodeRateControlInfo`: rate-control builders with codec-specific chained structs and copy-safe pointer rebind logic.
- `VideoBeginCodingInfo`, `VideoCodingControlInfo`, `VideoEndCodingInfo`: wrappers for begin/control/end coding command info.
- `VideoDecodeInfo`, `VideoEncodeInfo`: large stateful builders for per-frame decode/encode info, references, codec std structs, inline query, inline params, quantization map, intra-refresh.
- `VideoContext`: orchestrates queue/cmd/session/session-params/resources/query pools and helper constructors (`Begin/Control/End`, `Decode*`, `Encode*`).
- `VideoEncodeRateControlTestUtils`: reusable assertion harness for rate-control VUID testing.
- `VkVideoLayerTest` (+ sync/best-practices derivations): test fixture that enables required extensions/features, enumerates queue families, and constructs many `VideoConfig` variants by codec/profile/chroma/bit-depth.

**Dependencies**
- Internal test infra: `layer_validation_tests.h`, `vkt::Device/Queue/CommandBuffer`, `VkLayerTest`, monitor/assert macros.
- Vulkan utility wrappers: `vku::safe_*`, `vku::InitStruct*`, `FindStructInPNextChain`, `FindLastStructInPNextChain`.
- Vulkan video/std headers for H264/H265/AV1/VP9 decode+encode structures.
- Heavy reliance on sync2, video queue, and codec extension feature gates.

**Integration role**
- Acts as the shared foundation for many video validation tests in this repo.
- Converts device capabilities into executable test configs (`InitConfigs` family).
- Supplies consistent command structs and resources so individual tests focus on expected VUID behavior rather than setup complexity.
- Supports both normal and protected content paths and both decode/encode pipelines.

**Risks / fragility points**
- Extensive manual `pNext` chain and pointer rebinding; copy/assignment safety is carefully handled but easy to regress.
- Many `assert`-guarded assumptions (codec mode, non-null chain nodes, non-empty format vectors); behavior in release builds depends on upstream test flow correctness.
- Uses `log2` on bitmasks/enums to pick one mode/size; assumes non-zero and expected bit patterns.
- Raw `new` allocations during config initialization (caps/profile/session-param payload chains) are not visibly reclaimed here; acceptable for test lifetime but can complicate leak tooling.
- `DecodeCapsVP9()` returns `VkVideoDecodeAV1CapabilitiesKHR*` from `caps_.pNext`, which is suspicious against VP9 usage elsewhere and worth verification.
- Some helper methods mutate internal state with `const_cast` into session parameter payloads; correctness depends on object lifetime and structure ownership discipline.

**Study notes**
- Start by tracing `VkVideoLayerTest::Init()` → `InitConfigs()` to understand how valid/invalid configs are generated.
- Then follow `VideoContext` constructor + `CreateResources` to map runtime objects.
- For command submission semantics, study `VideoDecodeInfo`/`VideoEncodeInfo` constructors and `CopyData` methods (most pointer-sensitive logic lives there).
- For rate-control/intra-refresh validation coverage, focus on `VideoEncodeRateControlInfo`, `VideoBeginCodingInfo::ChainGopRemainingFramesIfNeeded`, and `VideoEncodeInfo::IntraRefresh`.

