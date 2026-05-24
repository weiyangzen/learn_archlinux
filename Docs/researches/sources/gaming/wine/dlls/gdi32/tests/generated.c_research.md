# Research: sources/gaming/wine/dlls/gdi32/tests/generated.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/gdi32/tests/generated.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/generated.c/chunk-fdea4f8a994e-00001-of-00002_research.md` |
| 2 | 262144-500179 | `Docs/researches/chunks/sources/gaming/wine/dlls/gdi32/tests/generated.c/chunk-fdea4f8a994e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fdea4f8a994e-00001-of-00002`

## `sources/gaming/wine/dlls/gdi32/tests/generated.c` (chunk 1/2)

**Purpose**
- Auto-generated Wine GDI32 ABI conformance test file (`tools/winapi/tests.dat` source).
- Verifies binary layout compatibility of Windows GDI-related types using compile-time assertions: size, alignment, field alignment, and field offsets.

**Important symbols / configuration**
- Core helper macros:
  - `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`
  - `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`
  - `TEST_TARGET_SIZE`, `TEST_TARGET_ALIGN`
  - `TEST_TYPE_SIGNED`, `TEST_TYPE_UNSIGNED`
- Alignment detection setup:
  - `_TYPE_ALIGNMENT` via compiler-specific `__alignof`/`__alignof__`.
  - `TYPE_ALIGNMENT` fallback wiring when available.
- Architecture split:
  - `#ifdef _WIN64` and `#else` contain separate expected layouts for pointer-size-sensitive types.
- Most checks are inside many `static void test_pack_*()` functions, one per type.

**Dependencies**
- Headers: `windows.h`, `wine/test.h`.
- Relies on Windows type definitions/macros (`FIELD_OFFSET`, `C_ASSERT`, GDI structs, EMR records, function pointer typedefs).
- Relies on compiler support for alignment intrinsics for full alignment coverage.

**Integration role**
- Acts as ABI guardrail for Wine’s `gdi32` compatibility layer.
- Covers broad GDI surface: bitmap headers, metafile/enhanced metafile records, font/logfont/text metrics, color space structs, pixel format descriptors, region/gradient structures, and pointer typedef families (`LP*`, `P*`).
- Ensures A/W variants and 32-bit vs 64-bit layouts remain Windows-compatible, critical for binary file parsing and API interop.

**Risks / fragility**
- Generated artifact: manual edits are expected to be overwritten.
- Huge repetitive surface area can hide semantic intent; failures may be noisy.
- If `TYPE_ALIGNMENT`/`_TYPE_ALIGNMENT` is unavailable, some alignment checks are effectively disabled.
- Architecture/compiler packing differences can trigger failures even when logic code is unchanged.
- This chunk is partial (ends mid-`#else` section), so call graph / test registration is not visible here.

**Study notes**
- Treat this file as declarative ABI spec, not behavioral logic.
- Prioritize reading by type families:
  - packed legacy/file structs (`BITMAPFILEHEADER`, `METAHEADER` with pack 2),
  - variable-tail records (`Data`, `RgnData`, `Buffer`),
  - ANSI/Unicode pairs (`*A`/`*W`),
  - pointer wrappers (`LP*`, `P*`) and target-size assertions.
- Key insight from visible part: `_WIN64` primarily changes pointer/function-pointer sizes and struct totals; many fixed-field record layouts remain 4-byte aligned and offset-stable.

### Chunk 2: `chunk-fdea4f8a994e-00002-of-00002`

## CHUNK: `sources/gaming/wine/dlls/gdi32/tests/generated.c` (partial, bytes `262144-500179`)

### Purpose
This chunk is the bulk of an auto-generated ABI conformance test matrix for Win32 GDI types.  
It validates `sizeof`, alignment, field offsets, and pointer-target layout for many structures used by GDI, EMF/metafile records, bitmap/font/text metrics, and OpenGL pixel format descriptors.

### Important symbols / configuration
- Repeating test functions: `test_pack_<TYPE>()` for hundreds of types.
- Assertion macros (defined elsewhere in file/test framework):  
  `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_SIZE`, `TEST_FIELD_ALIGN`, `TEST_FIELD_OFFSET`, `TEST_TARGET_SIZE`, `TEST_TARGET_ALIGN`, `TEST_TYPE_SIGNED`.
- Major type families covered in this chunk:
  - `EMR*` / `ENHMETA*` records (enhanced metafile ABI).
  - Font/text structs: `LOGFONT*`, `ENUMLOGFONT*`, `EXTLOGFONT*`, `TEXTMETRIC*`, `OUTLINETEXTMETRIC*`, `NEWTEXTMETRIC*`.
  - Bitmap/color structs: `BITMAP*`, `RGBQUAD`, `RGBTRIPLE`, `LOGCOLORSPACE*`, `COLORADJUSTMENT`.
  - Region/geometry/math structs: `RGNDATA*`, `TRIVERTEX`, `POINTFX`, `MAT2`, `XFORM`.
  - Pointer aliases: many `LP*`, `P*`, `PEMR*` checks asserting pointer size and pointee layout.
- Platform guard visible: `#endif /* _WIN64 */` before the final `test_pack()` dispatch indicates architecture-specific sections exist outside this chunk.

### Dependencies
- Depends on Windows GDI type definitions (`wingdi.h`/related headers in Wine/MinGW include chain).
- Depends on Wine test harness (`START_TEST`, assertion macros, `ok`-style infra indirectly).
- No runtime external services; entirely compile-time type info + runtime assertions.

### Integration role
- `test_pack()` centrally invokes every `test_pack_<TYPE>()`.
- `START_TEST(generated)` runs `test_pack()` as the test entrypoint.
- Serves as a regression safety net for binary layout compatibility between Wine and Windows ABI expectations (especially serialization-sensitive EMF/metafile and font metrics structures).

### Risks / maintenance concerns
- Generated file risk: manual edits are likely to be overwritten by regeneration.
- High sensitivity to packing/alignment changes across compilers/architectures; false positives can appear if headers or packing pragmas drift.
- Many pointer tests assert size `4` in this view; behavior differs on 64-bit paths gated elsewhere, so partial reading can mislead if architecture context is ignored.
- Coverage is structural only; does not validate semantic behavior of APIs.

### Study notes
- Read this as a declarative ABI spec, not hand-written logic.
- Start from grouped families (`EMR*`, font metrics, bitmap/color) to understand which subsystem ABI is being guarded.
- For debugging failures, focus on the first mismatch in `TYPE/field/offset`; downstream failures often cascade from one packing change.
- If extending GDI type support, update generator inputs rather than patching this file directly.
