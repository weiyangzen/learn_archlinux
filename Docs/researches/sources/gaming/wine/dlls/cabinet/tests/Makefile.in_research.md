# Research: sources/gaming/wine/dlls/cabinet/tests/Makefile.in

Source group: `group-018506-ff0de7bbf419`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/cabinet/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `cabinet.dll` and which test sources are built.
- **Important symbols/configuration**:
  - `TESTDLL = cabinet.dll`: binds tests to the cabinet DLL test target.
  - `IMPORTS = cabinet`: links/imports cabinet APIs.
  - `SOURCES = extract.c fdi.c`: two test translation units.
- **Dependencies**: Wine test build system conventions for `Makefile.in`; cabinet import library.
- **Integration role**: Entry point for wiring these tests into Wine’s DLL test suite.
- **Risks**: Minimal; main risk is drift (new test files not added here, or import mismatch).
- **Study notes**: Use this first to confirm what test files are authoritative for cabinet coverage.

### `sources/gaming/wine/dlls/cabinet/tests/extract.c`
- **Purpose**: Behavioral tests for undocumented `cabinet.dll` `Extract` API, including file-list building, extraction, filtering, and failure cases.
- **Important symbols/configuration**:
  - Reconstructed undocumented types/flags: `SESSION`, `FILELIST`, `EXTRACT_FILLFILELIST`, `EXTRACT_EXTRACTFILES`.
  - Dynamic binding: `GetModuleHandleA("cabinet.dll")`, `GetProcAddress("Extract")`.
  - CAB generation params: `MEDIA_SIZE`, `FOLDER_THRESHOLD`, `setID=0xbeef`, output `extract.cab`.
  - Helper flow: `create_test_files()` -> `create_cab_file()` -> `test_Extract()`.
- **Dependencies**:
  - Win32 file APIs (`CreateFileA`, `DeleteFileA`, attributes, dirs).
  - FCI/FDI headers (`fci.h`, `fdi.h`) to synthesize test cabinets.
  - Wine test macros (`ok`, `START_TEST`).
- **Integration role**:
  - Validates Wine’s `cabinet.dll` compatibility against native Windows quirks.
  - Encodes stateful `Extract` contract: some operations require prior `FILLFILELIST`.
- **Risks**:
  - Relies on undocumented struct layout/semantics; Windows-version divergence can invalidate strict assertions.
  - Manual linked-list surgery in tests (`session.FileList` edits) can mask allocator/list integrity issues if implementation changes.
  - Heavy filesystem side effects in working dir; fragile if cleanup fails.
- **Study notes**:
  - Key invariant: `DoExtract` toggles between list-only vs extracted states and is re-used across calls.
  - Error-path coverage is strong: missing cab, readonly destination files, missing destination directory.
  - `FileCount` behavior is notable (e.g., list accumulation to 8) and should be preserved unless intentional compatibility changes are made.

### `sources/gaming/wine/dlls/cabinet/tests/fdi.c`
- **Purpose**: Unit tests for FDI surface (`FDICreate`, `FDIDestroy`, `FDIIsCabinet`, `FDICopy`) plus custom in-memory CAB parsing/extraction path.
- **Important symbols/configuration**:
  - Packed on-disk CAB structs: `CFHEADER`, `CFFOLDER`, `CFFILE`, `CFDATA` (`#pragma pack(push,1)`).
  - Static synthetic CAB blob: `cab_data` (`"MSCF"` header, one file `"file.dat"` with `"Hello World!"`).
  - Callback matrices:
    - Standard file callbacks (`fdi_open/read/write/...`).
    - Special static-handle callbacks for `FDIIsCabinet(hf=0)` behavior.
    - Memory-backed callbacks (`fdi_mem_*`) and notifier (`fdi_mem_notify`) for FDICopy from memory block.
- **Dependencies**:
  - Win32 I/O + CRT flags (`_O_BINARY`, `_S_IREAD`, `_S_IWRITE`).
  - FDI and FCI APIs (uses FCI to produce real `extract.cab` fixtures).
  - Wine test harness macros and trace paths.
- **Integration role**:
  - Guards ABI/behavior compatibility, including known native oddities (Vista/XP differences, non-crash assumptions documented in comments).
  - Tests both disk-based and nonstandard memory-backed extraction integration.
- **Risks**:
  - Assertions intentionally permit OS divergence in several places; future tightenings may break cross-version expectations.
  - Struct-packed CAB blob is brittle to spec interpretation changes; highly coupled to current parser behavior.
  - Repeated callback implementations shared conceptually with `extract.c` may drift independently.
- **Study notes**:
  - `FDICreate` tests focus on “invalid callback pointer still returns context” behavior, except allocator-fail hard error.
  - `FDIIsCabinet` verifies both invalid handle and valid CAB metadata population.
  - `FDICopy` includes path formatting edge case (missing trailing `\`), empty-cab success case, and full memory-source extraction callback choreography.

