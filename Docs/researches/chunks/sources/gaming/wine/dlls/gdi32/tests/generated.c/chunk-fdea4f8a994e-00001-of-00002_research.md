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
