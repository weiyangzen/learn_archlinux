# Research: sources/gaming/wine/dlls/faultrep/tests/Makefile.in

Source group: `group-018828-af31223e7b4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/faultrep/tests/Makefile.in`

**Purpose**
- Declares the Wine test module build inputs for `faultrep` DLL tests.

**Important symbols/configuration**
- `TESTDLL = faultrep.dll`: test target is attached to the `faultrep` module.
- `IMPORTS = faultrep advapi32`: links against the DLL under test plus `advapi32` (registry/token APIs used in tests).
- `SOURCES = faultrep.c`: single test source file.

**Dependencies**
- Build-time dependency on Wine’s test infrastructure and import resolution for `faultrep` + `advapi32`.

**Integration role**
- Wires this test into Wine’s `dlls/faultrep/tests` suite so it is built/run with other Wine conformance tests.

**Risks**
- Minimal logic here; main risk is stale import declarations if test code adds new API usage requiring more imports.

**Study notes**
- This file is purely harness metadata; behavior is in `faultrep.c`.

---

## FILE: `sources/gaming/wine/dlls/faultrep/tests/faultrep.c`

**Purpose**
- Conformance test for fault reporting API behavior (XP+ era), focused on `AddERExcludedApplicationA`.

**Important symbols/configuration**
- Registry paths:
  - `regpath_root = "Software\\Microsoft\\PCHealth\\ErrorReporting"`
  - `regpath_exclude = "ExclusionList"`
- Privilege/environment probes:
  - `is_process_limited()`: checks `TokenElevationType` for UAC-limited token.
  - `is_registry_virtualization_enabled()`: checks `TokenVirtualizationEnabled`.
- Main test:
  - `test_AddERExcludedApplicationA()` validates:
    - `NULL` and `""` inputs fail.
    - Valid app name behavior differs by elevation/virtualization.
    - Re-adding existing entry should succeed when not limited.
- Entry point:
  - `START_TEST(faultrep)` runs only `test_AddERExcludedApplicationA`.

**Dependencies**
- Win32 APIs: token APIs (`OpenProcessToken`, `GetTokenInformation`), registry APIs (`RegCreateKeyA`, `RegOpenKeyA`, `RegDeleteValueA`, etc.), process handle APIs.
- Headers: `errorrep.h` for target function; `wine/test.h` for `ok()`, `broken()` test macros.

**Integration role**
- Validates Wine implementation compatibility for `AddERExcludedApplicationA`, especially around UAC/virtualization edge cases and registry-backed exclusion list behavior.

**Risks**
- Environment-sensitive assertions:
  - Limited tokens and virtualization can flip expected outcomes (`broken(...)` branch for Win8 behavior).
- Error handling gaps in helper functions:
  - Token API return values are not checked before use/close.
- Cleanup robustness:
  - `RegDeleteValueA`/`RegCloseKey` called even when key open may have failed (potential invalid handle usage depending on earlier failures).

**Study notes**
- Test intentionally tolerates platform variance via `broken(...)`.
- Core contract under test: input validation + idempotent add semantics + privilege-dependent registry write behavior.

