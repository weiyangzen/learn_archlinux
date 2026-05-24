# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc797tex.h

Source group: `group-021683-8a56230b5832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc797tex.h`

- **Purpose:** Auto-generated texture/sampler hardware layout header for class `c797`; defines bitfields and enums for multiple texture header encodings (`BLOCKLINEAR`, `BLOCKLINEAR_COLOR_KEY`, `ONE_D_BUFFER`, `PITCH`, `PITCH_COLOR_KEY`) plus sampler state words (`TEXSAMP0..7`).
- **Important symbols/configuration:**  
  `NVC797_TEXHEAD_*_COMPONENTS_SIZES_*` (format codes), `*_R/G/B/A_DATA_TYPE_*` (numeric type), `*_X/Y/Z/W_SOURCE_*` (swizzle), `*_ADDRESS_BITS*` (GPU address split), `*_HEADER_VERSION_*`, `*_TEXTURE_TYPE_*`, `*_GOBS_PER_BLOCK_*`, `*_WIDTH/HEIGHT/DEPTH_MINUS_ONE`, mip/aniso knobs, multisample modes, and color-key fields in `BLCK/PITCHCK`.
- **Dependencies:** Uses `MW(high:low)` bitfield macro heavily; assumes external bitfield packing helpers and command builder code. No functions or structs.
- **Integration role:** Low-level contract used by nouveau code that packs texture descriptors and sampler descriptors sent to NVIDIA hardware methods.
- **Risks:**  
  Wrong enum family (e.g., `BL` vs `PITCH`) will silently produce invalid descriptors; many reserved bits must remain zero; address/pitch fields are split across words and easy to mis-pack; repeated format lists across modes increase mismatch risk during maintenance.
- **Study notes:** Treat it as a descriptor schema: first identify header variant, then map format/type/swizzle/address/layout fields; verify alignment expectations (`BITS31TO9`, `BITS31TO5`, etc.) and normalize with shared packing utilities.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7b0.h`

- **Purpose:** Method/field definitions for class `NVC7B0_VIDEO_DECODER` (NVDEC-style engine command interface).
- **Important symbols/configuration:**  
  `SET_APPLICATION_ID` selects decode/parser/DRM modes (MPEG/VC1/H264/HEVC/VP9/AV1-related IDs); `EXECUTE`, `SEMAPHORE_*`, predication and fence registers control job launch/sync; large groups of `SET_*_OFFSET` methods define per-codec input/output/work buffers (H264/HEVC/VP9/AV1/pass1/PR/DHKE paths).
- **Dependencies:** Includes `nvtypes.h`; relies on external pushbuffer/method submission code to write these addresses/bitfields.
- **Integration role:** Primary register map for building decode command streams in nouveau/video stack; also central for firmware interaction and status/error reporting.
- **Risks:**  
  High chance of buffer wiring mistakes (many similarly named offsets); wrong `APPLICATION_ID`/`CODEC_TYPE` pairing can misroute firmware path; semaphore/predication misuse can deadlock queues; error codes are extensive and easy to under-handle.
- **Study notes:** Group methods by lifecycle: context/sync (`0x240..0x30c`), generic control (`0x400+`), codec-specific buffers (`0x500+`), crypto/DRM (`0xC00+`, `0xD00+`, `0xE00+`, `0xF00+`), then decode error code tables for diagnostics.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7b5.h`

- **Purpose:** Method/field map for `AMPERE_DMA_COPY_B` (`NVC7B5`) copy engine class.
- **Important symbols/configuration:**  
  `LAUNCH_DMA` is the key control word (transfer type, flush, semaphore mode, interrupt mode, src/dst layout, remap enable, phys/virt mode, reduction op/sign, VPR mode); address/pitch/line registers (`OFFSET_*`, `PITCH_*`, `LINE_*`) define copy geometry; remap pipeline uses `SET_REMAP_CONST_*` and `SET_REMAP_COMPONENTS`; blocklinear geometry via `SET_SRC/DST_BLOCK_SIZE`, dimensions, origins.
- **Dependencies:** Includes `nvtypes.h`; consumed by copy-engine submission code.
- **Integration role:** Backbone for GPU-side memory copies/blits, including pitch/blocklinear conversions and optional component remap/reduction semaphore signaling.
- **Risks:**  
  Bitfield overloading in `LAUNCH_DMA` is dense and error-prone; wrong memory-layout flags vs block-size settings corrupt data; physical-memory modes/peer IDs are sensitive to platform topology; semaphore reduction mode misuse can create sync bugs.
- **Study notes:** Decode workflows by mode: simple linear copy (`PITCH`), blocklinear copy (set block sizes + dimensions), remap copy (enable remap + component mapping), then sync/flush semantics via `LAUNCH_DMA`.

---

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc7b7.h`

- **Purpose:** Method/field definitions for class `NVC7B7_VIDEO_ENCODER` (NVENC-style engine interface).
- **Important symbols/configuration:**  
  `SET_APPLICATION_ID` selects encode app path (H264/VP8/H265/VP9/RC/OFS); `EXECUTE`/`SEMAPHORE_*`/predication/fence methods drive scheduling; large `SET_IN_*` / `SET_OUT_*` offset map wires reference frames, current frame planes, bitstream output, status, RC data, motion/coloc buffers, VP9 temporal/probability/filter buffers; `SET_CONTROL_PARAMS` toggles mode bits (ME-only, subframe mode, RC mode, encryption).
- **Dependencies:** Includes `nvtypes.h`; depends on external command buffer assembly and firmware contracts.
- **Integration role:** Command ABI for Nouveau video encode submission and synchronization with host memory/status buffers.
- **Risks:**  
  Many per-frame/per-reference offsets make indexing mistakes likely; codec/application mismatch may trigger opaque firmware failures; semaphore/fence misconfiguration can stall encode pipelines; only minimal error table here, so robust host-side validation is important.
- **Study notes:** Read in three chunks: queue control/sync (`0x200..0x30c`), frame/resource bindings (`0x400..0x770`), then error/interrupt codes for failure triage.

