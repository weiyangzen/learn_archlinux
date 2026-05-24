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
