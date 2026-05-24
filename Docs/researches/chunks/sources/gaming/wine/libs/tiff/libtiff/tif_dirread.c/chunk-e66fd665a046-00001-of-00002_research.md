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
