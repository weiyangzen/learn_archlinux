# Research: sources/gaming/wine/libs/jxr/image/encode/strPredQuantEnc.c

Source group: `group-020148-a7db10a1be3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jxr/image/encode/encode.c`
- **Purpose:** Allocates, initializes, resets, and frees per-tile encoder coding context (`CCodingContext`) used by DC/LP/HP entropy coding.
- **Important symbols/config:**
  - `AllocateCodingContextEnc(...)`: validates `iTrimFlexBits` (`0..15`), sets `bTrimFlexbitsFlag`, allocates per-context adaptive Huffman tables.
  - `aAlphabet[]`: table sizes for `m_pAHexpt[k]` (all VLC contexts).
  - `ResetCodingContextEnc(...)`: resets adaptive models/tables/scans via `AdaptLowpassEnc`, `AdaptHighpassEnc`, `InitZigzagScan`, `ResetCodingContext`.
  - `FreeCodingContextEnc(...)`: releases all adaptive Huffman objects and context array.
- **Dependencies:** `strcodec.h` types (`CWMImageStrCodec`, `CCodingContext`), allocator helpers `Allocate/Clean`, constants (`MAX_TILES`, `NUMVLCTABLES`, color format enums).
- **Integration role:** Core lifecycle glue called by stream init/term and per-slice reset paths; correctness here gates all downstream entropy coding.
- **Risks:**
  - Early-return allocation failures can leak previously allocated sub-objects in partially built contexts.
  - `iNumContexts` checked before `pSC == NULL` (null-deref risk if caller passes null).
- **Study notes:** Verify all failure paths and add cleanup-on-error if hardening; map each `m_pAHexpt` index to semantic coding context for maintainability.

## `sources/gaming/wine/libs/jxr/image/encode/encode.h`
- **Purpose:** Public encoder-side interface for macroblock encoding stages, prediction, quantization, context management, and forward transforms/prefilters.
- **Important symbols/config:**
  - Stage APIs: `EncodeMacroblockDC/Lowpass/Highpass`, `quantizeMacroblock`, `transformMacroblock`, `predMacroblockEnc`, `predCBPEnc`.
  - Context APIs: `AllocateCodingContextEnc`, `ResetCodingContextEnc`, `FreeCodingContextEnc`, `AdaptLowpassEnc`, `AdaptHighpassEnc`.
  - Transform primitives: `strPre2/strPre2x2/strPre4`, `strDCT4x4*`, `strPre4x4*`, `strNormalizeEnc`, `strDCT2x2dnEnc`.
- **Dependencies:** `strcodec.h` for core types and shared constants.
- **Integration role:** Contract surface across encoder modules (`strenc.c`, `segenc.c`, `strFwdTransform.c`, `strPredQuantEnc.c`).
- **Risks:** Header mixes high-level and low-level transform internals; weak encapsulation increases coupling.
- **Study notes:** Useful map for call-graph reconstruction; categorize declarations by pipeline stage (transform → quant/pred → entropy).

## `sources/gaming/wine/libs/jxr/image/encode/segenc.c`
- **Purpose:** Implements entropy coding of DC/LP/HP subbands, including adaptive scanning, run/level coding, CBP coding, and model adaptation.
- **Important symbols/config:**
  - DC path: `EncodeMacroblockDC`, `encodeQPIndex`, `EncodeSignificantAbsLevel`.
  - LP path: `EncodeMacroblockLowpass`, `AdaptiveScan*`, `EncodeBlock`.
  - HP path: `EncodeMacroblockHighpass` → `CodeCBP` + `CodeCoeffs`.
  - Adaptation: `AdaptLowpassEnc`, `AdaptHighpassEnc`; adaptive scan totals reset via `m_bResetRGITotals`.
  - Flexbits handling: `iTrimFlexBits`, `sbSubband` checks, separate `pIOFL`.
- **Dependencies:** Bit I/O (`putBit16z`, `putBit16`, `putBit32`, `writeIS_L1/L2`), model updates (`UpdateModelMB`, `AdaptDiscriminant`), scan/order tables (`dctIndex`, block offsets).
- **Integration role:** Central compression engine for coefficient symbols after transform/quantization/prediction.
- **Risks:**
  - Many format-specific branches (`YUV_420/422/444`, `NCOMPONENT`, `CMYK`) increase regression surface.
  - Commented warning about scan ordering interaction indicates known fragile behavior.
  - Dense bitstream logic is hard to audit; subtle off-by-one/run-length bugs are plausible.
- **Study notes:** Validate against decoder with differential tests per color format/subband mode; inspect `AdaptiveScan` branches for trim/modelbits edge cases.

