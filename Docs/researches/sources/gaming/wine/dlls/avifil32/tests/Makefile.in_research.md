# Research: sources/gaming/wine/dlls/avifil32/tests/Makefile.in

Source group: `group-018492-4f73163e6a87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/avifil32/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `avifil32` and its build inputs.

**Important symbols/config**
- `TESTDLL = avifil32.dll`: binds tests to the `avifil32` target.
- `IMPORTS = avifil32 ole32`: links test runtime against AVI APIs and COM/OLE support.
- `SOURCES = api.c`: single test source compilation unit.

**Dependencies**
- Build-time dependency on Wine test infrastructure and the two imported DLLs.

**Integration role**
- Entry point for wiring this test into Wine’s `dlls/avifil32/tests` test suite.

**Risks**
- Minimal file; main risk is stale import list if `api.c` begins using additional DLL APIs.

**Study notes**
- Treat this as suite metadata; behavioral coverage is fully in `api.c`.


### FILE: `sources/gaming/wine/dlls/avifil32/tests/api.c`

**Purpose**
- End-to-end unit tests for AVIFile/VfW behavior in `avifil32`, covering stream metadata updates, AVI parsing, corruption handling, COM identity/refcount behavior, and write-path semantics.

**Important symbols/config**
- Fixture constants for synthetic AVI structure:
  - `deffh`, `defmah`, `defash0`, `defash1`, `defpcmwf`, plus chunk arrays (`streamlist`, `videostreamformat`, `videopropheader`, `data`).
- `COMMON_AVI_HEADERS`: packs default file/header state for mutation-based tests.
- File helpers:
  - `init_test_struct()`, `create_avi_file()`, `get_file_refcount()`.
- COM aggregation harness:
  - `struct unk_impl`, `unk_QueryInterface/AddRef/Release`, `unk_vtbl`.
- Test cases:
  - `test_EditStreamSetInfo`, `test_AVISaveOptions`, `test_default_data`,
  - corruption cases (`test_amh_corruption`, `test_ash1_corruption`, `test_ash1_corruption2`),
  - COM cases (`test_COM`, `test_COM_wavfile`, `test_COM_editstream`),
  - write-path case (`test_avifile_write`).
- `START_TEST(api)`: ordered execution with `AVIFileInit()`/`AVIFileExit()` lifecycle.

**Dependencies**
- Headers/APIs: `wine/test.h` (`ok`, `trace`, `winetest_interactive`), `initguid.h`, `wingdi.h`, `vfw.h`.
- Win32/VfW/COM APIs: `CreateEditableStream`, `EditStreamSetInfoA`, `AVIFileOpen*`, `AVIFileGetStream`, `AVIStreamInfoA`, `AVIStreamSetFormat`, `AVIStreamWrite`, `CoCreateInstance`, `IPersistFile_*`, `IAVIFile_*`, `IAVIStream_*`, file I/O (`CreateFileA`, `WriteFile`, `DeleteFile*`).

**Integration role**
- Validates Wine’s `avifil32` compatibility against Windows-observed behavior, including edge/error conditions and historically tricky COM refcount semantics.

**Risks**
- Binary fixture fragility: hardcoded chunk lengths/FOURCC layout can break if assumptions drift.
- Partial negative tests are disabled (`if(0)`) due to crash behavior; some parameter-validation gaps remain unexercised automatically.
- Interactive codec chooser path only runs when `winetest_interactive`, so CI coverage is intentionally limited there.
- Refcount assertions depend on exact implementation quirks; can fail with legitimate internal refactor differences.

**Study notes**
- Use `test_default_data` as the core expected-behavior baseline (stream fields, format mapping, refcount transitions).
- Corruption tests document precedence rules: audio `dwSampleSize` effectively derived from `nBlockAlign`.
- COM tests encode expected identity/refcount coupling across `IAVIFile`, `IPersistFile`, `IUnknown`, and aggregation boundaries.
- `test_avifile_write` distinguishes COM-created read-only path (`IPersistFile_Load(..., STGM_CREATE)` -> `AVIERR_READONLY`) from writable `AVIFileOpenW(..., OF_CREATE)` path.

