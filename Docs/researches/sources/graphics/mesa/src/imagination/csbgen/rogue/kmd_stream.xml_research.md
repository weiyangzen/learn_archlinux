# Research: sources/graphics/mesa/src/imagination/csbgen/rogue/kmd_stream.xml

Source group: `group-021430-7c7eadce77fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/cdm.xml`
- **Purpose:** Defines CDM (compute data master) control-stream packet words for Rogue compute dispatch (`KERNEL*`, `STREAM_LINK*`, `STREAM_TERMINATE`).
- **Important symbols/config:** `BLOCK_TYPE`, `USC_TARGET`, `SD_TYPE`; size unit defines (`UNIT_SIZE` on PDS/USC fields); `GUARD_SIZE_DEFAULT`.
- **Dependencies:** Consumed by `csbgen` codegen; semantic coupling to CDM register/state structs in `cr.xml` and command wiring in `kmd_stream.xml`.
- **Integration role:** Driver builds compute control streams from these bitfield layouts; block type defaults reduce caller errors.
- **Risks:** Address split/shift fields are easy to mispack (`*_addrmsb`/`*_addrlsb`); optional fields controlled by `*_present` flags can desync payload vs parser expectations.
- **Study notes:** Track required word order for `KERNEL0..11`; verify unit conversions (16/64-byte quanta) before emitting sizes.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/cr.xml`
- **Purpose:** Large central register schema for Rogue CR space across CDM/VDM/ISP/PDS/TPU/PBE/USC/FB paths.
- **Important symbols/config:** Many enums (`MEMLAYOUT`, `ZLS_FORMAT_TYPE`, `PIPE_NUM`, etc.), feature-conditional fields (`ROGUEXE`, `TFBC`, `MAX_MULTISAMPLE`, `NUM_TA`), and address-bearing structs.
- **Dependencies:** Heavily depends on device-feature macros evaluated by codegen/runtime; reused by stream definitions in `kmd_stream.xml` and state definitions in other XMLs.
- **Integration role:** Canonical source for register bit packing/unpacking used by generated headers and command construction.
- **Risks:** Multiple `FIXME` notes indicate partial/inexact modeling (multi-address limitations, conditional-struct gaps, offset-vs-address ambiguity); potential incorrect fields on unsupported hardware variants.
- **Study notes:** Treat this as authoritative but not complete; audit every `FIXME` path when debugging hardware-specific failures.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/ipf.xml`
- **Purpose:** Defines IPF (internal parameter format) control-stream and primitive payload encodings, including SIPF/SIPF2 variants.
- **Important symbols/config:** `CS_TYPE`, `CS_CTRL_TYPE_SIPF2`, `CS_MASK_FMT`, compression-format enums, primitive header/base structs, extensive tile mask bit layouts.
- **Dependencies:** Variant behavior depends on SIMPLE_INTERNAL_PARAMETER_FORMAT feature families; tied to ISP/primitive pipeline behavior from `cr.xml`.
- **Integration role:** Used to encode parameter-buffer/control-stream data consumed by tiling/primitive front-end logic.
- **Risks:** Many variant-specific `FIXME` notes and duplicate-variant structs increase chance of selecting wrong encoding path; 24-bit/word-size mismatch comment on `ISP_VERTEX_XY`.
- **Study notes:** Build a matrix of SIPF vs SIPF2 structs before touching emitter logic; verify `shift` semantics on link/base addresses.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/kmd_stream.xml`
- **Purpose:** Defines kernel-mode command stream packet layouts (`CMD_COMPUTE/FRAG/GEOM/TRANSFER` + static context payloads).
- **Important symbols/config:** Stream-level `length`, feature-gated fields (`feature="PVR_FEATURE_*"`), ext headers (`EXTHDR_*`), workaround extensions (`BRN47217`, `BRN49927`).
- **Dependencies:** Based on firmware interface header (`pvr_rogue_fwif_stream.h` per comment); references register/state words defined in other Rogue XML files.
- **Integration role:** Bridge between driver command submission structures and generated packers; controls exact serialized stream ABI.
- **Risks:** Declared stream `length` must stay consistent with optional fields and bit sizes; comments indicate current bit-granularity technical debt; feature mismatch can break stream parsing.
- **Study notes:** Validate length accounting per feature set/device; keep BRN extension handling synchronized with exthdr flags.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/lls.xml`
- **Purpose:** Small constants file defining buffer sizes/alignments for low-level state/context storage.
- **Important symbols/config:** `*_BUFFER_SIZE` and `*_BUFFER_ALIGNMENT` for CDM resume, PDS persistent temps, TA state, USC shared regs, VDM resume.
- **Dependencies:** Used by allocator/setup code and any generated constants headers.
- **Integration role:** Encodes ABI-like memory contract for context-save/restore buffers.
- **Risks:** Wrong values cause memory corruption or misaligned hardware accesses; no structural redundancy here to catch errors.
- **Study notes:** Treat constants as hardware contract; cross-check all allocation call sites against these exact values.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/meson.build`
- **Purpose:** Build glue to generate per-XML pack headers.
- **Important symbols/config:** `pvr_xml_files` list; per-file `custom_target` invokes `../gen_pack_header.py` and emits `<name>.h`; appends to `pvr_xml_pack`.
- **Dependencies:** Requires Python tool `gen_pack_header.py` and all listed XMLs.
- **Integration role:** Single registration point controlling which Rogue schemas are compiled into generated headers.
- **Risks:** Missing file in `pvr_xml_files` silently drops generated API; ordering changes can affect deterministic build artifacts.
- **Study notes:** When adding a new XML schema, this list is mandatory to include it in build outputs.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/pbestate.xml`
- **Purpose:** PBE state-word encoding schema for MRT/render-target output configuration.
- **Important symbols/config:** Large `PACKMODE` enum, layout/compression/tfbc controls, `STATE_WORD*` and `REG_WORD*` structures with split address fields.
- **Dependencies:** Conceptually overlaps PBE-related fields in `cr.xml` (`PBE_WORD0_MRT0`); consumed by pack-header generation and fragment/transfer setup code.
- **Integration role:** Provides compact state packing for per-target output surfaces and format/stride/swizzle controls.
- **Risks:** Enum breadth (many formats, including sentinel `INVALID`) and dual lossy representations (`lossy` + `tfbc_lossy`) can cause incompatible combinations.
- **Study notes:** Verify per-hardware feature gating (`8_OUTPUT_REGISTERS`) and ensure address high/low reconstruction is consistent.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/pds.xml`
- **Purpose:** Encodes PDS instruction/source field formats (DMA/DOUT variants and interpolation metadata).
- **Important symbols/config:** Load cache modes (`CMODE_LD`, `SLC_MODE_LD`), destination enums, `WORDSIZE`, DOUTI/DOUTU/DDMAD field structs.
- **Dependencies:** Conditionals on feature macros like `PDS_DDMADT`, `SLC_MCU_CACHE_CONTROLS`; tied to shader/pipeline setup code.
- **Integration role:** Generates helpers for constructing low-level PDS instruction words used by graphics/compute kickoff programs.
- **Risks:** Bit-dense encodings with repeat/size/offset fields are error-prone; feature-guarded fields can shift layout expectations.
- **Study notes:** Confirm whether `a0` units differ across structs (`UNIT_SIZE` in some paths); keep instruction-specific packing paths separate.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/ppp.xml`
- **Purpose:** TA/PPP state update packet definitions (ISP/clip/varying/output selection/state headers).
- **Important symbols/config:** `STATE_HEADER` presence bits drive optional payload words; enums for cull/compare/stencil/object/pass/clip modes.
- **Dependencies:** Consumed alongside VDM control stream (`vdm.xml`) and ISP behavior in `cr.xml`.
- **Integration role:** Defines geometry front-end state programming blocks that are emitted into PPP state streams.
- **Risks:** Presence-bit protocol (`pres_*`) can cause parser desync if payload emission order mismatches header bits; TODO notes indicate conditional-model limitations.
- **Study notes:** Treat `STATE_HEADER` as schema for dynamic packet shape; verify viewport and region-clip bounds (`REGION_CLIP_MAX`).

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/texstate.xml`
- **Purpose:** Texture image/sampler state encoding for TPU (formats, swizzles, addressing, filtering, compression, YUV planes).
- **Important symbols/config:** Very large `FORMAT`/`FORMAT_COMPRESSED`; `IMAGE_WORD*`, `STRIDE_IMAGE_WORD1`, `YUV_IMAGE_WORD1`, `SAMPLER_WORD*`; feature-dependent compression fields (`TPU_IMAGE_STATE_V2`, `TFBC`).
- **Dependencies:** Requires feature macro resolution and address packing conventions; used by texture descriptor emission code.
- **Integration role:** Canonical schema for GPU texture descriptors and sampler descriptors.
- **Risks:** Overlapping fields for compressed/uncompressed format paths, multiple plane address splitting (`texaddr_plane2_lo/hi`, plane3), and v1/v2 hardware divergence.
- **Study notes:** Validate descriptor path by texture type (`TEXTYPE`) and format family; keep YUV and regular image encoders distinct.

## FILE: `sources/graphics/mesa/src/imagination/csbgen/rogue/vdm.xml`
- **Purpose:** VDM control-stream packet schema for draw/state/control/link/index operations.
- **Important symbols/config:** `BLOCK_TYPE` drives packet decoding; structs for `PPP_STATE*`, `PDS_STATE*`, `VDM_STATE*`, `INDEX_LIST*`, stream link/return/terminate.
- **Dependencies:** Interacts with PPP/PDS schemas and hardware features (`VDM_DEGENERATE_CULLING`); consumed by geometry command assembly and context streams.
- **Integration role:** Primary grammar for geometry submission control streams, including indexed/indirect draw metadata.
- **Risks:** Many `*_present` flags create variable packet shapes; incorrect index-size/topology pairing or indirect-address packing can produce hard-to-debug GPU faults.
- **Study notes:** Document exact block sequencing rules in callers; verify all `UNIT_SIZE` conversions for VS/PDS resource sizes.

