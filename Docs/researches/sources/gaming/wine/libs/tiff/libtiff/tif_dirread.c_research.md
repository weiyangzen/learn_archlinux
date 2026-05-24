# Research: sources/gaming/wine/libs/tiff/libtiff/tif_dirread.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/tiff/libtiff/tif_dirread.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/tiff/libtiff/tif_dirread.c/chunk-e66fd665a046-00001-of-00002_research.md` |
| 2 | 262144-281847 | `Docs/researches/chunks/sources/gaming/wine/libs/tiff/libtiff/tif_dirread.c/chunk-e66fd665a046-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e66fd665a046-00001-of-00002`

## `tif_dirread.c` (chunk `e66fd665a046-00001-of-00002`) — Research Notes

### Purpose
Implements the core of LibTIFF directory (IFD) parsing and tag materialization for both Classic TIFF and BigTIFF. This chunk covers:
- typed tag value readers/converters (scalar + arrays),
- robust bounds/range/error handling,
- main directory read flow (`TIFFReadDirectory`),
- custom/EXIF/GPS directory read path,
- anti-loop directory tracking by offset/dir-number maps,
- strip/tile offset+bytecount loading/repair heuristics.

### Important Symbols / Configuration
- Error model: `enum TIFFReadDirEntryErr` (`Count`, `Type`, `Io`, `Range`, `Psdif`, `Sizesan`, `Alloc`), surfaced via `TIFFReadDirEntryOutputErr`.
- Size guards:
- `MAX_SIZE_TAG_DATA` (2,147,483,647) to cap tag payloads.
- `INITIAL_THRESHOLD`, `THRESHOLD_MULTIPLIER`, `MAX_THRESHOLD` for progressive realloc read.
- Endianness/format:
- `TIFF_SWAB` controls byte swapping.
- `TIFF_BIGTIFF` switches 32-bit vs 64-bit IFD layout/offset logic.
- `TIFFCvtIEEEFloatToNative` / `TIFFCvtIEEEDoubleToNative` for non-IEEE platforms.
- Key parsing entry points:
- `TIFFReadDirectory`, `TIFFReadCustomDirectory`, `TIFFReadEXIFDirectory`, `TIFFReadGPSDirectory`.
- Key helpers:
- `TIFFFetchDirectory`, `TIFFFetchNormalTag`, `TIFFFetchStripThing`,
- `EvaluateIFDdatasizeReading` + `CalcFinalIFDdatasizeReading`,
- `_TIFFCheckDirNumberAndOffset` (+ reverse lookup/remove helpers).

### Dependencies
- Heavy dependency on internal `tiffiop.h` runtime: allocation wrappers (`_TIFFmallocExt`, `_TIFFCheckMalloc`), I/O primitives (`SeekOK`, `ReadOK`, `TIFFReadFile`), tag registry (`tif_fields`, `_TIFFMergeFields`), and field setters (`TIFFSetField`).
- Uses TIFFHashSet API for IFD loop protection mappings.
- Uses many TIFF core computations (`TIFFNumberOfStrips`, `TIFFTileSize64`, `TIFFScanlineSize64`, `TIFFGetFileSize`, etc.).

### Integration Role
This file is the ingestion gate between on-disk IFD structures and in-memory `TIFFDirectory` state:
- normalizes varied on-disk types into expected C types with strict range checks,
- applies compatibility quirks (notably OJPEG behavior corrections),
- sets up strip/tile geometry and strile arrays for decode pipeline,
- records enough IFD data layout metadata to decide whether future in-place directory rewrite is safe.

### Risks / Fragile Areas
- Very high complexity and large switch trees in `TIFFFetchNormalTag` increase maintenance risk.
- Numeric conversion paths are safe-guarded but still sensitive to type/count mismatches and edge values.
- Compatibility hacks (OJPEG, missing/malformed tags, inferred bytecounts) improve tolerance but may mask malformed input semantics.
- Potential performance/memory pressure when large arrays are declared; mitigated by size/file checks, but behavior differs mapped vs streamed I/O.
- Partial chunk ends mid-function (`allocChoppedUpStripArrays` continuation missing), so strip-chopping completion logic not fully visible yet.

### Study Notes
- Next chunk should be read to complete:
- chopped-strip rewrite path (`allocChoppedUpStripArrays` tail),
- remaining strip/tile post-processing and any cleanup/finalization paths.
- For auditing, prioritize:
- `TIFFFetchNormalTag` case coverage,
- interactions of `EvaluateIFDdatasizeReading` with rewrite decisions,
- correctness of deferred strile loading (`TIFF_DEFERSTRILELOAD`) branches.

