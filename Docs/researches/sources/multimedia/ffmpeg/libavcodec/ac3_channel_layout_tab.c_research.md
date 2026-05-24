# Research: sources/multimedia/ffmpeg/libavcodec/ac3_channel_layout_tab.c

Source group: `group-023300-4ad72e3c7b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/aactab.c`
- **Purpose:** Central AAC/USAC static table store plus small init routines for float-domain AAC shared state (pow/scalefactor tables, KBD/sine windows).
- **Important symbols/config:**
  - Runtime init: `ff_aac_float_common_init()` → `ff_thread_once()` guarded one-time init.
  - Generated tables: `ff_aac_pow2sf_tab`, `ff_aac_pow34sf_tab`.
  - Window tables: `ff_aac_kbd_long_1024`, `ff_aac_kbd_short_128`, `ff_aac_eld_window_{512,480}` + fixed-point mirrors.
  - Large codec tables: scalefactor VLCs, spectral codebooks (`ff_aac_spectral_*`), vector decode tables (`ff_aac_codebook_*`), TNS maps, SWB offsets, USAC samplerate/map/filter tables.
  - Conditional compile: init code and some float tables behind `#if CONFIG_AAC_ENCODER || CONFIG_AAC_DECODER`.
- **Dependencies/integration role:** Feeds AAC decoder/encoder and USAC paths with canonical constants; used by entropy decode, scalefactor band mapping, TNS, windowing, and arithmetic-coded AC tools.
- **Risks / study notes:**
  - Extremely table-heavy; correctness relies on index discipline (sample-rate index, band index, codebook id).
  - `NULL` entries in `ff_swb_offset_{512,480}` are intentional for unsupported rate/frame-length combinations; callers must guard.
  - Escape-marker sentinel (`64.0f`) in codebook vectors is semantic, not normal quantized value.
  - Thread-safe init is robust, but only for symbols in the CONFIG-gated block.

## `sources/multimedia/ffmpeg/libavcodec/aactab.h`
- **Purpose:** Public declarations for AAC tables/shared init.
- **Important symbols/config:** Exposes all key arrays from `aactab.c`, including SWB offsets, codebooks, TNS limits, ELD windows, USAC tables, and `ff_aac_float_common_init()`.
- **Dependencies/integration role:** Included by AAC encoder/decoder components to unify data definitions.
- **Risks / study notes:**
  - Alignment-sensitive declarations use `DECLARE_ALIGNED`.
  - Declares `ff_aac_ac_cf_m[64][17]`; ensure corresponding definition exists in full source set (not visible in provided excerpt).

## `sources/multimedia/ffmpeg/libavcodec/aandcttab.c`
- **Purpose:** Precomputed AAN DCT/IDCT scale tables.
- **Important symbols:** `ff_aanscales[64]`, `ff_inv_aanscales[64]`.
- **Dependencies/integration role:** Used by codecs implementing AAN-style integer/fixed scaling during (I)DCT quantization/dequantization.
- **Risks / study notes:** Values are fixed constants; consumer code must use matching scaling conventions (not interchangeable with other DCT normalization schemes).

## `sources/multimedia/ffmpeg/libavcodec/aandcttab.h`
- **Purpose:** Declarations for AAN tables.
- **Important symbols:** extern declarations for both 64-entry arrays.
- **Dependencies/integration role:** Simple header bridge for codecs that need AAN constants.
- **Risks / study notes:** Minimal; main failure mode is mismatch between math path and table assumptions.

## `sources/multimedia/ffmpeg/libavcodec/aasc.c`
- **Purpose:** Autodesk RLE (`AASC`/`AAS4`) video decoder wrapper around MSRLE helper.
- **Important symbols/config:**
  - Context: `AascContext` with `GetByteContext`, frame, optional palette.
  - Init chooses pixel format from `bits_per_coded_sample` (8/16/24 only).
  - Decode paths:
    - `AAS4`: always MSRLE decode.
    - `AASC`: `compr==0` raw bottom-up copy; `compr==1` MSRLE decode.
- **Dependencies/integration role:** Uses `ff_msrle_decode`, FFmpeg buffer lifecycle (`ff_reget_buffer`, `av_frame_ref`), palette handling for PAL8.
- **Risks / study notes:**
  - Raw-copy path relies on stride formula and bottom-up orientation; malformed dimensions can trip size checks.
  - Unsupported bit depth/compression returns errors cleanly.
  - Palette comes from extradata and is copied as-is; partial palettes depend on input validity.

