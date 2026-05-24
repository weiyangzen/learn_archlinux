# Research: sources/gaming/wine/dlls/shlwapi/tests/generated.c

Source group: `group-019472-958bdb57df23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shlwapi/tests/Makefile.in`
- **Purpose:** Defines the `shlwapi` test module build inputs for Wine’s test harness.
- **Important symbols/configuration:** `TESTDLL = shlwapi.dll`; `IMPORTS` includes `shlwapi shell32 mlang oleaut32 ole32 user32 advapi32`; `SOURCES` enumerates test translation units.
- **Dependencies:** Wine test infrastructure and imported Win32/COM DLLs.
- **Integration role:** Central manifest tying all `dlls/shlwapi/tests/*.c` files into one test DLL.
- **Risks:** Missing import or source entry silently drops test coverage for affected API areas.
- **Study notes:** Use as authoritative scope list for what SHLWAPI behavior is being validated in this directory.

### `sources/gaming/wine/dlls/shlwapi/tests/assoc.c`
- **Purpose:** Validates file-association APIs (`AssocQueryStringA/W`, `AssocCreate`) including error handling and cross-version behavior.
- **Important symbols/configuration:** Function pointers loaded at runtime; `test_getstring_bad`, `test_getstring_basic`, `test_getstring_no_extra`, `test_assoc_create`; explicit tolerance for OS-specific HRESULT differences.
- **Dependencies:** `shlwapi`, COM association interfaces, registry (`HKEY_CLASSES_ROOT`) writes for synthetic `.winetest` association.
- **Integration role:** Regression guard for shell association semantics and ABI compatibility.
- **Risks:** Environment-sensitive assumptions (`.html` association), admin/registry permissions, and version-dependent return codes can create flaky expectations.
- **Study notes:** Good reference for expected length-probe pattern (`S_FALSE` then `S_OK`) and association error matrix across legacy/new Windows.

### `sources/gaming/wine/dlls/shlwapi/tests/clist.c`
- **Purpose:** Tests SHLWAPI compact data-block list and stream helper ordinals.
- **Important symbols/configuration:** Custom `dummystream` COM object; ordinal-loaded APIs `SHWriteDataBlockList`(17), `SHReadDataBlockList`(18), `SHAddDataBlock`(20), `SHIsEmptyStream`(166), `IStream_Read/Write/Reset/Size` (184/212/213/214).
- **Dependencies:** COM `IStream`, `shlwapi` ordinal exports, `DATABLOCK_HEADER` layout expectations.
- **Integration role:** Verifies undocumented ordinal behavior and stream interaction contracts used by shell internals.
- **Risks:** Heavy reliance on ordinals (fragile across versions), custom stream emulation may miss edge cases of real stream implementations.
- **Study notes:** Useful for understanding container/wrapper behavior for misaligned block sizes and failure propagation rules.

### `sources/gaming/wine/dlls/shlwapi/tests/clsid.c`
- **Purpose:** Verifies GUID string conversion and `CLSIDFromProgIDWrap` ordinal behavior.
- **Important symbols/configuration:** `pGUIDFromStringA` (ordinal 269), `pSHStringFromGUIDA` (ordinal 23), `CLSIDFromProgIDWrap` (ordinal 435), large GUID corpus and explicit endianness test GUID.
- **Dependencies:** `shlwapi`, shell/olectl GUID definitions, `StdPicture` ProgID resolution.
- **Integration role:** Protects binary/text GUID conversion fidelity and wrapper behavior for COM class lookup.
- **Risks:** Version split where `SHStringFromGUIDA` may return `S_OK` instead of length; test logic already adapts.
- **Study notes:** Strong example of validating both round-trip correctness and API contract ambiguity across Windows families.

