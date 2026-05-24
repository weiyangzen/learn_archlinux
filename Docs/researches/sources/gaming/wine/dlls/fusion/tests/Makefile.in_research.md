# Research: sources/gaming/wine/dlls/fusion/tests/Makefile.in

Source group: `group-018835-aae59872f4b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/fusion/tests/Makefile.in`
- **Purpose**: Declares Wine test build inputs for Fusion-related tests.
- **Important symbols/config**: `TESTDLL = fusion.dll` (test module target), `IMPORTS = user32` (required runtime import), `SOURCES` includes `asmcache.c`, `asmenum.c`, `asmname.c`, `fusion.c`.
- **Dependencies**: Wine test harness build system plus `user32`; source files depend on Fusion/MSCOREE APIs.
- **Integration role**: Build glue that bundles all Fusion API behavioral tests into one test DLL.
- **Risks**: Missing/incorrect source listing would silently drop coverage areas.
- **Study notes**: Treat this as test-scope manifest; behavioral intent is in the four C files.

### `sources/gaming/wine/dlls/fusion/tests/asmcache.c`
- **Purpose**: Validates `IAssemblyCache` and `GetCachePath` behavior, including install/uninstall/query semantics against GAC.
- **Important symbols/config**:  
  - Dynamic imports: `pCreateAssemblyCache`, `pGetCachePath`, `pLoadLibraryShim`.  
  - Synthetic managed assembly blob: giant static `assembly` struct plus `create_assembly()`; encodes PE/CLI metadata, strong name token path expectation (`2d03617b1c31e2f5`), resources, relocation.  
  - Tests: `test_CreateAssemblyCache`, `test_CreateAssemblyCacheItem`, `test_InstallAssembly`, `test_QueryAssemblyInfo`.  
  - Guard: `check_dotnet20()` skips old runtimes and permission-limited installs.
- **Dependencies**: `mscoree.dll` (`LoadLibraryShim`), `fusion.dll`, COM interfaces from `<fusion.h>`, HRESULT constants from `<corerror.h>`, filesystem rights under Windows assembly cache.
- **Integration role**: Acts as compatibility contract for GAC-facing Fusion APIs and argument validation; verifies Wine behavior against .NET quirks (`broken`, `todo_wine`, runtime-version branches).
- **Risks**:  
  - Highly environment-sensitive (admin rights, installed CLR versions, real GAC layout).  
  - Hardcoded expected GAC path shape/version/token may drift across runtime variants.  
  - Manual binary assembly fixture is fragile and difficult to modify safely.
- **Study notes**: Key learning area is how Fusion parses display names, buffer sizing rules, and return codes (`E_INVALIDARG`, `E_NOT_SUFFICIENT_BUFFER`, `ERROR_FILE_NOT_FOUND`, `FUSION_E_*`) under many edge cases.

### `sources/gaming/wine/dlls/fusion/tests/asmenum.c`
- **Purpose**: Tests assembly enumeration APIs (`CreateAssemblyEnum`, `GetNextAssembly`) and filtering behavior by assembly name properties.
- **Important symbols/config**:  
  - Dynamic imports: `pCreateAssemblyEnum`, `pCreateAssemblyNameObject`, `pGetCachePath`, `pLoadLibraryShim`; `v4` runtime flag.  
  - Local GAC scanner helpers: `enum_gac_*()` builds expected display-name list by directory walking/parsing.  
  - Name-filter scenarios in `test_enumerate_name()` (case handling, version-only, culture-only, token-only).
- **Dependencies**: Win32 file APIs (`FindFirstFile`, `CreateDirectory`, etc.), `fusion.h` COM interfaces, Wine `list.h` intrusive list utilities.
- **Integration role**: Cross-checks Fusion’s enumeration results against filesystem-derived expectations and validates filtering semantics from parsed `IAssemblyName` criteria.
- **Risks**:  
  - Assumes specific on-disk GAC naming conventions (`_32/_64/_Arm64/_MSIL`, `v4.0_` prefix rules).  
  - Uses real cache directories and may require elevated permissions for setup/cleanup.  
  - Enumeration order can vary; tests partly account for this but still rely on specific membership behavior.
- **Study notes**: Useful for understanding how Fusion maps directory naming to display-name fields and which attributes are treated case-insensitively or partially specified.

### `sources/gaming/wine/dlls/fusion/tests/asmname.c`
- **Purpose**: Exhaustive behavior tests for `CreateAssemblyNameObject`, `IAssemblyName` property retrieval, display-name formatting, parsing, and equality semantics.
- **Important symbols/config**:  
  - Dynamic imports: `pCreateAssemblyNameObject`, `pLoadLibraryShim`.  
  - Property expectation tables (`defaults`, `emptyname`, `winename`, `vername`, etc.) indexed by `ASM_NAME_*` IDs.  
  - Core validator `test_assembly_name_props_line()` checks HRESULT/size/value and short-buffer behavior.  
  - Parsing/equality coverage includes invalid tokens, quoting, missing separators, processor architecture values (`x86`, `AMD64`, `IA64`, `MSIL`), and `IAssemblyName_IsEqual`.
- **Dependencies**: Fusion COM API, `corerror.h`, `strsafe.h`, Wine test macros (`broken`, `win_skip` for .NET 1.x divergence).
- **Integration role**: Defines expected parsing and canonicalization contract for assembly display names, a core primitive consumed by cache query and enumeration codepaths.
- **Risks**:  
  - Behavior differs by CLR generation; many assertions are version-conditional.  
  - Dense property-matrix tests are easy to regress if enum ordering or property meaning changes.
- **Study notes**: Best entry point for understanding Fusion name grammar, tolerant vs strict parsing, and the exact buffer-size semantics of `GetDisplayName`, `GetName`, and `GetProperty`.

### `sources/gaming/wine/dlls/fusion/tests/fusion.c`
- **Purpose**: Focused tests for `GetCachePath` across cache flag modes and buffer argument edge cases.
- **Important symbols/config**:  
  - Dynamic imports: `pGetCachePath`, `pLoadLibraryShim`, optional `pGetCORVersion`; `v4` runtime detection.  
  - Validates expected paths for `ASM_CACHE_GAC`, `ASM_CACHE_ROOT`, `ASM_CACHE_ZAP`, including v4/native-image naming differences.
- **Dependencies**: `mscoree.dll`, `fusion.dll`, Windows directory APIs/string conversion APIs.
- **Integration role**: Baseline API-contract test for cache location resolution; supports correctness of higher-level tests that depend on computed GAC/ZAP paths.
- **Risks**:  
  - Hardcoded path-shape assumptions can vary across CLR versions/install layouts.  
  - `ASM_CACHE_ZAP` assertions include `todo_wine`, indicating known implementation gaps.
- **Study notes**: Small but high-signal file for argument validation patterns and runtime-version branching around Fusion path generation.

