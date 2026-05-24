# Research: sources/gaming/wine/libs/tiff/libtiff/tif_dumpmode.c

Source group: `group-020193-48d67da61fd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tiff/libtiff/tif_dirwrite.c`

- **Purpose:** Core IFD (directory) writer for libtiff: creates, checkpoints, rewrites, links, and serializes TIFF/BigTIFF directories and tag payloads.
- **Important symbols/configuration:** `TIFFWriteDirectory*`, `TIFFRewriteDirectory*`, `TIFFWriteDirectorySec`, `TIFFLinkDirectory`, `_TIFFRewriteField`; `td_deferstrilearraywriting`; `TIFF_BIGTIFF`, `TIFF_SWAB`, `TIFF_INSUBIFD`; per-type helpers `TIFFWriteDirectoryTagChecked*`.
- **Key implementation pattern:** Two-pass write in `TIFFWriteDirectorySec`: pass 1 counts tags and total external data bytes (`td_dirdatasize_write`), pass 2 writes entries/data with computed offsets.
- **Type/size handling:** Strong classic-vs-BigTIFF branching, overflow checks, even-byte alignment, SHORT/LONG/LONG8 selection logic for strile arrays (`WriteAsLong4/Long8`, compression-aware heuristics).
- **Special logic:** Deferred strip/tile arrays (dummy entry then later rewrite), SubIFD chaining, OJPEG strip-offset tolerance, rational conversion (`DoubleToRational`, `DoubleToSrational`, Euclidean/continued-fraction approach).
- **Dependencies:** `tiffiop.h` internals, low-level IO (`SeekOK`, `ReadOK`, `WriteOK`, `TIFFSeekFile`), memory allocators (`_TIFFmallocExt/_TIFFfreeExt`), byte-swap helpers, directory-list loop checks.
- **Integration role:** This is the write-side backbone used by high-level `TIFFSetField`/`TIFFWriteDirectory` workflows and by late in-place field updates via `_TIFFRewriteField`.
- **Risks:** High state complexity across many flags; in-place swabbing of provided arrays can mutate caller-backed buffers; rewrite path intentionally leaks old IFD space; deferred-strile correctness depends on strict call ordering; many cast/downcast paths require continuous fuzz/regression coverage.
- **Study notes:** Track lifecycle by scenario: new IFD, overwrite-in-place, rewrite-to-EOF, deferred strile arrays, SubIFD writes, and custom tag serialization by datatype.

---

### `sources/gaming/wine/libs/tiff/libtiff/tif_dumpmode.c`

- **Purpose:** Implements “null” compression (raw passthrough) encode/decode/seek hooks.
- **Important symbols/configuration:** `TIFFInitDumpMode`, `DumpModeEncode`, `DumpModeDecode`, `DumpModeSeek`, `DumpFixupTags`.
- **Behavior:** Encode copies input into raw buffer and flushes with `TIFFFlushData1`; decode copies from raw buffer to client buffer with size guard; seek advances raw pointers by `nrows * scanlinesize`.
- **Dependencies:** `tiffiop.h` buffer fields (`tif_rawcp`, `tif_rawcc`, `tif_rawdatasize`, `tif_scanlinesize`) and flush routine.
- **Integration role:** Baseline codec wiring for uncompressed data path; used through generic codec function pointers.
- **Risks:** `DumpModeSeek` has no explicit bounds checks (relies on caller discipline); assert-based assumptions (`n > 0`) can hard-fail in debug builds if buffer invariants are broken.
- **Study notes:** Good reference for minimal codec contract in libtiff (setup, row/tile/strip hooks, flush interaction).

---

### `sources/gaming/wine/libs/tiff/libtiff/tif_error.c`

- **Purpose:** Central error dispatch layer with global and per-instance handler support.
- **Important symbols/configuration:** `_TIFFerrorHandler`, `_TIFFerrorHandlerExt`, `TIFFSetErrorHandler`, `TIFFSetErrorHandlerExt`, `TIFFError`, `TIFFErrorExt`, `_TIFFErrorEarly`, `TIFFErrorExtR`.
- **Behavior:** Emits to legacy global handler, extended handler, and optionally per-open/per-TIFF callbacks; `_TIFFErrorEarly` and `TIFFErrorExtR` support a “stop propagation” return code from custom handlers.
- **Dependencies:** `tiffiop.h` types (`TIFF`, `TIFFOpenOptions`, handler typedefs) and varargs.
- **Integration role:** Shared diagnostics path used throughout codecs and directory IO; enables embedding applications to intercept/suppress/route errors.
- **Risks:** Global handlers are process-wide mutable state; mixed global + per-instance callbacks can duplicate reporting if not coordinated by host application.
- **Study notes:** Important for debugging behavior differences between default CLI tools and embedded consumers with custom handlers.

---

### `sources/gaming/wine/libs/tiff/libtiff/tif_fax3.c`

- **Purpose:** Full CCITT fax codec implementation (G3 1D/2D, G4, RLE/RLEW) for TIFF compressions 2, 3, 4, 32771.
- **Important symbols/configuration:** `Fax3BaseState`, `Fax3CodecState`; decode/encode entry points (`Fax3Decode1D/2D`, `Fax4Decode`, `Fax3Encode`, `Fax4Encode`); init functions (`TIFFInitCCITTFax3/4/RLE/RLEW`); tag hooks (`Fax3VSetField`, `Fax3VGetField`, `Fax3PrintDir`).
- **Key mechanics:** Macro-driven bitstream parser (`t4.h` tables/macros), run-length arrays for current/reference rows, fill callback `_TIFFFax3fillruns`, EOL/EOFB handling, alignment modes, 2D K-parameter logic based on Y resolution.
- **Dependencies:** `tiffiop.h`, `tif_fax3.h`, `t4.h` Huffman tables/expand macros, libtiff field merge/tag infrastructure, raw buffer IO primitives.
- **Integration role:** Registers codec-specific fields/options and overrides core method pointers for setup, pre/post encode/decode, cleanup, directory printing.
- **Risks:** Macro-heavy control flow is hard to audit; malformed input handling is complex; repeated-error loop protection relies on `EOF_REACHED_COUNT_THRESHOLD`; pointer arithmetic/alignment paths are performance-oriented and sensitive to invariants.
- **Notable code risk:** `TIFFInitCCITTFax3` returns `01` in failure `else` branch (numeric value `1`), which appears to report success on init failure.
- **Study notes:** To reason correctly, read this file together with `t4.h` macro bodies (`SYNC_EOL`, `EXPAND1D/2D`, bit readers) since core decode semantics are split across files.

