# Research: sources/gaming/wine/dlls/atl/tests/registrar.c

Source group: `group-018477-0bf84f3ea867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/atl/tests/Makefile.in`
- **Purpose**: Declares the Wine ATL test module build inputs for `atl.dll` test coverage.
- **Important configuration**:
  - `TESTDLL = atl.dll` targets ATL test entrypoints.
  - `IMPORTS = uuid atl oleaut32 ole32 rpcrt4 user32 gdi32 advapi32` links COM/ATL, OLE automation, RPC, UI, graphics, and registry/system APIs needed by tests.
  - `EXTRADEFS = -D_ATL_VER=_ATL_VER_30` forces ATL version macro behavior during compilation.
  - `SOURCES = atl_ax.c module.c registrar.c`.
- **Dependencies**: Wine test harness + ATL/COM/Win32 import libraries above.
- **Integration role**: Central test wiring; ensures all three test sources build against consistent ATL version and runtime imports.
- **Risks**: Version pinning to `_ATL_VER_30` may hide behavior differences from newer ATL semantics.
- **Study notes**: Use this file to identify runtime surfaces under test (ActiveX hosting, module internals, registrar parser/registry behavior).

---

### `sources/gaming/wine/dlls/atl/tests/atl_ax.c`
- **Purpose**: Validates ATL ActiveX hosting APIs, mainly `AtlAxAttachControl` and `AtlAxWinInit`/`AtlAxWin` class registration.
- **Important symbols/flows**:
  - `pAtlAxAttachControl` loaded dynamically from `atl.dll` via `GetProcAddress`.
  - `register_class()` creates a simple host window class (`WineAtlTestClass`) for attach tests.
  - `test_AtlAxAttachControl()` checks argument validation (`E_INVALIDARG`), null-host behavior (`S_FALSE`), successful attach (`S_OK`), and output container handling.
  - `CoCreateInstance(CLSID_WebBrowser, IID_IOleObject)` provides real COM object for attach path.
  - `test_ax_win()` asserts `AtlAxWinInit()` registers `AtlAxWin` as `CS_GLOBALCLASS`.
- **Dependencies**: COM initialization (`CoInitialize`), WebBrowser COM class availability, Win32 window/class APIs, ATL exports.
- **Integration role**: Guards Wine ATL compatibility for embedded ActiveX controls and ATL window class setup used by host apps.
- **Risks**:
  - Environment sensitivity: missing/limited COM registrations can trigger skips/failures.
  - Dynamic export probing means behavior differs across ATL versions/builds.
- **Study notes**: Useful reference for expected HRESULT contract and mutation rules (e.g., untouched output pointer on invalid args).

---

### `sources/gaming/wine/dlls/atl/tests/module.c`
- **Purpose**: Tests core ATL module lifecycle and window helper internals (`AtlModuleInit/Term`, create-window data chain, auto-class registration).
- **Important symbols/flows**:
  - `test_StructSize()` iterates `cbSize` from `0..511` to verify accepted structure sizes for `_ATL_MODULEW`.
  - `test_winmodule()` validates initialization side effects and LIFO-ish `_AtlCreateWndData` list handling through `AtlModuleAddCreateWndData` and `AtlModuleExtractCreateWndData`, including thread ID filtering behavior.
  - `test_winclassinfo()` checks `AtlModuleRegisterWndClassInfoW` auto-generates class names prefixed `ATL:` with expected length tied to pointer size.
  - `test_term()` verifies termination callbacks via `AtlModuleAddTermFunc` and shows callback execution depends on module size/layout variant.
- **Dependencies**: `atlbase.h`, `atlwin.h`, Win32 class APIs, Wine `ok()` assertions.
- **Integration role**: Regression net for ABI-sensitive ATL module structure handling and helper utilities used by ATL-based window/control infrastructure.
- **Risks**:
  - Highly ABI/layout dependent; pointer-size and field-offset assumptions may break across architectures or ATL revisions.
  - Thread-specific extraction behavior can be subtle and easy to regress.
- **Study notes**: Focus on accepted `cbSize` values and why `FIELD_OFFSET(_ATL_MODULEW, dwAtlBuildVer)` is treated specially.

---

### `sources/gaming/wine/dlls/atl/tests/registrar.c`
- **Purpose**: Verifies ATL `IRegistrar` script parsing/registry writes, including string escaping, DWORD parsing edge cases, binary values, unregister, and COM aggregation rejection.
- **Important symbols/flows**:
  - `textA` registry script defines `HKCU` key creation with string, DWORD, and binary value variants.
  - `test_registrar()`:
    - Skips older ATL lacking `AtlAxAttachControl` (used as capability proxy for binary support).
    - Creates `IRegistrar` via `CLSID_Registrar`.
    - Converts script to UTF-16, runs `IRegistrar_StringRegister`, validates registry values with `RegQueryValueExA`, then unregisters.
    - `dword_tests[]` distinguishes values expected to be preserved vs normalized/altered (e.g., quoted hex, negative, overrange).
  - `test_aggregation()` checks `CoCreateInstance` with non-null outer unknown returns `CLASS_E_NOAGGREGATION` (or broken `E_INVALIDARG`).
- **Dependencies**: COM (`CoCreateInstance`), ATL registrar interfaces (`atliface.h`), Win32 registry APIs (`advapi32`), locale conversion (`MultiByteToWideChar`).
- **Integration role**: Ensures Wine ATL registrar semantics align with Windows behavior for installer/registration scripts used by COM components.
- **Risks**:
  - Registry-side effects in `HKCU` require cleanup correctness; failures can leave stale keys.
  - Behavior tolerates known platform divergence (`broken(...)`) and may mask strict conformance gaps.
- **Study notes**: The preserved/non-preserved DWORD expectations are key to understanding parser numeric semantics and compatibility quirks.

