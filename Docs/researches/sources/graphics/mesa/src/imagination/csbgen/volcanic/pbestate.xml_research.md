# Research: sources/graphics/mesa/src/imagination/csbgen/volcanic/pbestate.xml

Source group: `group-021431-93573daeb046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/cdm.xml`
- **Purpose:** Defines CDM (compute data master/control stream) packet layouts for Volcanic, especially compute kernel launch blocks and stream chaining/termination blocks.
- **Important symbols/config:**
  - `GUARD_SIZE_DEFAULT=64`.
  - Enums: `BLOCK_TYPE` (`COMPUTE_KERNEL`, `STREAM_LINK`, `STREAM_TERMINATE`), `USC_TARGET`, `SD_TYPE`.
  - `KERNEL0..KERNEL13` describe kernel dispatch metadata (USC/PDS sizes, data/code addresses, workgroup dimensions, indirect dispatch address split MSB/LSB, max instances, local size).
  - `STREAM_LINK0/1` carry next stream address; `STREAM_TERMINATE` marks end.
- **Dependencies:** Consumed by `csbgen` pipeline to generate packed headers; relies on shared field types (`bool`, `uint`, `address`) and bitfield semantics (`shift`, inclusive bit ranges).
- **Integration role:** Hardware-facing ABI for compute command stream emission in the Imagination Vulkan/driver path; generated accessors/macros must match firmware/RTL expectations exactly.
- **Risks:**
  - Address split fields (`*_addrmsb`/`*_addrlsb`) and shifts are easy to misuse.
  - Several empty words (`KERNEL10..13`) may be reserved; accidental reuse without spec update risks incompatibility.
  - `indirect_present` gating indirect fields is implicit; software must enforce coherence.
- **Study notes:** Trace where generated `cdm.h` is consumed in command buffer build paths; verify how word count and reserved words are handled for fixed-size kernel records.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/ipf.xml`
- **Purpose:** Defines IPF control stream and primitive/ISP vertex/compression packet formats for tile-based primitive processing.
- **Important symbols/config:**
  - Constants: `TILE_SIZE_PIXELS=32`, `CONTROL_STREAM_SIZE_DWORDS=32`, `ISP_VERTEX_XY_BIAS_VALUE=4096`.
  - Enums: `COMPRESSION_FORMAT`, `CS_MASK_FMT`, `CS_TYPE`.
  - Control structs: `CONTROL_STREAM`, `PRIMITIVE_FORMAT`, `PRIMITIVE_BASE`.
  - Compression/vertex structs: `COMPRESSION_SIZE_WORD`, `ISP_COMPRESSION_WORD_0/1`, `INDEX_DATA`, `ISP_VERTEX_XY`, `ISP_VERTEX_WORD_0..4`.
  - Embedded per-field defines (`SHIFT`) indicate multiword stitched coordinates.
- **Dependencies:** Generated headers are expected by front-end primitive/control-stream emitters; compression formats likely correspond to ISP/TSP micro-architecture contracts.
- **Integration role:** Encodes primitive lists and compressed vertex representations consumed by raster/ISP pipeline stages.
- **Risks:**
  - Dense bit packing across multiple words raises endian/packing bugs.
  - `cs_link` uses shifted address semantics (`shift=7`), distinct from other blocks.
  - Vertex coordinate packing spans fields/words with extra shifts, prone to off-by-bit errors.
- **Study notes:** Compare generated macros against existing packet emission code to confirm coordinate reconstruction and compression table sizing logic.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/lls.xml`
- **Purpose:** Provides fixed buffer size/alignment constants for low-level state/context resources.
- **Important symbols/config:**
  - `CDM_CONTEXT_RESUME_BUFFER_SIZE=72`, alignment `32`.
  - `TA_STATE_BUFFER_SIZE=468`, alignment `32`.
  - `USC_SHARED_REGS_BUFFER_SIZE=16384`, alignment `32`.
- **Dependencies:** No structs/enums; only constant emission via generated header.
- **Integration role:** Centralized source of ABI-stable allocation requirements for context resume/TA/USC shared-regs buffers.
- **Risks:**
  - Any mismatch between allocator usage and these constants can cause GPU faults or state corruption.
  - Size/alignment changes require coordinated updates across users and possibly firmware assumptions.
