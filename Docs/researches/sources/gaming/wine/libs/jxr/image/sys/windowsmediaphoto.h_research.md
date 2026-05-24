# Research: sources/gaming/wine/libs/jxr/image/sys/windowsmediaphoto.h

Source group: `group-020149-d430164ee2e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jxr/image/sys/adapthuff.c`

- **Purpose**: Implements adaptive/fixed Huffman table selection for JPEG XR symbol alphabets (4,5,6,7,8,9,12), plus lifecycle for `CAdaptiveHuffman`.
- **Important symbols/config**:
  - Static decode lookup tables: `g4HuffLookupTable` … `g12HuffLookupTable`.
  - Static encode tables/index/deltas: `g*_CodeTable`, `g*_IndexTable`, `g*DeltaTable`.
  - Adaptation constants: `THRESHOLD=8`, `MEMORY=8`.
  - API: `Allocate`, `Clean`, `AdaptDiscriminant`.
- **Key behavior**:
  - `Allocate` validates `iNSymbols` in `(0,255]`, zero-inits state.
  - `AdaptDiscriminant` updates `m_iTableIndex` using discriminant bounds, clamps discriminants, then binds `m_pTable`, `m_pDelta`, `m_pDelta1`, `m_hufDecTable` to table slices.
  - Uses per-alphabet `gMaxTables`/`gSecondDisc` to control table count and dual-discriminant mode.
- **Dependencies**: `strcodec.h` (for `CAdaptiveHuffman`, `Int`, `Bool`, `CODINGMODE`), stdlib functions (`malloc/free/memset`), `assert`.
- **Integration role**: Core entropy-coding adaptation state consumed by encoder/decoder coding contexts (`m_pAHexpt`, CBP Huffman models).
- **Risks/notes**:
  - Heavy table-pointer arithmetic; wrong index math can silently corrupt coding.
  - Case `8` currently hardwires first table (`g8CodeTable`, `g8HuffLookupTable[0]`), adaptation apparently disabled there.
  - Sentinel-like negative short values in decode tables (e.g. `-32736`) imply custom decode semantics that must match decoder logic elsewhere.

---

## `sources/gaming/wine/libs/jxr/image/sys/ansi.h`

- **Purpose**: ANSI-platform compatibility shim.
- **Important symbols/config**:
  - `PACKETLENGTH (1U<<12)` (4 KiB packet unit).
  - `readIS_L1/L2`, `writeIS_L1/L2` macros gate packet I/O hooks.
  - Pointer-sized typedef macros: `UINTPTR_T`, `INTPTR_T` depending on `__LP64__`.
  - Empty calling/inline markers: `FORCE_INLINE`, `CDECL`.
- **Dependencies**: Included when `__ANSI__` is defined via `strcodec.h`.
- **Integration role**: Supplies platform-neutral macros/types used in bitstream buffer wrapping and pointer math.
- **Risks/notes**:
  - Correctness depends on `UINTPTR_T/INTPTR_T` matching actual pointer width; this is later asserted in `strcodec.h`.
  - `readIS_L2/writeIS_L2` are no-ops; code must choose correct L1/L2 macro path.

---

## `sources/gaming/wine/libs/jxr/image/sys/common.h`

- **Purpose**: Shared codec core definitions for adaptive models, bands, constants, and function declarations.
- **Important symbols/config**:
  - Enums: `CODINGMODE`, `BAND`.
  - Core constants: `NUMVLCTABLES`, `MAXTOTAL`, `SHIFTZERO`, `QPFRACBITS`.
  - Structs: `CAdaptiveHuffman`, `CAdaptiveModel`, `CCBPModel`.
  - Globals declarations: zigzag arrays, significance-run tables, `cblkChromas`.
  - APIs: `Allocate/Clean`, `UpdateModelMB`, `Adapt*`.
- **Dependencies**: Requires base types (`Int`, `Bool`, `COLORFORMAT`) from broader headers (`windowsmediaphoto.h` through include chain).
- **Integration role**: Contract header connecting entropy adaptation, model updates, and scan/quantization constants across encoder/decoder units.
- **Risks/notes**:
  - `SHIFTZERO/QPFRACBITS` affect quantization remap math globally.
  - `cblkChromas` lookup must remain aligned with `COLORFORMAT` enum ordering.

---

## `sources/gaming/wine/libs/jxr/image/sys/image.c`

