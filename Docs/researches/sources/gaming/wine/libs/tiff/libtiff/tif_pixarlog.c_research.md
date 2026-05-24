# Research: sources/gaming/wine/libs/tiff/libtiff/tif_pixarlog.c

Source group: `group-020196-d9811d096ec8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_pixarlog.c`
- Purpose: Implements PixarLog codec (`COMPRESSION_PIXARLOG`) with log-companded 11-bit internal representation plus zlib compression.
- Important symbols/configuration: `PixarLogState`, `TIFFInitPixarLog()`, pseudo-tags `TIFFTAG_PIXARLOGDATAFMT` / `TIFFTAG_PIXARLOGQUALITY`, conversion tables (`ToLinear*`, `From*`), constants `TSIZE`, `ONE`, `RATIO`, `CODE_MASK`.
- Dependencies: `tiffiop.h`, `tif_predict.h` (state embedding/cleanup), `zlib` (`inflate*`, `deflate*`), math (`log/exp`), byte-swap helpers.
- Integration role: Registers codec hooks (`setup/pre/decode/encode/post/cleanup/close`), intercepts VSet/VGet for pseudo-tags, uses horizontal differencing internally (predictor effectively not used for pixel transform).
- Risks: Multiple size-cast boundaries to `uInt`; some error paths return `0` with limited diagnostics; quantization/clamping behavior is format-dependent; `PixarLogClose()` intentionally rewrites output directory metadata to 8-bit UINT (compatibility hack with semantic mismatch).
- Study notes: Track per-format paths (`FLOAT/16/12/11/8/8ABGR`) and channel-stride specializations (3/4/general) to understand dataflow and potential edge-case divergence.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_predict.c`
- Purpose: Shared Predictor-tag engine for codecs, adding horizontal differencing or floating-point predictor on encode/decode.
- Important symbols/configuration: `PredictorSetup*`, `PredictorDecodeRow/Tile`, `PredictorEncodeRow/Tile`, predictor funcs (`horAcc*`, `horDiff*`, `fpAcc`, `fpDiff`), `TIFFTAG_PREDICTOR`.
- Dependencies: `tif_predict.h` state contract, TIFF core hooks (`tif_decoderow`, `tif_encoderow`, etc.), swab functions, optional SSE2 path for FP de-interleave optimization.
- Integration role: Wraps parent codec methods via function-pointer interception and restores on cleanup; used by ZIP/PixarLog and other codecs that embed `TIFFPredictorState` first.
- Risks: Strict `(cc % stride)` style checks can hard-fail malformed input; FP paths allocate temporary buffers per call; endian/swab handling is delicate and modifies `tif_postdecode` behavior.
- Study notes: Key concept is “predictor as middleware”: it does transform in working buffers, then delegates to parent codec methods.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_predict.h`
- Purpose: Declares predictor private API and the shared `TIFFPredictorState` layout.
- Important symbols/configuration: `TIFFPredictorState`, `TIFFEncodeDecodeMethod`, `TIFFPredictorInit()`, `TIFFPredictorCleanup()`.
- Dependencies: `tiffio.h`, `tiffiop.h`.
- Integration role: ABI contract requiring codecs to place `TIFFPredictorState` first in their private state so predictor code can cast `tif->tif_data`.
- Risks: Misordered state layout in a codec would break predictor hooking and likely crash.
- Study notes: This header explains why codec states like ZIP/PixarLog start with `TIFFPredictorState predict;`.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_read.c`
- Purpose: Core strip/tile read path, including raw reads, decode startup, scanline seeking, partial-strip loading, and user-supplied compressed-buffer decode.
- Important symbols/configuration: `TIFFReadScanline`, `TIFFReadEncodedStrip/Tile`, `TIFFFillStrip/Tile`, `TIFFStartStrip/Tile`, `TIFFReadFromUserBuffer`, `CHUNKY_STRIP_READ_SUPPORT`.
- Dependencies: TIFF directory geometry, codec hooks (`setupdecode`, `predecode`, `decoderow/strip/tile`, `postdecode`), bit reversal (`TIFFReverseBits`), mmap/unmapped I/O.
- Integration role: Bridges file I/O and codec decode logic while maintaining `tif_raw*` state and decode cursor semantics.
- Risks: Complex partial-read state (`tif_rawdataoff`, `tif_rawdataloaded`, `tif_rawcp`) can be fragile with codecs expecting full strip context; many overflow/size heuristics can truncate or reject unusual files.
- Study notes: Follow state transitions around `TIFFSeek()` and `TIFFStartStrip()/Tile()` to debug random-access decode issues.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_strip.c`
- Purpose: Strip indexing/counting and strip/scanline size calculations.
- Important symbols/configuration: `TIFFComputeStrip`, `TIFFNumberOfStrips`, `TIFFVStripSize64`, `TIFFStripSize64`, `TIFFScanlineSize64`, `TIFFRasterScanlineSize64`.
- Dependencies: TIFF directory fields, safe multiply/cast helpers, YCbCr subsampling tags.
- Integration role: Fundamental geometry/sizing utility for both read and write pipelines.
- Risks: Invalid `RowsPerStrip` or YCbCr subsampling yields hard errors; size math must stay overflow-safe.
- Study notes: YCbCr non-upsampled paths use different formulas than generic contig/separate sampling.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_swab.c`
- Purpose: Byte-swapping and bit-reversal primitives used across codecs and read/write postprocessing.
- Important symbols/configuration: `TIFFSwab*` family, `TIFFReverseBits`, `TIFFGetBitRevTable`, static `TIFFBitRevTable`.
- Dependencies: Basic C types, assertions on type sizes.
- Integration role: Central endian/fill-order normalization layer consumed by predictor/read/write/codec paths.
- Risks: Assumes 16/32/64-bit primitive widths; scalar loops may be hot for large buffers.
- Study notes: Fill-order reversal is table-driven and frequently applied in `tif_read.c`/`tif_write.c`.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_thunder.c`
- Purpose: Decoder for legacy ThunderScan 4-bit compression (`THUNDER_SUPPORT`).
- Important symbols/configuration: `ThunderDecode`, `ThunderDecodeRow`, codeword masks (`THUNDER_CODE`, `THUNDER_RUN`, delta modes), `SETPIXEL` nibble writer.
- Dependencies: TIFF raw input cursor (`tif_rawcp/tif_rawcc`), scanline size/image width metadata.
- Integration role: Registers a decode-only codec path (`tif_setupdecode`, `tif_decoderow`, `tif_decodestrip`).
- Risks: Strict 4-bit assumption; malformed streams can under/over-produce pixels (handled as error with zero-fill tail).
- Study notes: Encoding modes are mixed run-length + delta coding; decoder is a bytecode interpreter over 2-bit opcodes.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_tile.c`
- Purpose: Tile indexing/counting and tile size computations plus default tile dimension policy.
- Important symbols/configuration: `TIFFComputeTile`, `TIFFCheckTile`, `TIFFNumberOfTiles`, `TIFFTileRowSize64`, `TIFFVTileSize64`, `_TIFFDefaultTileSize`.
- Dependencies: Directory tile fields, safe multiply helpers, optional YCbCr subsampling logic.
- Integration role: Geometry backbone for tiled read/write operations.
- Risks: Zero/invalid tile dimensions or subsampling causes failures; overflow defenses depend on helper correctness.
- Study notes: Default tile size rounds to multiples of 16 per TIFF spec conventions.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_warning.c`
- Purpose: Warning handler registration and dispatch (global, extended, and per-TIFF-instance).
- Important symbols/configuration: `_TIFFwarningHandlerExt`, `TIFFSetWarningHandler*`, `TIFFWarning*`, `TIFFWarningExtR`.
- Dependencies: Global error/warn handler symbols and `TIFF` per-instance callback fields.
- Integration role: Common diagnostics surface used by all modules.
- Risks: Global handler mutation is process-wide and not synchronized here; callback chaining can duplicate output if multiple handlers are set.
- Study notes: `TIFFWarningExtR()` allows instance-level handler to short-circuit global handlers via `stop`.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_win32.c`
- Purpose: Win32 platform backend for file I/O, mapping, open APIs, and default alloc/memory/error hooks.
- Important symbols/configuration: `_tiffReadProc/_WriteProc/_SeekProc`, `_tiffMapProc`, `TIFFOpen*`, `TIFFFdOpen*`, handle conversion helpers.
- Dependencies: `windows.h`, CRT memory APIs, TIFF client-open plumbing.
- Integration role: Provides OS adapter layer used when building libtiff for Windows/Wine.
- Risks: Relies on HANDLE lower-32-bit interoperability assumption for `int` API compatibility; wide-char filename conversion allocation failure path appears to return before closing opened handle.
- Study notes: Read/write loops chunk at `0x80000000` to satisfy WinAPI 32-bit `DWORD` limits despite 64-bit `tmsize_t`.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_write.c`
- Purpose: Core scanline/strip/tile write pipeline, including raw/encoded write, strip growth, and append-to-file logic.
- Important symbols/configuration: `TIFFWriteScanline`, `TIFFWriteEncodedStrip/Tile`, `TIFFWriteRawStrip/Tile`, `TIFFWriteCheck`, `TIFFWriteBufferSetup`, `TIFFAppendToStrip`, `TIFFFlushData1`.
- Dependencies: Geometry helpers (`TIFFStripSize`, `TIFFTileSize`, `TIFFScanlineSize`), codec hooks (`setupencode/preencode/encode*/postencode`), bit reversal, directory strile arrays.
- Integration role: Write-side orchestrator that marshals input buffers through postdecode-swab/reverse and codec encode stages into strile storage.
- Risks: In-place rewrite fallback-to-EOF migration in `TIFFAppendToStrip()` is complex and easy to regress; source buffer is intentionally modified by swab/postdecode; dynamic strip growth unsupported for separate planes.
- Study notes: `TIFFWriteCheck()` “freezes” write-critical metadata and is the guardrail for consistent write state.

## FILE: `sources/gaming/wine/libs/tiff/libtiff/tif_zip.c`
- Purpose: Deflate codec implementation with zlib baseline and optional libdeflate fast path for whole strip/tile operations.
- Important symbols/configuration: `ZIPState`, state flags (`ZSTATE_INIT_*`), pseudo-tags `TIFFTAG_ZIPQUALITY` and `TIFFTAG_DEFLATE_SUBCODEC`, `ZIPDecode/Encode`, `TIFFInitZIP`.
- Dependencies: `zlib`, optional `libdeflate`, predictor module (`TIFFPredictorInit`), TIFF codec hook interface.
- Integration role: Registers compression/decompression hooks and predictor support; used by generic TIFF read/write flows.
- Risks: Mixed zlib/libdeflate mode selection adds behavior complexity; uses 32-bit zlib availability fields with clamping/chunk loops; `read_error` is sticky per strip/tile after first failure.
- Study notes: libdeflate path is intentionally restricted to full strile decode/encode; scanline/random-access scenarios fall back to zlib.

