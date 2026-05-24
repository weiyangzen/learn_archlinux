# Research: sources/gaming/wine/libs/jxr/image/decode/strPredQuantDec.c

Source group: `group-020146-72381f89db50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jxr/image/decode/JXRTranscode.c`

- **Purpose**: Implements compressed-domain JXR/WMP transcoding (`WMPhotoTranscode`) including ROI extraction, optional tile-only fast path, orientation transforms, alpha-plane handling, and re-encode.
- **Important symbols/config**
  - `CTileQPInfo`: per-tile cached quantizer metadata for DC/LP/HP (plus alpha variants).
  - `transcodeQuantizer*`, `transcodeTileHeader`: rewrite packet/tile quantizer headers for output bitstream.
  - `transformDCBlock*` / `transformACBlocks*`: orientation-aware coefficient-space transforms for 444/422/420.
  - `getROI`, `isTileBoundary`, `isTileExtraction`: ROI/tile boundary math and fast-extraction eligibility.
  - `bFlipV[]`, `bFlipH[]`: orientation lookup tables.
- **Dependencies**
  - Heavy reliance on codec core types/macros from `windowsmediaphoto.h`, `strcodec.h`, `decode.h`.
  - Calls many external decode/encode primitives (`ReadWMIHeader`, `StrDecInit`, `DecodeMacroblock*`, `encodeMB`, `WriteWMIHeader`, etc.).
- **Integration role**
  - Bridge layer between decoder and encoder paths: decodes MBs from input, optionally transforms/stores frame MB data, re-encodes to output while preserving or rewriting tile/index metadata.
  - Supports “copy packet payload” path when tile extraction is valid, avoiding full decode/re-encode.
- **Risks**
  - Many early `return ICERR_ERROR;` paths in `WMPhotoTranscode` can leak previously allocated buffers/contexts.
  - `getROI` leaks `iTile` on invalid-region early return.
  - Complex orientation/tile remap logic is correctness-sensitive; easy place for off-by-one/tile-order regressions.
  - Large allocation size checks exist but are inconsistent and manual.
- **Study notes**
  - Read this file as two pipelines: fast tile extraction vs full MB transcode.
  - Track `cRow/cColumn` (1-based/0-based usage differs by phase) and `getTilePos` calls closely.
  - Alpha plane is implemented as secondary `CWMImageStrCodec` chained via `m_pNextSC`.

---

## `sources/gaming/wine/libs/jxr/image/decode/decode.c`

- **Purpose**: Decoder coding-context lifecycle: allocate/reset/free adaptive Huffman structures used by macroblock decode.
- **Important symbols/config**
  - `AllocateCodingContextDec`, `ResetCodingContextDec`, `FreeCodingContextDec`.
  - `InitializeAH`, `CleanAH`, `CleanAHDec`.
  - `aAlphabet[]`: per-table alphabet sizes for `NUMVLCTABLES`.
- **Dependencies**
  - `strcodec.h`/`decode.h` types (`CCodingContext`, `CAdaptiveHuffman`, `CWMImageStrCodec`).
  - External entropy/model functions (`Allocate`, `AdaptLowpassDec`, `AdaptHighpassDec`, `InitZigzagScan`, `ResetCodingContext`).
- **Integration role**
  - Foundational setup for all entropy decode operations in `segdec.c`; one context per tile.
- **Risks**
  - Partial-failure paths in `AllocateCodingContextDec` return without freeing prior contexts/tables (caller must handle or leaks occur).
  - `CleanAHDec` exists but is not the main freeing path used for all allocations.
- **Study notes**
  - Context reset does both table-init flags and model/scan resets; this is important for tile and restart boundaries.

---

## `sources/gaming/wine/libs/jxr/image/decode/decode.h`

- **Purpose**: Public decode-side API and transform/postfilter declarations.
- **Important symbols/config**
  - `CWMDecoderParameters`: ROI flags, thumbnail controls (`cThumbnailScale`, `bSkipFlexbits`), ROI bounds, orientation offset tables.
  - Core decode entry points: `DecodeMacroblockDC/Lowpass/Highpass`, `pred*Dec`, `dequantizeMacroblock`, inverse transform functions.
  - Huffman config: `HUFFMAN_DECODE_ROOT_BITS_LOG`, `HUFFMAN_DECODE_ROOT_BITS`, `getHuff`.
- **Dependencies**
  - Requires core codec types from other headers (`CWMImageStrCodec`, `CCodingContext`, `PixelI`, `BitIOInfo`).
- **Integration role**
  - Contract layer between decode modules (`segdec.c`, `strInvTransform.c`, `strPredQuantDec.c`) and higher-level codec control flow.
- **Risks**
  - Header exposes many low-level primitives; misuse/order errors (decode vs predict vs dequantize vs inverse transform) can silently corrupt output.
- **Study notes**
  - The comments document buffer layouts for 444/422/420; these layouts are key to understanding pointer arithmetic elsewhere.

---

## `sources/gaming/wine/libs/jxr/image/decode/postprocess.c`

- **Purpose**: Deblocking/demacroblocking postprocess over macroblock boundaries using DC/texture heuristics.
- **Important symbols/config**
  - Filters: `smoothMB` (2-point), `smooth` (6-sample).
  - Lifecycle: `initPostProc`, `termPostProc`, `slideOneMBRow`.
  - Metadata updates: `updatePostProcInfo`.
  - Processing passes: `postProcMB` (MB-level seam), `postProcBlock` (block-level deblock/destair).
  - `DMB` macro: demacroblock criterion (`texture` + DC threshold).
