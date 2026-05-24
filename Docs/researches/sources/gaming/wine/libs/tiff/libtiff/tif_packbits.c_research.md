# Research: sources/gaming/wine/libs/tiff/libtiff/tif_packbits.c

Source group: `group-020195-2544ca748e67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tiff/libtiff/tif_jpeg.c`
- **Purpose:** Full JPEG-in-TIFF codec bridge for libtiff, handling both decode and encode paths per TIFF Tech Note #2 (not baseline TIFF 6.0 JPEG rules), plus TIFF pseudo-tags (`JPEGTABLES`, quality, color mode, table mode).
- **Important symbols/config:** `JPEGState`, `JPEGOtherSettings`, `TIFFInitJPEG()`, `JPEGSetupDecode/Encode`, `JPEGPreDecode/PreEncode`, `JPEGDecode/JPEGDecodeRaw`, `JPEGEncode/JPEGEncodeRaw`, `JPEGCleanup`; compile-time switches like `JPEG_SUPPORT`, `HAVE_JPEGTURBO_DUAL_MODE_8_12`, `JPEG_LIB_MK1`, `CHECK_JPEG_YCBCR_SUBSAMPLING`.
- **Dependencies:** libjpeg API (`jpeglib.h`, `jerror.h`) with version/ABI conditionals; libtiff internals (`tiffiop.h`, strip/tile IO, tag methods, memory wrappers `_TIFFmallocExt/_TIFFfreeExt`).
- **Integration role:** Registers codec methods and tag hooks into `TIFF` object, manages destination/source managers for raw strip/tile buffers and `JPEGTables`, supports automatic mode switching (including 8/12-bit dual-mode reinit), and updates strip/tile size behavior via upsampling flags.
- **Risks/guards:** Heavy complexity and many mode branches; uses `setjmp/longjmp` error unwinding; explicit protections against pathological progressive scan counts (`LIBTIFF_JPEG_MAX_ALLOWED_SCAN_NUMBER`) and excessive libjpeg memory use (with env overrides); strict dimension/component/sampling validation to avoid overreads/overwrite; warning-compatible handling of non-compliant streams.
- **Study notes:** Focus on lifecycle transitions (`Init -> Setup -> Pre -> Decode/Encode -> Post -> Cleanup`), raw vs scanline interfaces for subsampled YCbCr, and how pseudo-tags alter both codestream behavior and exposed TIFF semantics.

## `sources/gaming/wine/libs/tiff/libtiff/tif_luv.c`
- **Purpose:** Implements SGILog/SGILog24 (LogLuv) HDR compression/decompression, including conversion between encoded luminance/chroma representations and user-facing FLOAT/16-bit/8-bit/RAW formats.
- **Important symbols/config:** `LogLuvState`, `TIFFInitSGILog()`, `LogLuvSetupDecode/Encode`, `LogL16Decode/Encode`, `LogLuvDecode24/32`, conversion core (`LogL16toY`, `LogL16fromY`, `LogLuv24toXYZ`, `LogLuv32fromXYZ`, `uv_encode/uv_decode`), pseudo-tags `TIFFTAG_SGILOGDATAFMT` and `TIFFTAG_SGILOGENCODE`.
- **Dependencies:** `uvcode.h` lookup tables for chroma indexing, math/time libs for log/exp/dither RNG, libtiff tag/method plumbing and allocation helpers.
- **Integration role:** Hooks custom field getters/setters, chooses codec functions from photometric/compression + pseudo-tag data format, allocates translation buffers, and normalizes output TIFF tag values on close for consistent on-disk representation.
- **Risks/guards:** Conversion math and gamut mapping are nuanced; possible quantization/dithering differences; strict format compatibility checks (photometric, planar config, samples per pixel); translation-buffer sizing depends on strip/tile dimensions and guarded via `_TIFFMultiplySSize`.
- **Study notes:** Understand two encodings (32-bit SGILog vs 24-bit SGILog24), where random dithering affects reproducibility, and how VSetField mutates BitsPerSample/SampleFormat to match chosen application I/O format.

