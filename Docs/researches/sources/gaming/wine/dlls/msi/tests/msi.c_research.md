# Research: sources/gaming/wine/dlls/msi/tests/msi.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msi/tests/msi.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/msi.c/chunk-acfb09ab0e3b-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/msi.c/chunk-acfb09ab0e3b-00002-of-00003_research.md` |
| 3 | 524288-601135 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/msi.c/chunk-acfb09ab0e3b-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-acfb09ab0e3b-00001-of-00003`

## Chunk Notes: `sources/gaming/wine/dlls/msi/tests/msi.c` (bytes 0-262144)

### Purpose
- This chunk is a large part of Wine’s MSI conformance test suite.
- It validates Windows Installer API behavior, especially argument validation, registry-driven install state resolution, and component/feature/product lookup semantics.
- It also builds synthetic MSI databases and files/cabs to test install-time behavior under controlled inputs.

### Important symbols and configuration
- Constants:
  - `GUID_SIZE`, `SQUASHED_GUID_SIZE`
  - cabinet sizing: `MEDIA_SIZE`, `FOLDER_THRESHOLD`
- Test fixture globals:
  - `is_wow64`, `msifile`, `msifileW`
- MSI table payloads:
  - Many `*_dat` table strings plus grouped `msi_table` arrays (`tables`, `mcp_tables`, `lus*`, `spf*`, `sd_tables`, `ci*`, `cl_tables`) to synthesize different package scenarios.
- MSI/package helpers:
  - `add_cabinet_storage()`, `set_summary_info()`, `create_package_db()`
  - `create_test_files()`, `delete_test_files()`
- GUID/identifier helpers:
  - `squash_guid()`, `create_test_guid()`, `encode_base85_guid()`, `compose_base85_guid()`
  - `get_user_sid()`
- Major test functions in this chunk:
  - API validation/state tests: `test_usefeature`, `test_null`, `test_getcomponentpath`
  - Hash/version tests: `test_MsiGetFileHash`, `test_MsiGetFileVersion`
  - State and lookup matrix tests across contexts:
    - `test_MsiQueryProductState`, `test_MsiQueryFeatureState`, `test_MsiQueryComponentState`
    - `test_MsiGetComponentPath`, `test_MsiGetComponentPathEx`
    - `test_MsiProvideComponent`, `test_MsiProvideQualifiedComponentEx`
    - `test_MsiGetProductCode`, `test_MsiEnumClients`
    - large portions of `test_MsiGetProductInfo`, `test_MsiGetProductInfoEx`

### Dependencies
- Win32/MSI/COM headers: `windows.h`, `msi*.h`, `objidl.h`, `sddl.h`, `fci.h`, `shellapi.h`.
- Wine test framework: `wine/test.h` (`ok`, `skip`, `todo_wine`, `win_skip`).
- Local test utilities: `utils.h` (helpers like DB creation, file creation, registry helper wrappers, query execution).

### Integration role
- Acts as a regression/compatibility harness for `dlls/msi` behavior.
- Encodes expected Windows semantics via direct registry layout simulation under:
  - `MSIINSTALLCONTEXT_MACHINE`
  - `MSIINSTALLCONTEXT_USERMANAGED`
  - `MSIINSTALLCONTEXT_USERUNMANAGED`
- Ensures API return codes and `INSTALLSTATE` mapping remain stable during Wine MSI changes.

### Risks and fragility
- Privilege-sensitive: many HKLM writes and `C:\...` file operations; limited processes skip coverage.
- WOW64-sensitive branching (`KEY_WOW64_64KEY`) can hide architecture-specific issues.
- Heavy manual registry/file cleanup; interrupted runs can leave residue.
- Platform-difference markers (`todo_wine`) indicate known divergence from native behavior.
- One suspicious cleanup mismatch appears (`test.txt` created, `text.txt` deleted), worth confirming in later chunks/full file.

### Study notes
- Build a behavior matrix by API × context × registry prerequisites; this file already encodes that logic.
- Track semantics where return code and `GetLastError` are both asserted; those are compatibility-critical.
- Continue into next chunk to complete `test_MsiGetProductInfoEx` and locate file-level teardown/entry-point wiring (`START_TEST`).

### Chunk 2: `chunk-acfb09ab0e3b-00002-of-00003`

## `sources/gaming/wine/dlls/msi/tests/msi.c` (chunk `acfb09ab0e3b-00002-of-00003`)

### Purpose
This chunk is a large conformance test matrix for MSI query/enumeration APIs, especially:
- `MsiGetProductInfoExA`
- `MsiGetUserInfoA`
- `MsiOpenProductA`
- `MsiEnumPatchesExA`
- `MsiEnumPatchesA` / `MsiEnumPatchesW`
- `MsiGetPatchInfoExA`

It validates argument handling, registry-backed discovery behavior, per-context lookup (`USERMANAGED`, `USERUNMANAGED`, `MACHINE`), and buffer-size semantics.

### Important symbols/configuration
- Context constants: `MSIINSTALLCONTEXT_USERMANAGED`, `MSIINSTALLCONTEXT_USERUNMANAGED`, `MSIINSTALLCONTEXT_MACHINE`.
- Patch filters/states: `MSIPATCHSTATE_APPLIED`, `SUPERSEDED`, `OBSOLETED`, `ALL` (`REGISTERED` marked `FIXME`).
- Property constants: many `INSTALLPROPERTY_*A` keys (`LOCALPACKAGE`, `TRANSFORMS`, `PATCHSTATE`, etc.).
- Helpers/macros: `create_test_guid`, `get_user_sid`, `reg_set_str`, `ok`, `skip`, `todo_wine`, `INIT_USERINFO`.
- WOW64 handling: `access = KEY_ALL_ACCESS` plus conditional `KEY_WOW64_64KEY` when `is_wow64`.
- Critical registry roots used by tests:
  - `HKLM\Software\Microsoft\Windows\CurrentVersion\Installer\UserData\...`
  - `HKLM\Software\Microsoft\Windows\CurrentVersion\Installer\Managed\...`
  - `HKCU\Software\Microsoft\Installer\Products\...`
  - `HKLM\Software\Classes\Installer\Products\...`

### Dependencies
- Win32 Registry APIs (`RegCreateKeyExA`, `RegSetValueExA`, `RegDelete*`, etc.).
- MSI APIs listed above.
- String/path helpers (`lstrcpyA`, `lstrcatA`, `lstrcmpA`, `MultiByteToWideChar`, `WideCharToMultiByte`).
- Test infrastructure from Wine (`ok`, `todo_wine`, `skip`).

### Integration role
This is behavior-spec coverage for Wine’s `msi.dll`: it encodes expected Windows-compatible outcomes for product/patch metadata resolution and enumeration. It also codifies lookup precedence between product keys, `InstallProperties`, and `UserData` patch/product subtrees.

### Risks / edge cases captured
- Privilege-sensitive paths (`ERROR_ACCESS_DENIED` branches with `skip`).
- Heavy reliance on exact registry shape and value type (`REG_MULTI_SZ` vs `REG_SZ` causes `ERROR_BAD_CONFIGURATION`).
- Subtle output-size behavior (char-count vs byte-count expectations, null-terminator handling, `ERROR_MORE_DATA`).
- Known divergences or unimplemented expectations (`todo_wine`, `FIXME`) around specific properties/states.
- Large cleanup surface; missing cleanup could pollute subsequent tests.

### Study notes
- The tests repeatedly establish a minimal key hierarchy and then add one value at a time to isolate what unlocks a success path.
- For patch enumeration, success generally needs both:
  - product-side patch registration (`...Products\<prod>\Patches`)
  - patch-side metadata under `...UserData\<sid>\Patches\<patch>` (especially for non-applied states via `State` DWORD).
- `MsiGetPatchInfoExA` shows a notable rule: `UserData` alone can satisfy many properties, but `INSTALLPROPERTY_TRANSFORMS` still depends on product patch mapping.
- `MsiGetUserInfoA` validates `USERINFOSTATE_*` transitions (`ABSENT` → `PRESENT`/`MOREDATA`) based on `RegOwner`, `RegCompany`, `ProductID`.
- `MsiOpenProductA` effectively requires a resolvable local package path (`ManagedLocalPackage`/`LocalPackage`) plus product registration context.

### Chunk 3: `chunk-acfb09ab0e3b-00003-of-00003`

## `sources/gaming/wine/dlls/msi/tests/msi.c` (CHUNK `...00003-of-00003`)

### Purpose
This tail chunk is a dense conformance/regression suite for Wine’s MSI layer, focusing on:
- Patch/product metadata lookup (`MsiGetPatchInfo[A/W]`, `MsiGetPatchInfoExA`)
- Enumeration APIs (`MsiEnumProducts[Ex]`, `MsiEnumFeatures`, `MsiEnumComponents[Ex]`)
- Product reconfiguration/removal (`MsiConfigureProductExA`)
- Feature metadata mutation/query (`MsiSetFeatureAttributesA`, `MsiGetFeatureInfoA`)
- UI callback wiring (`MsiSetInternalUI`, `MsiSetExternalUI[A/W]/Record`)
- Source resolution behavior (`LastUsedSource`, `SourceList`, cached package fallback)
- Command-line property parsing edge cases in `MsiInstallProductA`

### Important symbols and configuration
- Test entrypoint: `START_TEST(msi)` sets temp cwd, detects WoW64, escalates if needed, and runs all test groups.
- Access flags: `REGSAM access = KEY_ALL_ACCESS;` plus `KEY_WOW64_64KEY` when `is_wow64`.
- Privilege gates: many tests early-`skip()` unless elevated (`is_process_elevated()`), and handle `ERROR_ACCESS_DENIED`.
- Registry-heavy setup under installer hives, especially:
  - `HKLM\Software\Classes\Installer\Products\...`
  - `HKLM\Software\Microsoft\Windows\CurrentVersion\Installer\UserData\...`
  - Managed/unmanaged user contexts via SID paths.
- Core validation macro patterns:
  - `ok(...)` for expected return/value/size semantics
  - `todo_wine ok(...)` for known Wine divergence
  - `skip(...)` for permission/environment limits

### Dependencies
- MSI API surface (install/configure/query/enum/UI/source-list).
- Win32 registry/filesystem APIs (`RegCreateKeyExA`, `RegQueryValueExA`, `DeleteFileA`, `CreateDirectoryA`, etc.).
- Certificate/signature API behavior via `MsiGetFileSignatureInformationA`.
- Local test helpers from earlier file context (e.g., `create_database`, `create_test_guid`, `reg_set_str`, `delete_pf`, table fixtures like `mcp_tables`, `cl_tables`).

### Integration role
This chunk acts as high-signal behavioral spec coverage for Wine MSI compatibility, especially around:
- Windows-accurate error codes and output-buffer semantics (`ERROR_MORE_DATA`, unchanged buffers, returned lengths).
- Installer context routing (machine vs user managed/unmanaged).
- Source fallback logic used by uninstall/reconfigure when package cache/source metadata changes.
- Parser behavior for MSI property command lines (quoting/escaping).

### Risks and fragility
- High environment coupling: requires admin/elevation and writable HKLM installer keys.
- Side-effect risk: heavy registry/file mutations; cleanup paths are broad but many early exits.
- Platform variance: WoW64 registry view and SID behavior can alter outcomes.
- Exact-value brittleness: tests assert strict lengths/strings/error codes; small implementation differences fail hard.
- Known divergence markers (`todo_wine`) indicate unstable or incomplete parity zones.

### Study notes
- Track “squashed GUID” usage: many installer registry lookups depend on transformed GUID keys.
- For `MsiGetPatchInfo*`, note which properties are satisfiable from `UserData` alone vs requiring product patch transforms.
- `MsiConfigureProductExA` cases are useful for source resolution precedence:
  1. `LocalPackage`
  2. `SourceList`/`PackageName`
  3. last-used source fallback
- Command-line parsing section is a compact matrix of MSI quoting rules; good candidate to extract into parser spec tests.
- `START_TEST(msi)` call order shows this file is a broad end-to-end MSI API contract test, not isolated unit tests.