- **Dependencies**
  - `tagPostProcInfo`, `MAX_CHANNELS`, `idxCC` and codec types from headers.
- **Integration role**
  - Called during inverse transform flow (`strInvTransform.c`) between stage operations to reduce artifacts.
- **Risks**
  - Heavy pointer arithmetic with negative offsets and row-shift assumptions; boundary safety depends on sentinel setup in `initPostProc`.
  - Quality depends strongly on threshold selection from quantization/postproc strength.
- **Study notes**
  - Understand the “4 MB neighborhood” diagrams; they explain why info from previous/current rows is stored and swapped.

---

## `sources/gaming/wine/libs/jxr/image/decode/segdec.c`

- **Purpose**: Core entropy/segment decode engine for DC/LP/HP coefficients and CBP in macroblocks.
- **Important symbols/config**
  - Bit I/O fast paths: `_peekBit16`, `_flushBit16`, `_getBit16`, `_getBool16`, `_getSign`, `_getBit16s`.
  - Huffman decode: `getHuff`, `_getHuffShort`, `DecodeSignificantAbsLevel`.
  - Block decode chain: `DecodeBlock`, `DecodeBlockHighpass`, `DecodeBlockAdaptive`, `DecodeCoeffs`.
  - MB-level entry points: `DecodeMacroblockDC`, `DecodeMacroblockLowpass`, `DecodeMacroblockHighpass`.
  - Adaptation: `AdaptLowpassDec`, `AdaptHighpassDec`, `decodeQPIndex`.
- **Dependencies**
  - Uses adaptive Huffman models/scans from coding context (`decode.c` setup).
  - Relies on stream helpers (`readIS_L1/L2`), model updates (`UpdateModelMB`), and quantizer/tile metadata from `CWMImageStrCodec`.
- **Integration role**
  - Produces raw decoded coefficient state (`MBInfo`, `p1MBbuffer`) consumed by prediction/dequant/inverse-transform stages.
- **Risks**
  - Very branch-dense bit parsing; malformed streams can trigger subtle state drift.
  - Performance-sensitive inline macros and endian-specific loads are architecture-fragile.
  - Numerous codec-mode conditionals (420/422/444, spatial/frequency, flexbits) increase regression surface.
- **Study notes**
  - Follow decode in strict order: DC -> LP -> CBP/pred -> HP coeffs -> model adaptation.
  - Keep separate mental models for “run/level symbols” and “flexbits refinement”.

---

## `sources/gaming/wine/libs/jxr/image/decode/strInvTransform.c`

- **Purpose**: Inverse transforms and overlap/postfilter reconstruction from decoded coefficients to spatial-domain macroblock samples.
- **Important symbols/config**
  - Core inverse kernels: `strIDCT4x4Stage1`, `strIDCT4x4Stage2`, `strDCT2x2dnDec`, `invOdd`, `invOddOdd`, `invOddOddPost`.
  - Overlap/post filters: `strPost2`, `strPost2x2`, `strPost4` and `_alternate` variants.
  - Top-level MB routines: `invTransformMacroblock` and `invTransformMacroblock_alteredOperators_hard`.
  - Hard-boundary path uses tile-boundary flags (`bUseHardTileBoundaries`, `bVertTileBoundary`, etc.).
- **Dependencies**
  - Depends on decoded coeff buffers/MB metadata and postprocess utilities (`postProcMB`, `postProcBlock`, `slideOneMBRow`).
  - Uses quantizer info for postproc thresholds.
- **Integration role**
  - Reconstruction stage after entropy decode/pred/dequant; handles overlap modes, chroma subsampling paths, thumbnails, and optional hard tile boundary behavior.
- **Risks**
  - Extremely pointer/arithmetic intensive; correctness depends on exact offsets and border-state flags.
  - Dual implementation (normal vs altered-hard) increases divergence risk.
  - Corner/tile-boundary special-casing is complex and hard to verify without targeted tests.
- **Study notes**
  - Read by color format sections (400/444, then 420, then 422).
  - The ASCII offset diagrams are essential for understanding index math.

---

## `sources/gaming/wine/libs/jxr/image/decode/strPredQuantDec.c`

- **Purpose**: Dequantization plus inverse DC/AC/CBP prediction on decoded macroblock coefficients.
- **Important symbols/config**
  - Dequant helpers: `dequantizeBlock4x4`, `dequantizeBlock2x2`, `dequantizeBlock4x2`, `dequantizeMacroblock`.
  - Prediction: `predDCACDec`, `predACDec`, `predCBPDec` with format-specific CBP predictors (`predCBPCDec`, `predCBPC420Dec`, `predCBPC422Dec`).
  - `DEQUANT` macro and CBP model state updates (`SATURATE32`, state transitions).
- **Dependencies**
  - Uses predictor history buffers (`PredInfo`, `PredInfoPrevRow`) and tile quantizer arrays.
  - Consumes `MBInfo` output from entropy decode (`segdec.c`).
- **Integration role**
  - Middle stage between entropy decode and inverse transform: restores predicted frequency coefficients and real quantized magnitudes.
- **Risks**
  - Format-specific predictor branches (420/422/444) are easy to break with indexing mistakes.
  - Predictor state coupling across MBs/rows means one error propagates spatially.
- **Study notes**
  - Distinguish three prediction layers: DC/AD, AC-intra-MB, and CBP bitmap prediction.
  - Verify ordering assumptions with caller: decode must populate `iDiffCBP`, `iBlockDC`, QP indices before these functions run.

