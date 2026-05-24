# Research: sources/gaming/wine/dlls/scrrun/tests/filesystem.c

Source group: `group-019412-dc0c17b5796f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/scrrun/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `scrrun` (Scripting Runtime) and which test sources are compiled into it.
- **Important symbols/configuration**:
  - `TESTDLL = scrrun.dll` ties tests to the `scrrun` target.
  - `IMPORTS = ole32 shlwapi uuid oleaut32 user32` captures COM/OLE/utility runtime dependencies required by tests.
  - `SOURCES = dictionary.c filesystem.c scrrun.idl` defines test coverage scope.
- **Dependencies**: Wine test harness + COM/OLE libraries; generated headers/proxies from `scrrun.idl`.
- **Integration role**: Build-system entrypoint wiring both dictionary and filesystem behavioral tests into Wine’s test pipeline.
- **Risks**: Missing/incorrect imports can cause link or runtime COM failures; `scrrun.idl` drift affects test compile/runtime expectations.
- **Study notes**: Use this file first to map what test binaries cover and which runtime layers are assumed.

## `sources/gaming/wine/dlls/scrrun/tests/dictionary.c`
- **Purpose**: Exhaustive conformance tests for `Scripting.Dictionary` (`IDictionary`) behavior, including COM identity, hashing, key semantics, enumeration, and error handling.
- **Important symbols/configuration**:
  - Core suites: `test_interfaces`, `test_comparemode`, `test_hash_value`, `test_Exists`, `test_Keys`, `test_Remove`, `test_Item`, `test_Add`, `test_IEnumVARIANT`, `test_putref_Item`.
  - Hash expectation helpers: `get_str_hash`, `get_num_hash`, `get_ptr_hash` (mod `1201`, compare-mode aware).
  - Floating-point bitfield unions: `R4_FIELDS`, `R8_FIELDS` used to craft NaN/Inf edge cases.
  - Custom fake COM objects (`test_unk`, `test_unk2`, `test_disp`) to validate pointer/QI-based key hashing behavior.
  - Uses `broken(...)`, `todo_wine`, and `if (0)` blocks to encode native-version divergences/crashy native cases.
- **Dependencies**: `scrrun.h` interfaces/CLSIDs; COM runtime (`CoCreateInstance`, `IDispatch`, `IProvideClassInfo`); OLE `VARIANT`/`BSTR`; Wine test macros.
- **Integration role**: Defines expected wire-compatible behavior for Wine’s dictionary implementation, especially subtle variant coercion and hash collision handling.
- **Risks**:
  - Platform/version-dependent expectations (Win2k/2003/Vista notes) can hide regressions if over-relied on.
  - Hash behavior is tightly specified; implementation changes can break many cases.
  - Some native-crash scenarios are intentionally skipped, leaving behavior boundaries partially unverified.
- **Study notes**: Best read by feature cluster (hashing, mutation, enumeration) rather than linearly; this file is effectively the behavioral contract for `IDictionary_get_HashVal` and key equality semantics.

## `sources/gaming/wine/dlls/scrrun/tests/filesystem.c`
- **Purpose**: Large conformance suite for `FileSystemObject`/`IFileSystem3`, `IFile`, `IFolder`, collections, drives, and `ITextStream` read/write semantics.
- **Important symbols/configuration**:
  - Global `fs3` initialized once in `START_TEST(filesystem)`.
  - Utility helpers: `get_temp_path`, `test_file_contents`, `get_fixed_drive`, `test_clone`, `create_path`, `bstr_from_str`.
  - Text-stream mode matrix heavily exercised: `IOMode` (`ForReading/ForWriting/ForAppending`) + `Tristate` (`False/True/UseDefault`) including BOM handling and EOF/mode errors.
  - Collection behavior validated for `IFolderCollection`, `IFileCollection`, `IDriveCollection` including enum cloning/reset/skip semantics.
  - Path/file ops coverage: `BuildPath`, `Get*Name`, `GetAbsolutePathName`, create/delete/move/copy file/folder, wildcard behavior, short-path/name behavior.
  - Internal export probe: `DoOpenPipeStream` via `GetProcAddress` (non-public API test surface).
- **Dependencies**: Windows file APIs (`CreateFileW`, `GetFileAttributesW`, `GetShortPathNameW`, etc.), COM automation types, `shlwapi`, Wine test infrastructure.
- **Integration role**: Primary executable specification for Wine `scrrun` filesystem compatibility, including API contracts and many edge/error paths.
- **Risks**:
  - Environment sensitivity: drive availability/types, temp path state, filesystem permissions/attributes can affect outcomes.
  - Locale/codepage and Unicode/ANSI conversions may vary subtly across platforms.
  - Wildcard/path normalization behavior is complex; easy regression area.
  - `todo_wine` marks known gaps (especially some stream/pipe behaviors).
- **Study notes**: Prioritize `test_textstream`, `test_Read*`, and move/copy/delete groups for high regression impact; collection tests are good for COM lifetime/enumerator correctness.

## `sources/gaming/wine/dlls/scrrun/tests/scrrun.idl`
- **Purpose**: Local IDL contract used by tests for Scripting Runtime interfaces, enums, DISPIDs, coclass GUIDs, and selected control error codes not exposed in public headers.
- **Important symbols/configuration**:
  - `cpp_quote` defines: `CTL_E_ENDOFFILE`, `CTL_E_KEY_ALREADY_EXISTS`, `CTL_E_ELEMENT_NOT_FOUND`.
  - Key enums: `CompareMethod`, `IOMode`, `Tristate`, `FileAttribute`, `SpecialFolderConst`, `DriveTypeConst`, `StandardStreamTypes`.
  - Interfaces: `IDictionary`, `ITextStream`, `IFileSystem`/`IFileSystem3`, `IFile`, `IFolder`, collections, `IDrive`, `IScriptEncoder`.
  - Coclasses/CLSIDs: `Dictionary`, `FileSystemObject`, `Drive(s)`, `File(s)`, `Folder(s)`, `TextStream`, `Encoder`.
- **Dependencies**: Imports `unknwn.idl`, `objidl.idl`, `oaidl.idl`, and `stdole2.tlb`; feeds generated declarations used by C tests.
- **Integration role**: Canonical ABI/reference surface for this test module; aligns compile-time definitions with expected COM runtime identities and dispatch behavior.
- **Risks**:
  - IDL drift from real/native behavior can make tests validate the wrong contract.
  - DISPID/signature mismatches would silently skew automation tests.
- **Study notes**: Treat this as the schema behind all test calls; cross-check any failing method/error expectation against IDL signature first.