- **Study notes:** Find all allocations keyed by these constants and confirm they do not hardcode duplicate values.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/meson.build`
- **Purpose:** Build wiring that transforms Volcanic XML specs into C headers.
- **Important symbols/config:**
  - `pvr_xml_files` list: `cdm.xml`, `ipf.xml`, `lls.xml`, `pbestate.xml`, `pds.xml`, `texstate.xml`.
  - For each XML: custom target runs `../gen_pack_header.py` and captures output into `<name>.h`.
- **Dependencies:** Meson, `prog_python`, and generator script `gen_pack_header.py`.
- **Integration role:** Single source of truth for codegen inputs; determines which packet/state schemas become compile-time headers.
- **Risks:**
  - Missing XML in this list means no header generation and silent feature gaps.
  - Generator behavior changes affect all outputs; broad blast radius.
- **Study notes:** Inspect build graph to see where `pvr_xml_pack` is consumed and whether regeneration is correctly dependency-tracked.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/pbestate.xml`
- **Purpose:** Defines PBESTATE format enums and base state word for pixel backend/output packing.
- **Important symbols/config:**
  - Large `PACKMODE` enum covering integer/float/channel-packed, depth-stencil, XR-bias formats.
  - `SOURCE_FORMAT` and `SOURCE_POS` enums describe source interpretation/placement.
  - `STATE_WORD0` with `address_low` (`shift=2`) for state/data address.
- **Dependencies:** Generated header likely used by render target/export setup paths that configure PBE state.
- **Integration role:** Encodes hardware surface/output format selection and state base addressing.
- **Risks:**
  - Enum value mismatch with hardware format table would cause incorrect render output interpretation.
  - Only one struct present here suggests partial schema; consumers may rely on additional words defined elsewhere or not yet modeled.
- **Study notes:** Cross-check `PACKMODE` mapping against format translation code to ensure no gaps for supported Vulkan formats.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/pds.xml`
- **Purpose:** Defines selected PDS instruction output field layouts (data out/interpolator out).
- **Important symbols/config:**
  - Enums: `DOUTI_SHADEMODEL`, `DOUTI_SIZE`, `DOUTU_SAMPLE_RATE` (declared; no struct here currently uses it).
  - Structs: `DOUT_FIELDS_DOUTD_SRC0`, `DOUT_FIELDS_DOUTD_SRC1`, `DOUT_FIELDS_DOUTI_SRC`.
  - Key fields include base addresses, destination, burst size, interpolation flags, perspective/f16/f32 offsets.
- **Dependencies:** Header used by PDS program assembler/emitter logic.
- **Integration role:** Bitfield contract for packing PDS DOUT instructions sent to later pipeline stages.
- **Risks:**
  - Mixed 64-bit (`start 48..60`, `sbase 0..47`) and 32-bit field assumptions can break if host-side types are wrong.
  - Typo-like enum member `GOURUAD` indicates potential naming drift; code should avoid string-based assumptions.
- **Study notes:** Verify emitted instruction packers handle exact width/sign and that unused enum (`DOUTU_SAMPLE_RATE`) is intentionally future-facing.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/volcanic/texstate.xml`
- **Purpose:** Defines texture image/sampler state packet formats and extensive texture format enum for Volcanic.
- **Important symbols/config:**
  - Enums for addressing/filtering/comparison/aniso/lod clamp/bias and very large `FORMAT` table (uncompressed, packed YUV, ASTC, BC/ETC/EAC, etc.).
  - Swizzle/type/gamma enums: `SWIZ`, `TEXTYPE`, `TWOCOMP_GAMMA`.
  - Structs: `IMAGE_WORD0/1/2`, `STRIDE_IMAGE_WORD1`, `SAMPLER_WORD0`.
  - 64-bit-ish two-word layouts (`length="2"`) with high-bit control flags (`alpha_msb`, `mipmaps_present`).
- **Dependencies:** Used by sampler/image descriptor construction in texture state upload code; must align with hardware sampler unit expectations.
- **Integration role:** Core schema for texture resource descriptors and sampler behavior across graphics/compute.
- **Risks:**
  - Massive `FORMAT` enum is a high-maintenance hotspot; omissions/reserved gaps (`comments like 84..85`) can desync software-hardware mappings.
  - `STRIDE` texture type and alternate word layout (`STRIDE_IMAGE_WORD1`) require caller choosing the correct struct variant.
  - Fixed-point semantic enums (`CLAMP`, `DADJUST`) embed encoding assumptions that are easy to misinterpret.
- **Study notes:** Audit format translation tables to ensure every exposed API format maps to a valid `FORMAT` value and legal `TEXTYPE`; verify descriptor writer uses the correct image-word variant for buffer/stride cases.

