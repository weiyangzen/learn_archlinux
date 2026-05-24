# Research: sources/gaming/wine/dlls/imagehlp/tests/testdll.spec

Source group: `group-018906-c83e60ca3e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/imagehlp/tests/Makefile.in`
- **Purpose**: Defines the Wine test build for `imagehlp` tests and a helper test DLL resource.
- **Important configuration/symbols**:
  - `TESTDLL = imagehlp.dll`: test target is the `imagehlp` module test suite.
  - `IMPORTS = imagehlp psapi`: links test executables against `imagehlp` and `psapi`.
  - `testdll_IMPORTS = oleaut32 comdlg32 shlwapi`: extra imports for the generated `testdll` payload used by bind/import tests.
  - `SOURCES`: `image.c`, `integrity.c`, plus `testdll.c` + `testdll.spec` (resource/helper DLL).
- **Dependencies**: Wine test harness/build system; Windows import libs listed above.
- **Integration role**: Glues unit tests and synthetic DLL fixture into one test package.
- **Risks/notes**: Import list is part of test semantics; changing it can silently break `BindImageEx` expectations in `image.c`.

## `sources/gaming/wine/dlls/imagehlp/tests/image.c`
- **Purpose**: Functional tests for `imagehlp` image parsing/binding/digest behavior (`ImageGetDigestStream`, `BindImageEx`, `ImageLoad`, header-byte accounting).
- **Important symbols/configuration**:
  - Synthetic PE images: packed globals `bin` (32-bit) and `bin64` (64-bit), with fixed layout constants (`FILE_*`, `RVA_*`, `VA_START`).
  - `compute_checksum()`: local checksum routine to prepare valid test binaries before digest checks.
  - Digest capture path:
    - `accumulating_stream_output()` collects callback chunks.
    - `check_updates()` validates chunk boundaries/content against expected arrays (`a1`..`a4`).
  - Binding path:
    - `bind_image_cb()` inspects `BindImportModule` / `BindImportProcedure` callbacks and imported symbol names.
    - Counters: `got_SysAllocString`, `got_GetOpenFileNameA`, `got_SHRegGetIntW`.
  - Loading path:
    - `test_image_load()` validates `LOADED_IMAGE` fields and section metadata.
- **Dependencies**:
  - Win32 APIs: temp files/resources (`GetTempPathA`, `FindResourceA`, `LoadResource`, `CreateFileA`, etc.).
  - `imagehlp` APIs under test.
  - `wine/test.h` macros (`ok`, `todo_wine`, `skip`, `broken`).
  - Resource `testdll.dll` built from `testdll.c/spec`.
- **Integration role**: Core behavior-regression coverage for PE digest segmentation rules, import binding callback contract, and loader metadata interpretation.
- **Risks**:
  - Highly layout-sensitive; small constant/packing changes invalidate expected digest chunks.
  - Contains `todo_wine` expectations (known Wine divergences) that may mask regressions if behavior changes upstream.
  - Global mutable test image structs (`bin`, `bin64`) are edited in-place (checksum/zeroing), so test order assumptions matter.
- **Study notes**:
  - Good reference for how `ImageGetDigestStream` excludes/normalizes specific optional-header fields.
  - Demonstrates import-digest difference for `CERT_PE_IMAGE_DIGEST_ALL_IMPORT_INFO`.
  - Shows practical callback semantics for `BindImageEx` in module/procedure phases.

## `sources/gaming/wine/dlls/imagehlp/tests/integrity.c`
- **Purpose**: Tests certificate table APIs and checksum API behavior in `imagehlp`.
- **Important symbols/configuration**:
  - Fixture data:
    - `test_cert_data` (PKCS#7-like blob), `test_cert_data_2` (small dummy blob).
    - `test_pe_executable` byte array with embedded checksum field for deterministic checksum assertions.
  - File prep:
    - `copy_dll_file()` copies system `imagehlp.dll` to temp path `test_dll_path` for destructive certificate mutation tests.
  - Certificate flow helpers:
    - `test_add_certificate()`, `test_get_certificate()`, `test_remove_certificate()`.
  - Checksum coverage:
    - `test_pe_checksum()` exercises invalid args, non-PE buffers, partial mappings, mapped module checks (`GetModuleInformation` + `CheckSumMappedFile`).
- **Dependencies**:
  - Win32 file/system APIs and heap APIs.
  - `imagehlp` certificate/checksum functions.
  - `psapi` (`GetModuleInformation`), controlled by `#define PSAPI_VERSION 1`.
- **Integration role**: Verifies integrity-related API correctness and edge-case compatibility against Windows behavior, including legacy variance (`XP` vs newer behavior, via `todo_wine`/error checks).
- **Risks**:
  - Requires writable temp copy of real system DLL; environment differences can cause skips/failures.
  - Some assertions accept multiple outcomes (`todo_wine`, legacy error preservation), reducing strictness.
  - Uses static binary fixtures; API behavioral shifts may require fixture refresh.
- **Study notes**:
  - Useful map of certificate lifecycle semantics (indexing, reindex after delete, count tracking).
  - Highlights that `CheckSumMappedFile` behavior is nuanced for malformed ranges and may not always set `LastError`.

## `sources/gaming/wine/dlls/imagehlp/tests/testdll.c`
- **Purpose**: Minimal helper DLL exporting a function that references specific imports to drive `BindImageEx` test behavior.
- **Important symbols/configuration**:
  - `export()` calls:
    - `SysAllocString` (`oleaut32`)
    - `GetOpenFileNameA` (`comdlg32`)
    - `SHRegGetIntW` (`shlwapi`, ordinal-backed in callback expectation)
  - `extern DWORD WINAPI StrCmpCA(...)` declaration exists but is unused in this file.
  - `#pragma makedep testdll` block informs Wine build dependency generation.
- **Dependencies**: `oaidl.h`, `commdlg.h`, `shlwapi.h`; linked imports configured in `Makefile.in`.
- **Integration role**: Produces `testdll.dll` resource consumed by `image.c::load_resource()` and `test_bind_image_ex()`.
- **Risks/notes**:
  - Changing imported calls or signatures will break callback-count/name assertions in `image.c`.
  - Helper intentionally side-effect-free; correctness is about import table shape, not runtime logic.

## `sources/gaming/wine/dlls/imagehlp/tests/testdll.spec`
- **Purpose**: Export definition file for the helper test DLL.
- **Important symbols/configuration**:
  - `@ cdecl export()`: exports test entrypoint used only to force desired imports.
  - `@ stdcall VariantInit(ptr) oleaut32.VariantInit`: forwards another export to `oleaut32`, adding realistic export/import metadata.
- **Dependencies**: Wine spec-file linker/export mechanism; `oleaut32` forward target.
- **Integration role**: Controls DLL export surface and forwarded export behavior used in PE/import-binding scenarios.
- **Risks/notes**:
  - Calling convention or forwarding changes can alter generated PE structures/import tables and invalidate bind/digest assumptions.