- **Purpose**: Implements shared image-model utilities: zigzag tables, adaptive model updates, coding-context reset, zigzag scan initialization.
- **Important symbols/config**:
  - Zigzag permutations: `grgiZigzagInv4x4_*`.
  - Run tables: `gSignificantRunBin`, `gSignificantRunFixedLength`.
  - `MODELWEIGHT` and per-band/channel weights in `UpdateModelMB`.
  - APIs: `UpdateModelMB`, `ResetCodingContext`, `InitZigzagScan`.
- **Dependencies**: `strcodec.h`; uses `dctIndex` extern from `strcodec.c`.
- **Integration role**:
  - `UpdateModelMB` drives adaptive FLC bit/state tuning at macroblock granularity.
  - `ResetCodingContext` seeds per-tile/per-slice coding state.
  - `InitZigzagScan` precomputes scan totals/index order for entropy coding.
- **Risks/notes**:
  - Weight tables encode format-specific heuristics; changes impact compression/quality tradeoff.
  - `Y_ONLY` early break in state update means channel-1 state intentionally untouched.

---

## `sources/gaming/wine/libs/jxr/image/sys/perfTimer.h`

- **Purpose**: Abstraction layer for optional performance measurement.
- **Important symbols/config**:
  - Feature gate: `DISABLE_PERF_MEASUREMENT`.
  - Convenience macros: `PERFTIMER_NEW/START/STOP/...` (asserting success when enabled).
  - Types: `PERFTIMERRESULTS`, `PERFTIMERSTATE`, `CLOCKSTATE`.
  - Time unit constant: `NANOSECONDS_PER_SECOND`.
- **Dependencies**: Uses codec base types (`Bool`, `U64`).
- **Integration role**: Lets codec code include timing with near-zero call-site clutter and compile-time disable path.
- **Risks/notes**:
  - Macros include duplicated assignment pattern (`Bool b = b = ...`), odd but functional.
  - Assertions in macros can terminate debug runs on timer backend failures.

---

## `sources/gaming/wine/libs/jxr/image/sys/strPredQuant.c`

- **Purpose**: Quantizer remapping and macroblock prediction state management.
- **Important symbols/config**:
  - Reciprocal table `gs_QPRecipTable[32]` for fast quant/dequant math.
  - `ORIENT_WEIGHT=4` controls directional prediction thresholding.
  - APIs: `remapQP`, `allocatePredInfo`, `freePredInfo`, `getACPredMode`, `getDCACPredMode`, `updatePredInfo`.
- **Key behavior**:
  - `remapQP` converts quantizer index to `(iQP, iMan, iExp, iOffset)` for scaled/unscaled arithmetic paths.
  - Prediction mode chooses left/top/none by gradient strength from DC and selected AC terms.
  - Pred-info buffers hold current and previous MB-row context per channel.
- **Dependencies**: `strcodec.h` structures (`CWMImageStrCodec`, `CWMIMBInfo`, `CWMIQuantizer`, color enums).
- **Integration role**: Bridges quantization signaling and context-adaptive prediction decisions used during MB coding.
- **Risks/notes**:
  - 32-bit overflow guard in `allocatePredInfo` is heuristic; still worth auditing for edge dimensions.
  - `getDCACPredMode` depends on correct tile-boundary flags (`m_bCtxLeft/m_bCtxTop`) set upstream.
  - Format-specific AC packing in `updatePredInfo` is easy to break across 420/422/444 paths.

---

## `sources/gaming/wine/libs/jxr/image/sys/strTransform.c`

- **Purpose**: Small integer transform primitives (2x2 DCT-like butterflies).
- **Important symbols/config**:
  - `strDCT2x2dn`, `strDCT2x2up` differ in rounding (`>>1` vs `+1 >>1`).
  - `FOURBUTTERFLY_HARDCODED1` applies column-wise 2x2 ops on 4x4 block slots.
- **Dependencies**: `strTransform.h` for `PixelI` and declarations.
- **Integration role**: Low-level transform kernel used in block transform pipelines.
- **Risks/notes**:
  - Integer rounding behavior is explicitly asymmetric and codec-sensitive; changes can break bit-exactness.
  - Comment “need to swap b and c” indicates historical subtlety; this code path merits regression tests if touched.

---

## `sources/gaming/wine/libs/jxr/image/sys/strTransform.h`

- **Purpose**: Transform API/macro declarations.
- **Important symbols/config**:
  - Includes `windowsmediaphoto.h` for base types.
  - Prediction helper macros: `COMPUTE_CORNER_PRED_DIFF/ADD`.
  - `FOURBUTTERFLY` macro applies 4 grouped `strDCT2x2dn` calls with explicit indices.
- **Dependencies**: Consumed by transform/codec modules.
- **Integration role**: Header-only glue exposing transform primitives and index-driven macro expansion for block layouts.
- **Risks/notes**:
  - `FOURBUTTERFLY` macro has multi-statement expansion without `do{ }while(0)` wrapper; unsafe in some conditional contexts.