### `sources/gaming/wine/dlls/shlwapi/tests/generated.c`
- **Purpose:** Auto-generated compile-time ABI packing checks for SHLWAPI-related types.
- **Important symbols/configuration:** `TEST_TYPE_SIZE/ALIGN`, `TEST_FIELD_OFFSET`; separate `_WIN64` and non-`_WIN64` expectations for `ASSOCF`, `DLLVERSIONINFO*`, `HUSKEY`, pointer typedefs.
- **Dependencies:** Header-defined type layouts and compiler alignment behavior.
- **Integration role:** Early detection of struct packing/sign/size regressions that could break API binary compatibility.
- **Risks:** Intentional hard failures when headers/compiler settings drift; noisy if platform packing assumptions change.
- **Study notes:** Treat as generated baseline; modify source generator (`tools/winapi/tests.dat`) rather than hand-editing.

### `sources/gaming/wine/dlls/shlwapi/tests/istream.c`
- **Purpose:** Exhaustive behavioral tests for `SHCreateStreamOnFileA/W/Ex` and `SHCreateMemStream`.
- **Important symbols/configuration:** `test_IStream_invalid_operations`, `test_stream_read_write`, QI tests, Cartesian loops over `STGM` access/share/flag combinations, `CopyTo` short-read check, `todo_wine` around clone support.
- **Dependencies:** COM `IStream`, temp-file APIs, SHLWAPI stream factory functions, filesystem availability.
- **Integration role:** Regression net for file-backed/memory-backed stream semantics and edge-case HRESULT consistency.
- **Risks:** Environmental instability (AV/file lock timing, temp path behavior), large test matrix runtime, legacy-version crash workarounds.
- **Study notes:** Strong map of which `STGM_*` flags SHLWAPI rejects (`E_INVALIDARG`) versus accepts per API variant.

### `sources/gaming/wine/dlls/shlwapi/tests/ordinal.c`
- **Purpose:** Broad conformance suite for many undocumented/ordinal SHLWAPI exports plus wrapper helpers.
- **Important symbols/configuration:** Massive `init_pointers()` ordinal map; key test clusters for language registry handling, shared memory (`SHAllocShared` family), FDSA ordinals, COM helper wrappers (`SHPackDispParams`, `ConnectToConnectionPoint`, `IUnknown_QueryServiceExec`, `IUnknown_ProfferService`), date/time formatters, INI helpers, shell-key wrappers, window/style helpers, `SHIShellFolder_EnumObjects`, `IUnknown_GetClassID`.
- **Dependencies:** Registry (HKCU/HKLM), COM interfaces, windowing subsystem, locale/time APIs, subprocess creation for cross-process shared-memory tests.
- **Integration role:** Primary behavioral specification for legacy SHLWAPI ordinals that higher-level shell components implicitly depend on.
- **Risks:** High environment sensitivity (locale, DST, permissions, writable `C:\`, registry policy), broad OS-version divergence, and complex mock COM interactions.
- **Study notes:** Best single file for reverse-engineering expected call flows and return-code tolerances of obscure SHLWAPI helper exports.

### `sources/gaming/wine/dlls/shlwapi/tests/path.c`
- **Purpose:** Extensive path utility coverage for URL/path conversion, normalization, composition, parsing, and classification APIs.
- **Important symbols/configuration:** Large fixtures (`TEST_PATHFROMURL`, `TEST_PATH_IS_URL`, `TEST_PATH_UNQUOTE_SPACES`); dynamic pointers for optional APIs/ordinals (`PathIsValidCharA/W` 455/456, `PathCreateFromUrlAlloc`, `PathUnExpandEnvStrings*`, `PathIsRelative*`); many edge-case tests for `PathCombine`, `PathAppend`, `PathCanonicalize`, `PathCommonPrefix`, `PathUndecorate`, etc.
- **Dependencies:** `shlwapi`, WinInet constants, environment variables, locale/string conversion helpers.
- **Integration role:** Defines expected Windows-compatible path semantics used pervasively by shell/file/url code paths.
- **Risks:** Behavior differs heavily by Windows version; many `todo_wine`/`broken()` markers indicate known compatibility gaps and potential flakiness.
- **Study notes:** Use fixture tables first; they encode nuanced URL-to-path rules (slash counts, host handling, percent decoding) that are easy to misimplement.

