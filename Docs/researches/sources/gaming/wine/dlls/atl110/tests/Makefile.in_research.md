# Research: sources/gaming/wine/dlls/atl110/tests/Makefile.in

Source group: `group-018481-bf24ebde1080`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/atl110/tests/Makefile.in`

**Purpose**
- Declares the Wine test module build for ATL 11.0 tests (`atl110.dll` test DLL) and its single test source file (`atl.c`).

**Important symbols/configuration**
- `TESTDLL = atl110.dll`: test target bound to ATL 11 runtime area.
- `IMPORTS = uuid ole32 atl110`: links against COM/UUID support and the ATL110 implementation under test.
- `EXTRADEFS = -D_ATL_VER=_ATL_VER_110`: forces ATL version macro to 11.0 during compilation.
- `SOURCES = atl.c`: only one test translation unit.

**Dependencies**
- Build-time dependency on Wine test infrastructure make rules (implicit in this file format).
- Runtime linkage to `ole32` (COM init/use), `uuid` (GUID/IID constants), and `atl110` (functions under test).

**Integration role**
- Connects the ATL110 test source into Wine’s DLL test suite so ATL COM-module behavior is validated in CI/regression runs.

**Risks**
- Version macro pinning means behavior is ATL-version-specific; copying this file for other ATL versions without adjusting `_ATL_VER` can mis-test APIs.
- Minimal source set: all coverage relies on `atl.c`; missing files imply narrow test surface.

**Study notes**
- Treat this as test harness wiring, not logic.
- `IMPORTS` list is a quick map of subsystem boundaries: COM core (`ole32`) + ATL wrapper (`atl110`).

---

### FILE: `sources/gaming/wine/dlls/atl110/tests/atl.c`

**Purpose**
- Validates edge-case return values for three ATL COM module APIs:
  - `AtlComModuleGetClassObject`
  - `AtlComModuleRegisterClassObjects`
  - `AtlComModuleRevokeClassObjects`
- Focuses on null/empty object-map inputs rather than successful class factory flows.

**Important symbols/configuration**
- `COBJMACROS`, `CONST_VTABLE`: COM C-style interface macro behavior configuration.
- `_ATL_COM_MODULE module`: central structure populated minimally (`cbSize`, object-map pointers).
- `_ATL_OBJMAP_ENTRY_EX *null_entry = NULL`: used to emulate object-map boundaries with null entries.
- `todo_wine_if(hr == S_OK)`: marks known Wine/Windows behavior divergence tolerance for register-path expectations.
- `START_TEST(atl)`: Wine test entry point.

**Dependencies**
- Headers: Win32 core (`windef.h`, `winbase.h`, `winuser.h`), ATL (`atlbase.h`), Wine test harness (`wine/test.h`).
- COM lifecycle: `CoInitialize(NULL)` / `CoUninitialize()` in test wrapper.
- Uses constants/types from COM and class registration APIs (`CLSCTX_INPROC_SERVER`, `REGCLS_MULTIPLEUSE`, `HRESULT`, GUID/IID constants).

**Integration role**
- Acts as regression guard for ATL110 compatibility semantics in Wine:
  - Invalid module pointer should return `E_INVALIDARG`.
  - Empty/no object map should report class not available (`CLASS_E_CLASSNOTAVAILABLE`) or no-op status (`S_FALSE`/`S_OK`) depending on API.
- Helps ensure Wine ATL110 behavior matches expected native outcomes (with explicit TODO tolerance where uncertain/divergent).

**Risks**
- Coverage is heavily negative-path only; does not verify positive registration/class-factory creation.
- `todo_wine_if` can mask long-term incompatibility if not revisited.
- Structure initialization is partial (only fields used by tested path); if implementation begins reading more fields, tests may become brittle or misleading.
- `CoInitialize` result is not asserted; environment-specific COM init failures would not be diagnosed clearly.

**Study notes**
- This is a behavior-contract test for return codes, not a functional COM server test.
- Expected result matrix worth extracting for quick reference:
  - `GetClassObject(NULL,...) -> E_INVALIDARG`
  - `GetClassObject(empty map) -> CLASS_E_CLASSNOTAVAILABLE`
  - `RegisterClassObjects(NULL,...) -> E_INVALIDARG`
  - `RegisterClassObjects(empty map) -> expected S_FALSE` (Wine may currently return `S_OK`)
  - `RevokeClassObjects(NULL) -> E_INVALIDARG`
  - `RevokeClassObjects(empty map) -> S_OK`