## `sources/gaming/wine/libs/jxr/image/encode/strFwdTransform.c`
- **Purpose:** Forward prefilter + transform pipeline over macroblock neighborhoods, including overlap handling and subsampled chroma-specific paths.
- **Important symbols/config:**
  - Core transforms: `strDCT4x4Stage1`, `strDCT4x4SecondStage`, `strDCT2x2dnEnc`.
  - Prefilters: `strPre2`, `strPre2x2`, `strPre4`, `strPre4x4Stage1*`, `strPre4x4Stage2Split`.
  - Local math kernels: `fwdOddOdd`, `fwdOddOddPre`, `fwdOdd`, `strHSTenc*`, `ROTATE1/ROTATE2`.
  - Top-level orchestration: `transformMacroblock(...)` with heavy boundary/tile-condition logic and per-format (`YUV_420`, `YUV_422`, full-res planes) branches.
- **Dependencies:** `strTransform.h` macros (`FOURBUTTERFLY*`, `strDCT2x2up/dn`, corner pred macros), codec state fields (tile boundary flags, row/col context).
- **Integration role:** Produces transform-domain coefficients consumed by quantization and entropy coding.
- **Risks:**
  - Pointer arithmetic is complex and performance-driven; high risk for boundary/addressing mistakes.
  - Hard-tile-boundary behavior modifies many flags dynamically; edge-case correctness depends on exact ordering.
  - Integer lifting approximations require decoder symmetry; tiny changes can break bit-exactness.
- **Study notes:** Build a boundary-case matrix (image edges, tile edges, overlap modes, 420/422) and verify transform invertibility/bitstream conformance.

## `sources/gaming/wine/libs/jxr/image/encode/strPredQuantEnc.c`
- **Purpose:** Quantization and frequency-domain prediction for DC/AD/AC, plus coded block pattern (CBP) prediction and differencing.
- **Important symbols/config:**
  - Quant helpers: `QUANT_Mulless`, `MUL32HR`, `QUANT`.
  - `quantizeMacroblock(...)`: applies DC/LP/HP quantizers per block and subband mode; exports DC coefficients into `MBInfo.iBlockDC`.
  - `predMacroblockEnc(...)`: DC/AD/AC prediction using neighbor `PredInfo` and orientation modes.
  - CBP prediction: `predCBPCEnc`, `predCBPC420Enc`, `predCBPC422Enc`, `predCBPEnc`.
  - Adaptive CBP state via `CCBPModel` counts/states with `SATURATE32`.
- **Dependencies:** Quantizer tables in `CWMITile`, block offset tables (`blkOffset*`, `dctIndex`), predictor helpers (`getDCACPredMode`, `getACPredMode`, `updatePredInfo`).
- **Integration role:** Converts transformed data into prediction residuals and significance maps used by entropy coding (`segenc.c`).
- **Risks:**
  - Strong dependence on exact block indexing for each chroma mode.
  - Prediction modes and neighbor availability are branch-heavy and error-prone at tile/image boundaries.
  - Shift/sign arithmetic in quant paths can hide overflow/sign-extension pitfalls if types change.
- **Study notes:** Trace one macroblock end-to-end (per format) to confirm block index conventions align with transform and entropy modules.

## `sources/gaming/wine/libs/jxr/image/encode/strenc.c`
- **Purpose:** Top-level streaming encoder orchestration: init/validate/header I/O, macroblock ingestion, packetization/index table management, and teardown.
- **Important symbols/config:**
  - Lifecycle: `ImageStrEncInit`, `ImageStrEncEncode`, `ImageStrEncTerm`; internal `StrEncInit/StrEncTerm`, `StrIOEncInit/StrIOEncTerm`.
  - Header/packet writing: `WriteWMIHeader`, `WriteImagePlaneHeader`, `writePacketHeader`, `writeTileHeaderDC/LP/HP`, `writeIndexTable*`.
  - Macroblock pipeline: `processMacroblock` -> `transformMacroblock` + `encodeMB`; encodeMB calls DC/LP/HP stage encoders.
  - Input conversion: `inputMBRow` (+ `inputMBRowAlpha`), color conversions, bit-depth handling, padding, optional downsampling (`downsampleUV`).
  - Validation/tiling: `ValidateArgs`, `validateTiling`, `setUniformTiling`.
- **Dependencies:** Almost all encoder subsystems (`encode.h`, transform, prediction/quant, bitstream streams, tile/quant allocators, perf timers).
- **Integration role:** Main control plane tying external image buffers to final JXR bitstream structure.
- **Risks:**
  - Very large function scope with many format/bit-depth paths; difficult to reason about memory safety and conformance together.
  - Temporary-file path for large outputs introduces platform-specific failure modes.
  - Uses `rand()` in tile-header/QP-related concept-proofing branches; deterministic encode behavior may be affected if those paths are enabled.
- **Study notes:** Prioritize auditing `ValidateArgs` assumptions vs. all `inputMBRow` branches, and verify header/packet/index-table consistency for spatial vs frequency/progressive modes.