## `sources/multimedia/ffmpeg/libavcodec/ac3.c`
- **Purpose:** Shared AC-3 bit-allocation primitives for encoder/decoder psychoacoustics.
- **Important symbols/config:**
  - Band/bin maps: `ff_ac3_band_start_tab`, `ff_ac3_bin_to_band_tab`.
  - Internal lookup tables: `ac3_log_add_tab`, `ac3_hearing_threshold_tab`.
  - APIs:
    - `ff_ac3_bit_alloc_calc_psd()` (exponents → PSD + band PSD).
    - `ff_ac3_bit_alloc_calc_mask()` (masking curve incl. leakage + optional DBA).
- **Dependencies/integration role:** Consumed by AC-3 encode/decode rate-control/quantization logic; uses `AC3BitAllocParameters` from `ac3.h`.
- **Risks / study notes:**
  - Heavy dependence on AC-3 domain units (e.g., 128 PSD units = -6 dB); misuse yields subtle quality regressions.
  - DBA segment bounds are validated; malformed segment metadata returns errors.
  - LFE/coupling branches alter excitation behavior; test coverage should include these branches.

## `sources/multimedia/ffmpeg/libavcodec/ac3.h`
- **Purpose:** Shared AC-3 definitions, fixed/float abstraction macros, and bit-allocation API declarations.
- **Important symbols/config:**
  - `USE_FIXED` toggles integer vs float math aliases (`INTFLOAT`, `AC3_MUL`, range macros).
  - `AC3BitAllocParameters` struct controls leakage/decay/gain behavior.
  - Declares `ff_ac3_bit_alloc_calc_psd()` and `ff_ac3_bit_alloc_calc_mask()`.
- **Dependencies/integration role:** Core interface used by both AC-3 encoder and decoder implementations.
- **Risks / study notes:** Macro path divergence (`USE_FIXED`) can cause behavior drift if fixed and float builds are not both tested.

## `sources/multimedia/ffmpeg/libavcodec/ac3_channel_layout_tab.c`
- **Purpose:** Translation-unit anchor for AC-3 channel layout table include.
- **Important symbols:** No new symbols defined directly in this `.c`; includes header.
- **Dependencies/integration role:** Intended to host/compile channel layout table object.
- **Risks / study notes:** See header note below; symbol-definition location is unusual.

## `sources/multimedia/ffmpeg/libavcodec/ac3_channel_layout_tab.h`
- **Purpose:** Maps `acmod` to channel layout mask.
- **Important symbols:** `ff_ac3_channel_layout_tab[8]`.
- **Dependencies/integration role:** Used when deriving output channel layouts from parsed AC-3 headers.
- **Risks / study notes:**
  - Table is **defined** in header (not `extern`), which is unusual in C and can cause multiple-definition risks if included in multiple translation units.
  - Verify include topology/build system ensures single definition semantics.

## `sources/multimedia/ffmpeg/libavcodec/ac3_parser.c`
- **Purpose:** AC-3/E-AC-3 frame parser and header extractor; integrates with FFmpeg parser framework.
- **Important symbols/config:**
  - Sync scanning: `ff_ac3_find_syncword()`.
  - Header parsing:
    - `ac3_parse_header()` for legacy AC-3 bsi.
    - `eac3_parse_header()` for E-AC-3 including dependent stream/channel map and metadata.
    - Unified `ff_ac3_parse_header()`.
  - Public APIs: `avpriv_ac3_parse_header()`, `av_ac3_parse_header()`.
  - Parser object: `ff_ac3_parser`.
- **Dependencies/integration role:** Supplies stream framing, frame-size/sample-rate/channel metadata, and sync logic to demux/decode pipelines.
- **Risks / study notes:**
  - Complex optional-bit parsing; bitstream drift bugs are high impact.
  - Several validation guards (`BSID`, frame size/type, sample-rate code, channel map); callers should treat any parse failure as invalid data.
  - Atmos hint extraction via `eac3_extension_type_a` exists in additional bitstream info path.

## `sources/multimedia/ffmpeg/libavcodec/ac3_parser.h`
- **Purpose:** Public parse helper declaration for AC-3 header quick extraction.
- **Important symbols:** `av_ac3_parse_header()`.
- **Dependencies/integration role:** External API layer (lightweight metadata probe from raw AC-3 bytes).
- **Risks / study notes:** Requires enough bytes for header parse; returns generic invalid-data on parse failures.

## `sources/multimedia/ffmpeg/libavcodec/ac3_parser_internal.h`
- **Purpose:** Internal AC-3 parser data model and error contracts.
- **Important symbols/config:**
  - `AC3HeaderInfo` with coded + derived fields and E-AC-3 extensions.
  - `AC3ParseError` enum with specific negative codes.
  - Internal APIs: `ff_ac3_parse_header()`, `avpriv_ac3_parse_header()`, `ff_ac3_find_syncword()`.
- **Dependencies/integration role:** Shared between parser internals and private consumers (e.g., muxing helpers).
- **Risks / study notes:** Struct has many optional/conditional fields; consumers must honor which fields are meaningful by stream type/frame type.

