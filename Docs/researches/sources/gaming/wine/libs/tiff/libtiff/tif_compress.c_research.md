# Research: sources/gaming/wine/libs/tiff/libtiff/tif_compress.c

Source group: `group-020192-4ac067a642da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/tiff/libtiff/t4.h`

- **Purpose**: Defines CCITT T.4 1D fax Huffman code tables and status codes used by Group 3/4 fax decoding/encoding paths.
- **Important symbols/config**:
  - `tableentry { length, code, runlen }`.
  - `EOL`, `G3CODE_EOL`, `G3CODE_INVALID`, `G3CODE_EOF`, `G3CODE_INCOMP`.
  - `TIFFFaxWhiteCodes[]`, `TIFFFaxBlackCodes[]` compiled in when `G3CODES` is defined; otherwise extern declarations.
- **Dependencies**: Consumed by fax codec/state-generation code (comment references `mkg3states.c`).
- **Integration role**: Canonical low-level mapping between bit patterns and run lengths for bilevel fax compression.
- **Risks**:
  - Table ordering/index assumptions are strict; any reorder breaks decoder logic.
  - `G3CODE_INVALID` entries are dual-purpose (state generation), easy to misuse in runtime logic.
- **Study notes**: Run lengths include terminating and makeup codes up to 2560 and EOL/invalid sentinels; this file is data-heavy but foundational.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_aux.c`

- **Purpose**: Misc utility/safety routines: checked multiplication/allocation, default-tag synthesis, numeric clamping, safe seek.
- **Important symbols/config**:
  - Overflow guards: `_TIFFMultiply32`, `_TIFFMultiply64`, `_TIFFMultiplySSize`, `_TIFFCastUInt64ToSSize`.
  - Safe alloc wrappers: `_TIFFCheckRealloc`, `_TIFFCheckMalloc`.
  - Lazy default generators: `TIFFDefaultTransferFunction`, `TIFFDefaultRefBlackWhite`.
  - Defaulted tag access: `TIFFVGetFieldDefaulted`, `TIFFGetFieldDefaulted`.
  - Clamp helpers: `_TIFFClampDoubleToFloat`, `_TIFFClampDoubleToUInt32`.
  - `_TIFFSeekOK` adds offset sanity check.
- **Dependencies**: `tif_predict.h`, `tiffiop.h`, math/float libs; touches `TIFFDirectory` and predictor plugin state.
- **Integration role**: Shared defensive layer used by tag I/O and memory management across libtiff.
- **Risks**:
  - `TIFFVGetFieldDefaulted` relies on strict varargs calling conventions; caller mismatch is dangerous.
  - TransferFunction generation can be huge; mitigated by explicit `bitspersample > 24` refusal (DoS guard).
  - Some defaults are policy decisions (e.g., D50 white point) and may differ from strict spec expectations.
- **Study notes**: Good place to understand libtiff hardening work (overflow checks, NaN handling, huge-seek constraints).

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_close.c`

- **Purpose**: Object teardown and file close flow.
- **Important symbols/config**:
  - `TIFFCleanup`: flush (if writable), free directory/resources, unmap file, release custom fields/clientinfo.
  - `_TIFFCleanupIFDOffsetAndNumberMaps`: destroys IFD loop-detection hash sets.
  - `TIFFClose`: preserves close proc/handle, calls `TIFFCleanup`, then closes client handle.
- **Dependencies**: `tiffiop.h`, `TIFFFlush`, `TIFFFreeDirectory`, hashset destroy, map/unmap helpers.
- **Integration role**: Final lifecycle endpoint; prevents leaks and stale state across repeated opens.
- **Risks**:
  - Complex ownership around anonymous/custom fields; code comments warn about freeing array heads incorrectly.
  - Emits warning if `tif_cur_cumulated_mem_alloc != 0`, indicating potential accounting mismatch/leak.
