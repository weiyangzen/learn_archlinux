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
