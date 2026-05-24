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
