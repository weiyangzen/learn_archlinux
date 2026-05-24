## `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (chunk `...00011-of-00011`)

### Purpose
This chunk is a machine-readable Vulkan registry segment defining:
- image/texel `format` metadata,
- SPIR-V extension/capability enable rules,
- synchronization stage/access/pipeline mapping (`sync`),
- video codec/profile/capability schema (`videocodecs`).

It serves as declarative source data for validation, code generation, and feature gating logic rather than executable runtime code.

### Important Symbols and Configuration
- `format` entries:
  - Per-format layout (`blockSize`, `texelsPerBlock`, `blockExtent`, `packed`, `compressed`, `chroma`).
  - Component typing (`numericFormat` like `UNORM`, `SRGB`, `SFLOAT`, `SINT`, `UFLOAT`).
  - Multi-planar mapping via `plane` and `compatible` base formats.
  - Includes scalar/vector formats, depth/stencil, BC/ETC2/EAC/ASTC/PVRTC compressed formats, YCbCr planar formats, and newer packed 10/12-bit families.
- `spirvextensions`:
  - Maps SPIR-V extension names to Vulkan core versions and/or Vulkan extensions (`<enable version=...>`, `<enable extension=...>`).
  - Includes vendor and KHR/EXT/NV/AMD/ARM/QCOM/HUAWEI/AMDX feature surface.
- `spirvcapabilities`:
  - Fine-grained capability gating through:
    - feature structs/members (`struct`, `feature`),
    - property bit requirements (`property`, `member`, `value`),
    - version/extension requirements (`requires`).
  - Encodes multiple enable paths for same capability (core vs extension fallback).
- `sync`:
  - `syncstage` defines stage aliases and queue support.
  - `syncequivalent` collapses umbrella bits into explicit stage/access sets.
  - `syncaccess` ties access masks to legal pipeline stages.
  - `syncpipeline` provides canonical stage orderings for graphics/mesh/compute/transfer/ray tracing/video/etc.
- `videocodecs`:
  - Base codec classes (`Decode`, `Encode`) with required capability structs and format usages.
  - Concrete profiles for H.264/H.265/AV1 decode+encode, including profile enums and optional map capabilities.

### Dependencies
- Depends on Vulkan naming and schema conventions (`VK_*` enums, `VkPhysicalDevice*` structs, `STD_VIDEO_*` constants).
- Interlinked internally:
  - `spirvcapabilities` references feature/property structs defined elsewhere in registry.
  - `syncaccess` relies on `syncstage` names.
  - video profiles depend on codec operation bits and profile structs.

### Integration Role
- Acts as authoritative metadata consumed by tooling (header/gen scripts, validators, docs emitters, likely Qt Vulkan integration data path).
- Enables consistent derivation of:
  - format support tables,
  - SPIR-V legality checks,
  - synchronization compatibility matrices,
  - video profile capability exposure.

### Risks
- Drift risk: new Vulkan extensions/features require synchronized updates across `spirvextensions`, `spirvcapabilities`, and `sync` maps.
- High duplication risk in `sync` stage lists (the embedded TODO in `VK_ACCESS_2_MEMORY_READ_BIT` notes this explicitly).
- Alias/equivalence mismatch risk (`alias`, `syncequivalent`) can produce subtle validation/tooling errors.
- Multi-planar format metadata is fragile; wrong `widthDivisor`/`heightDivisor` or `compatible` mapping can break YCbCr handling.
- Vendor-specific capability explosion increases maintenance burden and review complexity.

### Study Notes
- Read this as a declarative rule engine:
  - “what exists” (`format`/`syncstage`),
  - “when legal” (`enable`/`requires`),
  - “how related” (`alias`/`syncequivalent`/`extend`).
- For audits, cross-check in this order:
  - new SPIR-V ext -> `spirvextensions` + `spirvcapabilities`,
  - new pipeline/access bit -> `syncstage` + `syncaccess` + relevant `syncpipeline`,
  - new video feature -> base `Encode/Decode` capability + codec-specific profile/cap structs.
- This chunk is the file tail, so upstream definitions/types are outside scope here; treat unresolved symbols as externally defined in earlier registry sections.
