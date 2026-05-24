## `sources/graphics/mesa/src/vulkan/registry/vk.xml` (chunk `bb8768a0eab1-00013-of-00013`)

### Purpose
This chunk is a large declarative ruleset near the end of Vulkan registry data. It defines:
1. Additional `VkFormat` entries (compressed, YCbCr multi-plane, packed/bit-extended, vendor formats).
2. SPIR-V extension and capability allowlists with Vulkan version/feature/extension gating.
3. Machine-readable synchronization taxonomy (`syncstage`, `syncaccess`, `syncpipeline`).
4. Vulkan video codec/profile/capability/format metadata for decode/encode pipelines.

### Important symbols/configuration
- **Format metadata (`<format>`)**
  - Key attributes: `blockSize`, `texelsPerBlock`, `blockExtent`, `compressed`, `chroma`, `packed`, `planeIndex`.
  - Notable families: ASTC LDR/HDR (2D + 3D block variants), PVRTC, YCbCr 420/422/444 multi-plane formats, ARM packed formats (`R10X6*`, `R12X4*`, `R14X2*`, bool/float8/bfloat16 encodings).
  - Multi-plane definitions link per-plane compatibility via `<plane ... compatible="VK_FORMAT_*">`.
- **SPIR-V extension gating (`<spirvextensions>`)**
  - Each `spirvextension` maps to one or more Vulkan enablers: core version and/or extension.
  - Includes core/KHR plus many vendor namespaces (NV, EXT, ARM, QCOM, HUAWEI, VALVE, etc.).
- **SPIR-V capability gating (`<spirvcapabilities>`)**
  - Fine-grained enables against feature structs (`struct` + `feature`), properties (`property` + `member` + `value`), versions, or extensions.
  - Captures aliasing/back-compat paths (e.g., Vulkan 1.2+ feature structs vs extension feature structs).
- **Synchronization model (`<sync>`)**
  - `syncstage`: stage -> supported queues + optional aliases/equivalences.
  - `syncaccess`: access -> legal stages + equivalence groups.
  - `syncpipeline`: canonical stage orderings for graphics/compute/transfer/ray/video/etc., with extension-dependent pipelines.
- **Video codec schema (`<videocodecs>`)**
  - Base codec classes (`Decode`, `Encode`) extended by concrete codecs (H.264/H.265/VP9/AV1).
  - Profiles and optional capability-gated format variants (e.g., quantization delta/emphasis maps).

### Dependencies
- Depends heavily on Vulkan core version progression (`VK_VERSION_1_0`..`1_4`), extension names, and feature/property struct names.
- Cross-links between sections:
  - Format names reused as compatible plane formats.
  - SPIR-V capability/extension names tied to Vulkan feature bits.
  - Sync enums aligned with pipeline stage/access enums.
  - Video codec entries depend on `VkVideo*` capability/profile structs and codec operation enums.

### Integration role
- Acts as **single-source registry data** consumed by generators/validators/docs in Mesa/Vulkan tooling.
- Drives correctness of:
  - format support tables and image-plane rules,
  - shader capability validation and feature negotiation,
  - synchronization validation logic,
  - video queue/profile capability negotiation paths.

### Risks
- **High maintenance coupling:** many repeated stage/access lists and feature gates; updates can drift.
- **Version/extension dual-path complexity:** core promotion + extension fallback paths are easy to mis-specify.
- **Vendor expansion pressure:** rapid growth of vendor-specific entries increases chance of stale aliases/gates.
- **Known duplication concern is explicit:** inline TODO comment suggests current sync representation is duplication-prone.

### Study notes
- Read this as schema-driven policy, not executable logic.
- For any Vulkan enum/feature issue, trace in this order:
  1. exact symbol in `spirvextensions`/`spirvcapabilities` or `sync*`,
  2. enabling condition (`version`, `extension`, `struct.feature`, `property.member`),
  3. alias/equivalent paths.
- For YCbCr formats, pay attention to `planeIndex`, `widthDivisor`/`heightDivisor`, and compatible per-plane formats; that is where most interpretation mistakes happen.