- **Study notes**: Cleanup order matters: internal state first, external file descriptor last.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_codec.c`

- **Purpose**: Built-in codec registry and “not configured” behavior wiring.
- **Important symbols/config**:
  - Compile-time feature gates (`LZW_SUPPORT`, `JPEG_SUPPORT`, etc.) map missing init funcs to `NotConfigured`.
  - `_TIFFBuiltinCODECS[]` maps compression scheme IDs to init functions.
  - `NotConfigured` installs failure handlers (`tif_fixuptags`, `tif_setupdecode/encode`) without immediate hard failure.
  - `TIFFIsCODECConfigured` checks if scheme exists and is not the `NotConfigured` stub.
- **Dependencies**: `tiffiop.h`, `TIFFFindCODEC`, error reporting.
- **Integration role**: Bridges build configuration to runtime codec availability and user-visible diagnostics.
- **Risks**:
  - Opening files with unsupported compression is intentionally permissive; decoding later fails when paths are used.
  - Runtime behavior depends heavily on compile flags; portability/testing matrix is broad.
- **Study notes**: This file defines capability semantics; `TIFFIsCODECConfigured` is the key query API.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_compress.c`

- **Purpose**: Default compression state machine, codec lookup/registration, configured-codec enumeration.
- **Important symbols/config**:
  - Default “not implemented” handlers: `_TIFFNoRow/Strip/TileEncode/Decode`, `_TIFFNoSeek`, `_TIFFNoPreCode`.
  - `_TIFFSetDefaultCompressionState` initializes function pointers and flags.
  - `TIFFSetCompressionScheme` resets defaults then calls codec init if found.
  - Dynamic registry: `TIFFRegisterCODEC`, `TIFFUnRegisterCODEC`, linked list `registeredCODECS`.
  - Discovery: `TIFFFindCODEC`, `TIFFGetConfiguredCODECs`.
- **Dependencies**: `tiffiop.h`, builtin codec table from `tif_codec.c`, memory alloc wrappers.
- **Integration role**: Central dispatch layer between TIFF directory compression tag and actual encode/decode callbacks.
- **Risks**:
  - Global mutable codec registry is process-wide and not obviously synchronized (thread-safety concern).
  - `TIFFRegisterCODEC` copies `name` with `strcpy` into allocated tail buffer; safe only because allocation is sized from `strlen(name)+1`.
- **Study notes**: Compression behavior is function-pointer-driven; understanding this file is key to adding custom codecs.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_config.h`

- **Purpose**: Generated build configuration header controlling feature flags, platform traits, formatting macros.
- **Important symbols/config**:
  - Enabled: `CCITT_SUPPORT`, `CHECK_JPEG_YCBCR_SUBSAMPLING`, `USE_WIN32_FILEIO`, `_FILE_OFFSET_BITS 64`.
  - Disabled in this snapshot: `LERC_SUPPORT`, `LZMA_SUPPORT`, `WEBP_SUPPORT`, `ZSTD_SUPPORT`, `DEFER_STRILE_LOAD`, etc.
  - Platform sizing: `SIZEOF_SIZE_T` via `_WIN64`, `TIFF_SSIZE_FORMAT`/`TIFF_SIZE_FORMAT`.
  - Limits/defaults: `STRIP_SIZE_DEFAULT`, `TIFF_MAX_DIR_COUNT`.
- **Dependencies**: Includes `tiffconf.h`; consumed across libtiff compile units.
- **Integration role**: Compile-time contract that determines codec availability and ABI-sensitive behavior.
- **Risks**:
  - Mismatch between generated config and actual target platform/toolchain can cause subtle ABI/runtime issues.
  - `USE_WIN32_FILEIO` and mixed `HAVE_*` toggles imply environment-specific code paths must be tested.
- **Study notes**: Treat as authoritative for what this build of libtiff can actually do.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_dir.c`

- **Purpose**: Core directory/tag set/get logic, directory lifecycle, IFD navigation (main IFDs + SubIFDs), unlink operations.
- **Important symbols/config**:
  - Memory helpers for tag arrays (`_TIFFset*Array*` family), `setExtraSamples`, `countInkNamesString`.
  - Tag mutation engine: `_TIFFVSetField` with extensive per-tag validation and side-effects.
  - Tag read engine: `_TIFFVGetField`; public wrappers `TIFFSetField/TIFFGetField`, varargs variants.
  - Directory lifecycle: `TIFFFreeDirectory`, `TIFFDefaultDirectory`, `TIFFCreateDirectory`, custom/EXIF/GPS directory creation.
  - IFD traversal: `TIFFAdvanceDirectory`, `TIFFNumberOfDirectories`, `TIFFSetDirectory`, `TIFFSetSubDirectory`, `TIFFUnlinkDirectory`.
  - Loop defenses via `_TIFFCheckDirNumberAndOffset` and offset/number maps.
