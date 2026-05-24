## `sources/graphics/vulkan-headers/registry/vk.xml` (chunk `f61c74bee677-00013-of-00013`)

### Purpose
This chunk defines late-registry metadata that tools consume to generate/validate Vulkan API behavior for:
- image/texture formats (`<formats>`, tail portion),
- SPIR-V extension and capability gating (`<spirvextensions>`, `<spirvcapabilities>`),
- synchronization model mappings (`<sync>`),
- video codec/profile/capability schema (`<videocodecs>`).

### Important symbols and configuration
- `<format ...>` entries describe per-format layout details: `blockSize`, `texelsPerBlock`, `blockExtent`, `compressed`, `numericFormat`, `planeIndex`, `packed`, `chroma`, and plane compatibility (`<plane compatible="...">`).
- Notable format families here:
  - ASTC LDR/HDR (2D and 3D block variants, including `*_SFLOAT_BLOCK` and `*_EXT` 3D forms),
  - YCbCr multi-planar 420/422/444 formats across 8/10/12/14/16-bit variants,
  - PVRTC IMG formats (UNORM/SRGB),
  - ARM/NV/vendor-specific numeric encodings (`BOOL`, `SFIXED5`, float8/bfloat16-related).
- `<spirvextension>` maps SPIR-V extension names to Vulkan core versions and/or extension requirements.
- `<spirvcapability>` maps SPIR-V capabilities to exact enable conditions:
  - feature structs + feature bits,
  - property bits/values,
  - core version or extension prerequisites,
  - frequent dual-path enablement (core feature struct vs extension feature struct).
- `<sync>` provides machine-readable synchronization topology:
  - stage aliases and queue support (`<syncstage>`, `<syncsupport queues=...>`),
  - stage/access equivalences (`<syncequivalent>`),
  - access-to-stage legality (`<syncaccess>`),
  - prebuilt pipeline groupings (`<syncpipeline>` for graphics/compute/transfer/ray tracing/video/etc.).
- `<videocodecs>` declares codec families and inheritance model:
  - base `Decode` / `Encode`,
  - codec-specific extensions (H.264/H.265/VP9/AV1),
  - profile member enumerations and capability/property structures,
  - usage-specific image format roles (input/output/DPB/quantization/emphasis maps).

### Dependencies and gating
- Heavy reliance on Vulkan version gates (`VK_VERSION_1_1` ... `VK_VERSION_1_4`) plus vendor/KHR/EXT extension gates.
- SPIR-V capabilities depend on specific `VkPhysicalDevice*Features*` and `VkPhysicalDevice*Properties*` structs.
- Sync metadata depends on queue family capability bits and extension-defined pipeline stages/access bits.
- Video codec entries depend on codec operation flags and codec-specific profile/capability structs.

### Integration role
- Serves as canonical declarative source for header/validation/spec tooling.
- Enables consistent codegen for:
  - format tables and YCbCr plane compatibility logic,
  - shader capability validation against enabled features/extensions,
  - barrier/access-stage validation and synchronization assistant logic,
  - Vulkan video profile/capability discovery surfaces.

### Risks
- High churn area with many vendor extensions; stale mappings can silently break validation/codegen correctness.
- Duplication risk is explicit in-file (comment under `VK_ACCESS_2_MEMORY_READ_BIT` suggests missing shared lists); adding new stages requires many synchronized edits.
- Alias/equivalence complexity can cause mismatches between legacy and `_2` sync enums.
- Multi-planar format definitions are easy to miswire (plane divisors/compatible formats), with runtime incompatibility impact.

### Study notes
- Track this chunk as a “registry policy table,” not runtime code.
- For auditing:
  - verify extension/version gates against current spec release,
  - diff new stage/access additions across `syncstage`, `syncaccess`, and `syncpipeline`,
  - cross-check multi-planar format planes with compatible single/dual-plane formats.
- The transition from format definitions into SPIR-V/sync/video sections marks a shift from data layout metadata to feature-policy metadata.