## `sources/gaming/wine/libs/tiff/libtiff/tif_lzw.c`
- **Purpose:** LZW codec for TIFF with predictor integration, including modern decode path, compatibility decode path for legacy bit ordering, and optional encode path.
- **Important symbols/config:** `LZWCodecState`, `code_t`, `hash_t`, constants (`CODE_CLEAR`, `CODE_EOI`, `BITS_MIN/MAX`, `CSIZE`, `HSIZE`), `LZWDecode`, `LZWDecodeCompat`, `LZWEncode`, `LZWPostEncode`, `TIFFInitLZW`; compile guards `LZW_SUPPORT`, `LZW_COMPAT`, `LZW_READ_ONLY`.
- **Dependencies:** `tif_predict.h` predictor layer, libtiff raw buffer/strip APIs, custom memory allocators, endian/word-size macros for fast bit extraction.
- **Integration role:** Installs row/strip/tile codec handlers, initializes predictor, manages persistent dictionary state across partial decode calls, and supports robust restart behavior when output buffers are chunked.
- **Risks/guards:** Historically fragile format corner cases; extensive checks for invalid codes/table corruption/EOI absence; decode fills remaining output with zeros on error and marks strip as failed (`read_error`) to prevent unsafe continued reads.
- **Study notes:** Key to read with state-machine mindset: code-table growth, bit-width transitions, CLEAR handling, and compatibility path differences; encoding uses adaptive table reset based on compression ratio.

## `sources/gaming/wine/libs/tiff/libtiff/tif_next.c`
- **Purpose:** Decoder for NeXT 2-bit grayscale compression.
- **Important symbols/config:** `NeXTDecode`, `NeXTPreDecode`, macro `SETPIXEL`, token types `LITERALROW`, `LITERALSPAN`, run-mode decoding.
- **Dependencies:** libtiff scanline/tile metadata (`tif_scanlinesize`, width tags) and raw compressed byte stream buffers.
- **Integration role:** Simple codec registration (`TIFFInitNeXT`) wiring predecode and decode handlers for row/strip/tile paths.
- **Risks/guards:** Rejects unsupported `BitsPerSample != 2`; checks run/literal boundaries against row size and image width to avoid overrun; errors on truncated data.
- **Study notes:** Compact but format-specific decoder; good reference for minimal codec integration pattern in libtiff.

## `sources/gaming/wine/libs/tiff/libtiff/tif_open.c`
- **Purpose:** Core TIFF handle open/init path (`TIFFClientOpenExt`) plus open options, mode parsing, header read/write (ClassicTIFF/BigTIFF), file flag behavior, and memory-allocation limit enforcement.
- **Important symbols/config:** `TIFFOpenOptions*` API setters, `_TIFFgetMode`, `_TIFFmallocExt/_TIFFcallocExt/_TIFFreallocExt/_TIFFfreeExt`, `LEADING_AREA_TO_STORE_ALLOC_SIZE`, open-mode flags (`b/l/B/L/H/M/m/C/c/h/8/D/O`), `TIFFClientOpenExt`.
- **Dependencies:** client-provided IO callbacks, libtiff directory/header routines (`TIFFDefaultDirectory`, `TIFFReadDirectory`), byte-swap helpers, global allocator wrappers.
- **Integration role:** Constructs and configures `TIFF` struct, installs callback procedures and policy limits, controls mapped IO and deferred strile loading behavior, and initializes first directory state for read/write flows.
- **Risks/guards:** Critical security surface for allocation controls; tracks cumulative allocation by storing size metadata before pointers; validates magic/version/BigTIFF fields; has strict null-callback checks and early error paths.
- **Study notes:** Central for understanding libtiff object lifecycle and policy knobs; memory-limit logic here influences all `_Ext` allocations across codecs.

## `sources/gaming/wine/libs/tiff/libtiff/tif_packbits.c`
- **Purpose:** PackBits compression/decompression codec with optional encode support.
- **Important symbols/config:** `PackBitsDecode`, `PackBitsEncode`, `PackBitsEncodeChunk`, pre/post encode allocation (`PackBitsPreEncode`, `PackBitsPostEncode`), compile guard `PACKBITS_READ_ONLY`.
- **Dependencies:** libtiff raw buffer management (`tif_rawcp/rawcc/rawdatasize`, `TIFFFlushData1`) and row-size helpers for strip/tile chunking.
- **Integration role:** Registers row/strip/tile decoder always; encoder registration conditional. Encoding chunk path enforces row-boundary confinement so runs don’t span rows (important for scanline interoperability).
- **Risks/guards:** Decode handles malformed/truncated streams with warnings, truncates to prevent overruns, and hard-fails with zero-fill if output remains short; encode path relies on careful flush/slop handling around literal runs.
- **Study notes:** Good example of classic RLE state machine (`BASE/LITERAL/RUN/LITERAL_RUN`) and pragmatic safety behavior in legacy TIFF codecs.