- **Dependencies**: `tiffiop.h`, tag metadata from `tif_dirinfo.c`, compression setup (`TIFFSetCompressionScheme`), strile filler.
- **Integration role**: Main stateful heart of libtiff metadata handling; coordinates validation, defaults, codec constraints, and on-file directory linkage.
- **Risks**:
  - Heavy varargs use: type/count mismatch by callers can corrupt state.
  - Complex side-effect coupling (e.g., `SamplesPerPixel` invalidating transfer functions/min/max sample arrays).
  - Large/hostile files: many overflow/loop checks exist, but this remains a high-risk parser surface.
  - Special-case legacy hacks (Corel `ExtraSamples=999`, DotRange exception) increase maintenance complexity.
- **Study notes**: For behavior debugging, trace: `TIFFSetField` → `_TIFFVSetField` → field bits/dirty flags; for traversal issues, trace `TIFFAdvanceDirectory`.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_dir.h`

- **Purpose**: Internal directory structures, field-bit system, and private directory API declarations.
- **Important symbols/config**:
  - `TIFFDirEntry` (on-file IFD entry abstraction supporting ClassicTIFF/BigTIFF).
  - `TIFFDirectory` (in-memory directory state, strile arrays, custom values, bookkeeping).
  - Field bit constants (`FIELD_*`), bit macros (`TIFFFieldSet`, `TIFFSetFieldBit`, `TIFFClrFieldBit`).
  - `TIFFSetGetFieldType` enum defining varargs ABI contracts.
  - Private APIs for field setup/merge/find and IFD loop map management.
- **Dependencies**: `tiff.h`, `tiffio.h`; included broadly by libtiff internals.
- **Integration role**: Shared schema defining how all directory/tag code communicates and tracks state.
- **Risks**:
  - ABI-like coupling: enum/type changes ripple into set/get logic and compatibility interfaces.
  - `td_fieldsset` size (`FIELDSET_ITEMS`) bounds bit-space; incorrect new field-bit assignment can collide.
- **Study notes**: This header is the data model; understanding it makes `tif_dir.c` and `tif_dirinfo.c` much easier to follow.

---

## `sources/gaming/wine/libs/tiff/libtiff/tif_dirinfo.c`

- **Purpose**: Tag metadata registry (core TIFF + EXIF + GPS), field lookup/merge utilities, type-size helpers, codec-tag validity checks.
- **Important symbols/config**:
  - Static field tables: `tiffFields[]`, `exifFields[]`, `gpsFields[]`, wrapped by `TIFFFieldArray`s.
  - Lookup and merge: `_TIFFSetupFields`, `_TIFFMergeFields`, `TIFFFindField`, `TIFFFieldWithTag/Name`.
  - Anonymous tag support: `_TIFFFindOrRegisterField`, `_TIFFCreateAnonField`.
  - Size helpers: `TIFFDataWidth`, `TIFFFieldSetGetSize`, `TIFFFieldSetGetCountSize`.
  - Legacy compatibility path: `TIFFMergeFieldInfo`, `_TIFFSetGetType`.
  - Codec gating: `_TIFFCheckFieldIsValidForCodec`.
- **Dependencies**: `tiffiop.h`, stdlib (`qsort`, `bsearch`), compression config via `TIFFIsCODECConfigured`.
- **Integration role**: Authoritative dictionary driving tag parsing/validation and varargs marshaling behavior across library.
- **Risks**:
  - Table correctness is critical; wrong `set_get_field_type` or counts cause hard-to-diagnose varargs bugs.
  - Comments indicate intentional Rational/float/double compatibility compromises; precision behavior can vary by tag family.
  - Global field list + codec-specific validity logic can fail in mixed-codec multi-image workflows if assumptions break.
- **Study notes**: Start here when adding/changing tags; then verify impacts in `_TIFFVSetField/_TIFFVGetField` and writer/reader code paths.

