# Research: sources/gaming/wine/dlls/msdmo/tests/Makefile.in

Source group: `group-019070-f5f85c5c85dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msdmo/tests/Makefile.in`
**Purpose**
- Declares the Wine test module for `msdmo` and its build inputs.

**Important symbols/config**
- `TESTDLL = msdmo.dll`: associates this test with the `msdmo` DLL test target.
- `IMPORTS = advapi32 dmoguids msdmo uuid`: links against registry APIs, DMO GUID definitions, msdmo APIs, and UUID support.
- `SOURCES = msdmo.c`: single test source file.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Runtime dependency on registry-capable Windows/Wine environment due to `advapi32` usage in tests.

**Integration role**
- Wires `msdmo.c` into Wine’s DLL conformance test harness so it runs in automated test suites.

**Risks**
- Missing import libs or platform-specific export differences can fail linking/running.
- Test behavior depends on registry permissions and may skip or vary by environment.

**Study notes**
- This file is purely build metadata; behavioral expectations are in `msdmo.c`.

---

## FILE: `sources/gaming/wine/dlls/msdmo/tests/msdmo.c`
**Purpose**
- Conformance tests for MSDMO registration/query APIs: unregister/register, name lookup, enumeration, and media type retrieval.

**Important symbols/config**
- `GUID_unknowndmo`, `GUID_unknowncategory`: synthetic IDs used to avoid colliding with known system DMOs.
- `GUID_wmp1`: used as a “nonexistent DMO” probe in `DMOGetName`.
- `guid_to_string()`: formats GUID for registry cleanup path construction.
- Test entrypoints:
  - `test_DMOUnregister()`
  - `test_DMOGetName()`
  - `test_DMOEnum()`
  - `test_DMOGetTypes()`
- `START_TEST(msdmo)`: Wine test harness entry.

**Dependencies**
- `dmo.h`: DMO API/COM interfaces (`DMORegister`, `DMOEnum`, `IEnumDMO_*`, `DMOGetTypes`).
- `wine/test.h`: assertions (`ok`, `todo_wine`, `win_skip`).
- Registry API (`RegDeleteKeyA`, `HKEY_CLASSES_ROOT`) via imported `advapi32`.
- COM-like HRESULT semantics and GUID comparison helpers (`IsEqualGUID`, `debugstr_guid`, `debugstr_w`).

**Integration role**
- Validates Wine’s `msdmo` behavior against expected Windows-compatible return codes and filtering logic.
- Exercises persistence-backed registration path (registry), then reads via enumeration/type APIs, then unregisters.

**Risks / behavioral edge cases**
- Requires permission to write HKCR; on failure tests skip parts (`win_skip`/early return), reducing coverage.
- `test_DMOUnregister()` manually deletes category key because Windows does not auto-clean; this is environment-mutating and cleanup-sensitive.
- `guid_to_string()` uses a static buffer; not thread-safe, acceptable for serial test use.
- `todo_wine` marks known Wine divergence in one `DMOGetTypes` type-contents assertion.
- Potential minor allocation-leak risk if `IEnumDMO_Next` returns allocated `name` strings and caller doesn’t free (common in short-lived tests, but worth noting for API semantics review).

**Study notes**
- Key expected HRESULTs captured here:
  - Unknown unregister: `S_FALSE`
  - Register with `GUID_NULL` category: `E_INVALIDARG`
  - Name lookup failures: `E_FAIL`
  - `IEnumDMO_Next` invalid args: `E_INVALIDARG` / `E_POINTER`
  - Type-filtered enumeration behaves as positive match for declared type and empty for mismatched type.
- Useful file for understanding Wine’s intended compatibility contract of MSDMO’s registry-backed catalog behavior.

