# Research: sources/gaming/wine/dlls/windows.security.authentication.onlineid/tests/Makefile.in

Source group: `group-019690-b2f5b9d6dc53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/windows.security.authentication.onlineid/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `windows.security.authentication.onlineid` WinRT/COM behavior.

**Important symbols/configuration**
- `TESTDLL = windows.security.authentication.onlineid.dll`: binds tests to that DLL target.
- `IMPORTS = combase`: links COM/WinRT base support (`Ro*`, activation/factory mechanics).
- `SOURCES = onlineid.c`: single test source entry.

**Dependencies**
- Build-time dependency on Wine test infrastructure and `combase`.

**Integration role**
- Hooks this test into Wine’s DLL test suite so OnlineId runtimeclass activation/interface contracts are checked during test runs.

**Risks**
- Very thin build config; all behavior coverage depends on one C file.
- If `combase` or runtimeclass registration behavior shifts, tests may fail/skip broadly.

**Study notes**
- Pair with `onlineid.c` and the corresponding OnlineId DLL implementation/IDL to map expected interfaces and refcount behavior.

---

## `sources/gaming/wine/dlls/windows.security.authentication.onlineid/tests/onlineid.c`

**Purpose**
- Validates WinRT activation and COM interface surface for OnlineId runtimeclasses:
  - `OnlineIdSystemAuthenticator`
  - `OnlineIdServiceTicketRequest`

**Important symbols/configuration**
- `check_interface_()`: helper asserting `QueryInterface(...)=S_OK` for required IIDs.
- `test_AuthenticatorStatics()`:
  - Activates `Windows.Security.Authentication.OnlineId.OnlineIdSystemAuthenticator`.
  - Verifies `IUnknown`, `IInspectable`, `IAgileObject`.
  - Queries `IOnlineIdSystemAuthenticatorStatics`.
  - Checks `get_Default(NULL) == E_POINTER` and valid out-param path `== S_OK`.
- `test_TicketStatics()`:
  - Activates `Windows.Security.Authentication.OnlineId.OnlineIdServiceTicketRequest`.
  - Verifies `IUnknown`, `IInspectable`.
  - Queries `IID_IOnlineIdServiceTicketRequestFactory`.
- `START_TEST(onlineid)`:
  - `RoInitialize(RO_INIT_MULTITHREADED)` / `RoUninitialize()` around tests.

**Dependencies**
- WinRT APIs: `RoInitialize`, `RoGetActivationFactory`, `WindowsCreateString`, `WindowsDeleteString`.
- COM/WinRT interfaces from generated headers:
  - `windows.foundation.h`
  - `windows.security.authentication.onlineid.h`
- Wine test framework (`ok`, `win_skip`, `broken`).

**Integration role**
- Serves as ABI/contract verification for Wine’s OnlineId WinRT component against expected activation and interface availability.
- Uses skip-on-`REGDB_E_CLASSNOTREG` to tolerate unregistered runtimeclasses in some environments.

**Risks**
- Refcount assertions (`ref == 2`, `ref == 1`) are implementation-sensitive and can be brittle if internal ownership changes while behavior remains valid.
- In `test_TicketStatics`, pointer typing/release uses `IOnlineIdServiceTicketRequest*` while QI requests `IOnlineIdServiceTicketRequestFactory`; works only if COM layout assumptions hold, so it is fragile/readability-poor.
- `RoInitialize` expects `S_OK` only; environments returning alternate success codes could fail test unnecessarily.

**Study notes**
- Cross-check with Wine’s OnlineId implementation to confirm intended factory/object identity and refcount model.
- Compare with native Windows behavior for `REGDB_E_CLASSNOTREG` and `get_Default` error semantics to judge whether `broken(...)` patterns should be expanded.

