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