### Chunk 2: `chunk-e66fd665a046-00002-of-00002`

## `sources/gaming/wine/libs/tiff/libtiff/tif_dirread.c` (chunk `e66fd665a046-00002-of-00002`)

### Purpose
This chunk handles two related responsibilities in TIFF directory reading:

- **Strip/tile normalization (“chopping”)**: rewrites very large uncompressed strip layouts into smaller virtual strips for safer memory/runtime behavior.
- **Deferred/lazy strile metadata loading**: fetches strip/tile offsets and bytecounts on demand instead of eagerly loading full arrays.

### Important symbols and configuration
- `ChopUpSingleUncompressedStrip(TIFF *tif)`
- `TryChopUpUncompressedBigTiff(TIFF *tif)`
- `allocChoppedUpStripArrays(...)` (called, not defined in this chunk)
- `_TIFFPartialReadStripArray(...)`
- `_TIFFFetchStrileValue(...)`
- `_TIFFGetStrileOffsetOrByteCountValue(...)`
- `TIFFGetStrileOffset*`, `TIFFGetStrileByteCount*`
- `_TIFFFillStrilesInternal(...)`

Key flags/fields:
- `TIFF_STRIPCHOP`, `TIFF_ISTILED`
- `TIFF_DEFERSTRILELOAD`, `TIFF_LAZYSTRILELOAD`, `TIFF_CHOPPEDUPARRAYS`
- `td_stripoffset_p`, `td_stripbytecount_p`, `td_stripoffsetbyteallocsize`
- `td_stripoffset_entry`, `td_stripbytecount_entry`
- `td_nstrips`, `td_rowsperstrip`, `td_imagelength`, `td_planarconfig`, `td_photometric`

### Dependencies
- Size/layout helpers: `TIFFVTileSize64`, `TIFFVStripSize64`, `TIFFStripSize64`, `TIFFhowmany_32`
- File IO helpers: `SeekOK`, `TIFFReadFile`, `TIFFGetFileSize`
- Endianness conversion: `TIFFSwabShort`, `TIFFSwabLong`, `TIFFSwabLong8`
- Memory/error utilities: `_TIFFreallocExt`, `_TIFFfreeExt`, `TIFFErrorExtR`, `_TIFFmemset`
- YCbCr behavior: `isUpSampled(...)`

### Integration role
- Provides the **runtime accessor path** for strile metadata:
  - public APIs `TIFFGetStrileOffset*` / `TIFFGetStrileByteCount*`
  - internal lazy/deferred loading and partial page reads
- Acts as a **defensive adaptation layer** for problematic source files:
  - huge single-strip or >2GB strip layouts are split into manageable logical strips
  - reduces risk for 32-bit builds and large-memory allocations

### Risks and edge cases
- Potential suspicious line in `ChopUpSingleUncompressedStrip`: `offset = TIFFGetStrileByteCount(tif, 0);` appears semantically like it may have intended strip **offset**; verify against upstream/current libtiff behavior before changing.
- Large allocation pressure from very high `strile` indices is mitigated, but still a sensitive path (`realloc` growth, size_t limits).
- `_TIFFPartialReadStripArray` accepts non-standard `TIFF_SLONG8`; this improves compatibility but may mask malformed files.
- Use of `TIFF_NOSANITIZE_UNSIGNED_INT_OVERFLOW` helper indicates intentional arithmetic behavior around bounds checks; future refactors should preserve overflow assumptions carefully.
- Lazy/deferred state machine (`DEFERSTRILELOAD` + `LAZYSTRILELOAD` + chopped arrays) is subtle; incorrect flag transitions can cause stale/null arrays.

### Study notes
- Trace call flow from directory open/read into `_TIFFFillStrilesInternal` and then accessor calls to understand when arrays are fully loaded vs partially read.
- Review how `td_stripoffsetbyteallocsize` and sentinel `~0` initialization support sparse/lazy fetches.
- Compare strip-chop thresholds:
  - default strip target (`STRIP_SIZE_DEFAULT`) for normal chopping
  - fixed 512MB target in BigTIFF large-strip chopping
- Validate invariants expected before chopping: contiguous strips, uncompressed data, planar contiguous layout.
