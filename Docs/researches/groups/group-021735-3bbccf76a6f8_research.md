## [sources/graphics/mesa/src/panfrost/genxml/v9.xml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/panfrost/genxml/v9.xml)

**Purpose**
- Declarative hardware schema (`<panxml arch="9">`) for Mali/Panfrost v9 command stream packing.
- Defines bit-level enums/structs/aggregates for descriptors, shaders, textures, render targets, tiler state, and job payloads.
- Acts as a single source of truth for generated pack/unpack logic and validation metadata (sizes, alignments, defaults, modifiers).

**Important symbols/configuration**
- Descriptor model: `Descriptor Type`, `Descriptor Header`, and concrete descriptors (`Attribute`, `Buffer`, `Sampler`, `Texture`, `Shader Program`, `Depth/stencil`, plane variants).
- Execution model: `Job Header` + job aggregates (`Compute Job`, `Tiler Job`, `Fragment Job`, `Malloc Vertex Job`, `Write Value Job`, `Cache Flush Job`).
- Render pipeline blocks: `Framebuffer Parameters`, `Render Target` families (RGB/YUV/AFBC), `ZS CRC Extension`, `Draw`, `Primitive`, blend structures.
- Memory/layout controls: `Block Format`, `MSAA`, AFBC enums, address/stride fields, alignment requirements (`align="32/64/128"`), and value transforms (`minus(1)`, `log2`, `shr(...)`, `align(4096)`).
- Format universe is large and split by function (`Format`, `Clump Format`, `Color Format`, `Float Color Format`, depth/stencil formats), with explicit reserved gaps.

**Dependencies**
- Depends on the panxml schema conventions (`enum`, `struct`, `aggregate`, `field`, modifiers/defaults).
- Implicitly coupled to generator/packer code in Panfrost genxml tooling that interprets these definitions.
- Semantic coupling to GPU ISA/hardware contracts (field positions, overlapping unions, required flag combinations).

**Integration role**
- Sits at the boundary between Gallium/Panfrost state and binary GPU descriptors.
- Enables consistent encoding of CPU-side driver state into GPU-consumable command structures.
- Provides cross-feature cohesion: same file ties together texturing, blending, depth/stencil, tiler, and job scheduling primitives.

**Risks / sharp edges**
- Bitfield overlap is intentional in many places (stage-specific unions, variant target structs); wrong variant selection can silently corrupt packets.
- Many defaults and modifier transforms are nontrivial; off-by-one/log2/shift mistakes are easy.
- Reserved enum/value holes and “internal only” values increase forward-compat and misuse risk.
- Data-model nits worth auditing:
  - `AFBC YUV Render Target` has `defaut="false"` (typo) on `YUV Transform`.
  - `Warp limit` value name `One-height` likely typo-like naming and may propagate to generated identifiers/docs.

**Study notes**
- Read by subsystem: (1) descriptors, (2) framebuffer/RT/ZS, (3) jobs.
- Build a map of shared enums reused across structs (`MSAA`, `Block Format`, `Func`, `Pixel Format`) to track consistency constraints.
- For debugging, always verify `size`, `align`, and field start positions against expected packet dwords before chasing higher-level logic.
