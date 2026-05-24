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
