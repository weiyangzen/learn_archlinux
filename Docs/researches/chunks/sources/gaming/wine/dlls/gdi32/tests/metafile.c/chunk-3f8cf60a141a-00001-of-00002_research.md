## `sources/gaming/wine/dlls/gdi32/tests/metafile.c` (CHUNK `chunk-3f8cf60a141a-00001-of-00002`)

### Purpose
This chunk is the first half of Wine’s `gdi32` metafile test suite.  
It validates Win32 metafile/enhanced metafile behavior by:
- Recording GDI operations into WMF/EMF.
- Enumerating and replaying records.
- Verifying DC state transitions (`SaveDC`/`RestoreDC`, map/world transforms, selected objects).
- Byte-comparing produced metafiles against expected golden byte arrays.

### Important symbols and configuration
- Global state:
  - `orig_lf`, `emr_processed`, `LINE_X`, `LINE_Y`.
  - Dynamic proc pointers: `pGetRelAbs`, `pSetRelAbs`, `pSetDCBrushColor`, `pSetDCPenColor` (`init_function_pointers` loads from `gdi32.dll`).
- Core validation callbacks:
  - `eto_emf_enum_proc`, `eto_scale_enum_proc`, `savedc_emf_enum_proc`, `pattern_brush_emf_enum_proc`, `check_mf_records`.
- Core test helpers:
  - `compare_mf_bits`, `compare_mf_disk_bits`, `compare_emf_bits`, `match_emf_record`.
  - Debug dump utilities: `dump_mf_bits`, `dump_emf_bits`, `dump_emf_records`, `dump_emf_record`, `dump_EMREXTTEXTOUT`.
- Key tests in this chunk:
  - Text output/scale/state tests: `test_ExtTextOut`, `test_ExtTextOutScale`, `test_SaveDC`, `test_mf_SaveDC`.
  - File I/O and handle semantics: `test_metafile_file`, `test_enhmetafile_file`, `test_CopyMetaFile`, `test_SetMetaFileBits`.
  - Object/select/palette/brush tests: `test_mf_select`, `test_emf_select`, `test_mf_palette`, `test_emf_palette`, `test_mf_DCBrush`, `test_emf_DCBrush`, pattern brush tests.
  - Blit and pixel behavior: `test_emf_BitBlt`, `test_mf_blit`, `test_emf_blit`, `test_emf_mask_blit`, `test_mf_SetPixel`, `test_emf_SetPixel`.
- Large golden constants:
  - Many `MF_*` / `EMF_*` byte arrays define expected serialized records for strict comparison.

### Dependencies
- Headers: `wine/test.h`, `winbase.h`, `wingdi.h`, `winuser.h`, `winerror.h`.
- Runtime APIs: broad Win32 GDI/DC/metafile surface (`CreateMetaFile`, `CreateEnhMetaFile`, `EnumMetaFile`, `EnumEnhMetaFile`, `GetEnhMetaFileBits`, `SetWorldTransform`, `BitBlt`/`StretchBlt`/`MaskBlt`/`PlgBlt`, palette APIs, etc.).
- Uses Wine test framework macros: `ok`, `trace`, `todo_wine`, `win_skip`, `broken`.

### Integration role
This file acts as a behavioral compatibility contract for Wine’s GDI metafile implementation (`mfdrv` + EMF paths).  
It catches regressions in:
- Record encoding format.
- State persistence/restoration.
- Cross-API interactions (font/text output, brush/pen stock objects, palettes, blits).
- Windows-version quirks (explicit allowances for NT4/Win9x/Win10 variations).

### Risks and fragility points
- **High brittleness to platform/version differences**: many exact byte-by-byte assertions and expected headers/record ordering.
- **Large hardcoded buffers** (`MF_BUFSIZE = 2048`) can hide truncation edge cases in dump/compare paths.
- **Record matching special-cases** (`ignore_scaling`, EXTTEXTOUT scaling zeroing, EMR_GDICOMMENT ignore) must stay aligned with intent or false positives/negatives occur.
- **Stateful callbacks with static counters** (`save_state`, `restore_no`, `select_no`) are sensitive to record order changes.
- **Chunk is partial**: tail of this chunk ends mid-constant (`EMF_STRETCHDIBITS_32BIT_3X3_NOSIZE`), so full test coverage logic continues in next chunk.

### Study notes
- Read this file in two layers:
  1. **Infrastructure**: compare/dump/match helpers + enum callbacks.
  2. **Scenario tests**: each `test_*` targets one API family and expected serialized outcome.
- For debugging failures, start from `compare_emf_bits`/`match_emf_record` output and inspect corresponding `EMF_*` literal.
- Pay attention to comments documenting Windows quirks; they explain many `broken()`/`todo_wine` expectations.
