# Research: sources/multimedia/ffmpeg/libavcodec/hevc/dsp_template.c

Source group: `group-023427-f1151cb8df65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/Makefile`
- **Purpose:** Build wiring for HEVC decoder/parser/SEI objects under `libavcodec/hevc`.
- **Important symbols/config:** `OBJS-$(CONFIG_HEVC_DECODER)`, `OBJS-$(CONFIG_HEVC_PARSER)`, `OBJS-$(CONFIG_HEVCPARSE)`, `OBJS-$(CONFIG_HEVC_SEI)`, and `CPPFLAGS += -I$(SRC_PATH)/libavcodec/`.
- **Dependencies:** Build-time feature flags (`CONFIG_*`) determine object inclusion; `data.o` is shared by decoder and parse components.
- **Integration role:** Defines which compilation units enter final `libavcodec` based on enabled codec features.
- **Risks:** Object list drift can silently break link-time symbol availability; duplicated/shared objects across feature groups can create subtle dependency expectations.
- **Study notes:** Map each object to its API surface (`hevcdec`, parser, SEI) before refactors; verify any new file is attached to the right `CONFIG_*` gate.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/cabac.c`
- **Purpose:** Core HEVC CABAC entropy decoding and residual/MVD syntax decoding for slice data.
- **Important symbols/config:** `CABAC_ELEMS` context layout, `init_values[3][HEVC_CONTEXTS]`, `ff_hevc_cabac_init`, `ff_hevc_save_states`, `ff_hevc_hls_residual_coding`, `ff_hevc_hls_mvd_coding`, `CABAC_MAX_BIN`.
- **Dependencies:** `cabac_functions.h` bit-arithmetic decoder ops, shared scan tables (`data.h`), codec state types from `hevcdec.h`/`hevc.h`, DSP hooks via `s->hevcdsp`.
- **Integration role:** Sits between bitstream parsing and pixel-domain reconstruction; outputs decoded syntax elements, coefficients, and motion deltas consumed by prediction/transform/filter pipeline.
- **Risks:** Highly stateful WPP/tile context save/restore logic is easy to desync; many bounds/escape loops (`CABAC_MAX_BIN`) can fail on malformed streams; dequant/scaling/sign-hiding branches are correctness-sensitive.
- **Study notes:** Trace one CU/TU decode path end-to-end: context init -> flags -> coeff scan -> level decode -> inverse transform call; separately validate WPP entry-point behavior at CTB row boundaries.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/data.c`
- **Purpose:** Defines shared HEVC diagonal scan coordinate tables.
- **Important symbols/config:** `ff_hevc_diag_scan4x4_x/y`, `ff_hevc_diag_scan8x8_x/y`.
- **Dependencies:** Declared by `data.h`, consumed by CABAC residual decoding logic.
- **Integration role:** Provides deterministic coefficient scan order lookup for transform block parsing.
- **Risks:** Any table corruption/mismatch with spec causes broad residual decode artifacts.
- **Study notes:** Cross-check against HEVC scan order definitions and ensure consistent pairing with inverse maps in `cabac.c`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/data.h`
- **Purpose:** Public declarations for shared HEVC scan tables.
- **Important symbols/config:** `extern` declarations for 4x4 and 8x8 diag scan arrays.
- **Dependencies:** Included by decoder modules needing scan coordinates.
- **Integration role:** Thin ABI contract between table definition unit (`data.c`) and users (`cabac.c` etc.).
- **Risks:** Header/source size mismatches can compile but misindex at runtime if unchecked.
- **Study notes:** Keep declarations minimal and synchronized with `data.c` dimensions.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/dsp.c`
- **Purpose:** HEVC DSP bootstrap and static filter/transform constants for generic C path.
- **Important symbols/config:** `transform[32][32]`, `ff_hevc_epel_filters`, `ff_hevc_qpel_filters`, repeated `#include "dsp_template.c"` with `BIT_DEPTH` 8/9/10/12, `ff_hevc_dsp_init`.
- **Dependencies:** `dsp_template.c` generates concrete functions; arch-specific init overrides (`*_init_x86`, `*_init_arm`, etc.).
- **Integration role:** Populates `HEVCDSPContext` function pointers used across decode stages (MC, SAO, deblock, inverse transform, residual add).
- **Risks:** Macro-heavy initialization is fragile; wrong bit-depth dispatch or partial function table setup can cause hard-to-debug artifacts/crashes.
- **Study notes:** Audit `HEVC_DSP(depth)` assignments against `HEVCDSPContext` fields and verify arch overrides preserve all required entries.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/dsp.h`
- **Purpose:** Declares HEVC DSP interface and shared SAO parameter struct.
- **Important symbols/config:** `SAOParams`, `HEVCDSPContext` (large function-pointer vtable), `MAX_PB_SIZE`, filter table externs, per-arch init prototypes.
- **Dependencies:** `libavutil/mem_internal.h`, `get_bits.h`; implemented by `dsp.c`/arch backends.
- **Integration role:** Central contract connecting high-level decoder logic to pixel-domain kernels.
- **Risks:** Interface changes have broad blast radius; signature mismatch between C/asm backends is a common failure mode.
- **Study notes:** Treat as stable ABI inside libavcodec HEVC; validate new kernels by field-by-field init and callsite compatibility.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/dsp_template.c`
- **Purpose:** Bit-depth-templated implementation of core HEVC pixel operations, transforms, interpolation, and deblocking helpers.
- **Important symbols/config:** `FUNC(...)` templating pattern, `put_pcm`, `add_residual*`, `dequant`, `idct_*`, qpel/epel bi/uni/weighted paths, `hevc_*_loop_filter_*`, includes for SAO/inter/deblock templates.
- **Dependencies:** `BIT_DEPTH` macro from including unit, filter tables from `dsp.c`, common HEVC template includes under `h26x/`.
- **Integration role:** Supplies the concrete C fallback implementations that fill `HEVCDSPContext` before optional arch replacement.
- **Risks:** Macro indirection can hide type/shift bugs; temporary buffers sized by `MAX_PB_SIZE` require strict bounds discipline; bit-depth shift math correctness is critical.
- **Study notes:** Focus on normalization/shift formulas and clipping behavior per bit depth; verify symmetry between horizontal/vertical/hv interpolation variants.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/filter.c`
- **Purpose:** In-loop filtering orchestration: deblocking strength derivation, deblocking execution, SAO application, and frame-progress signaling.
- **Important symbols/config:** `tctable`, `betatable`, `ff_hevc_deblocking_boundary_strengths`, `deblocking_filter_CTB`, `sao_filter_CTB`, `ff_hevc_hls_filter`, `ff_hevc_hls_filters`.
- **Dependencies:** HEVC state/metadata (`hevcdec.h`), DSP vtable (`s->hevcdsp.*`), tile/slice boundary maps, progress threading (`progressframe.h`).
- **Integration role:** Post-reconstruction quality stage per CTB; enforces boundary conditions across slices/tiles/WPP and writes filtered pixels back to current frame.
- **Risks:** Boundary and neighbor selection logic is complex and error-prone at frame edges/tile edges; PCM/transquant bypass restore paths can override filtered data incorrectly if indexing drifts.
- **Study notes:** Test matrix should include tiles on/off, slice-edge filtering on/off, chroma formats, PCM blocks, and threaded frame progress timing.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hevc/hevc.h`
- **Purpose:** Shared HEVC constants and enums for NAL types, slice types, limits, and scalability flags.
- **Important symbols/config:** `enum HEVCNALUnitType`, `enum HEVCSliceType`, max constants (`HEVC_MAX_*`), scalability/aux enums.
- **Dependencies:** Used across parser/decoder/bitstream validation modules.
- **Integration role:** Canonical spec-derived bounds and identifiers that gate parsing, allocation sizing, and conformance checks.
- **Risks:** Incorrect limits can lead to allocation mistakes or rejecting valid streams; enum misuse can break control flow in NAL handling.
- **Study notes:** Keep comments tied to spec clauses as-is; treat this file as normative for HEVC dimension/count validation logic.