---

## `sources/gaming/wine/libs/jxr/image/sys/strcodec.c`

- **Purpose**: Large shared runtime utility implementation: tables, tile/context movement, stream abstraction, bit I/O, quantizer/tile alloc, and perf reporting.
- **Important symbols/config**:
  - Core lookup tables: `blkOffset*`, `dctIndex`, `idxCC*`, `gGDISignature`.
  - Buffer safety: `checkImageBuffer`, multiple overflow guards.
  - Tile/context flow: `getTilePos`, `initMRPtr/advanceMRPtr/swapMRPtr/advanceOneMBRow`.
  - Stream backends: file/memory/list (`CreateWS_*`, `Read/Write/SetPos/GetPos`).
  - BitIO pipeline: `attachISRead/Write`, `readIS/writeIS`, `put/getBit*`, flush/size/position helpers.
  - Quantizer/tile APIs: `allocateTileInfo`, `allocateQuantizer`, `formatQuantizer`, etc.
- **Dependencies**: `strcodec.h`, `perfTimer.h`, C stdio/stdlib/memory and callback-style `WMPStream`.
- **Integration role**: Central infrastructure layer used by both encode/decode paths; effectively the codec’s platform/runtime substrate.
- **Risks/notes**:
  - Complex pointer masking/wrap logic is performance-driven and brittle; relies on alignment/mask invariants.
  - Some TODO/error paths are weak (e.g., `readIS` comment about missing error checking).
  - `ReadWS_Memory` silently truncates read length to remaining buffer while still returning success.
  - Mixed use of `size_t`, `long`, and casts (`ftell`, `fseek`) can be problematic on very large streams.

---

## `sources/gaming/wine/libs/jxr/image/sys/strcodec.h`

- **Purpose**: Primary internal header for streaming codec state, macros, structures, and cross-module prototypes.
- **Important symbols/config**:
  - Platform feature toggles (`WMP_OPT_*`, `PLATFORM_*`, endian handling).
  - Pointer/packet macros: `MASKPTR`, `PACKET1`, `ALIGNUP`, plus compile-time pointer-size assertions.
  - Core structs: `BitIOInfo`, `CWMIQuantizer`, `CWMIMBInfo`, `CCodingContext`, `CWMIPredInfo`, `CCoreParameters`, `CWMITile`, `CWMImageStrCodec`.
  - BitIO macros/functions (`PEEKBIT16`, `FLUSHBIT16`, `put/getBit*`).
  - Broad API surface declarations for alloc, I/O, quantization, prediction, postproc.
- **Dependencies**: Includes `windowsmediaphoto.h`, `common.h`, optional platform headers.
- **Integration role**: Defines internal ABI between nearly all `image/sys` compilation units.
- **Risks/notes**:
  - Very state-dense `CWMImageStrCodec` makes lifecycle/order-of-operations errors easy.
  - Macro-heavy bit ops trade readability for speed; auditing side effects is nontrivial.
  - Static data in header (`blkIdxByRow/Column`) is `const static` (TU-local copies), acceptable but duplicates per object.

---

## `sources/gaming/wine/libs/jxr/image/sys/windowsmediaphoto.h`

- **Purpose**: Public-ish base API/types header for Windows Media Photo (JPEG XR) codec.
- **Important symbols/config**:
  - Fundamental typedefs (`Bool`, `Int`, `U8/U16/U32`, `PixelI`, etc.).
  - Core enums: `COLORFORMAT`, `BITDEPTH_BITS`, `BITSTREAMFORMAT`, `SUBBAND`, `ORIENTATION`, error codes.
  - Global limits: `MAX_CHANNELS`, `MAX_TILES`, MB/block geometry constants.
  - Error-handling macros: `Call`, `FailIf`, `Test`, `Failed`.
  - Stream interface `WMPStream`; encode/decode/transcode/detile API declarations.
  - Major structs: `CWMImageInfo`, `CWMIStrCodecParam`, `CWMImageBufferInfo`, `CWMTranscodingParam`, `CWMDetilingParam`.
- **Dependencies**: Standard C headers; used across entire codec.
- **Integration role**: Shared contract between app-facing API and internal codec implementation.
- **Risks/notes**:
  - `REENTRANT_MODE` is forced on in-header, affecting decode behavior and API expectations.
  - Error macros use `goto Cleanup`; caller function structure must follow that convention.
  - Legacy type choices (`long`, `int`) may constrain portability/large-file behavior on some platforms.

