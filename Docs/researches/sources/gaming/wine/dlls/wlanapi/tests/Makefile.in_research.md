# Research: sources/gaming/wine/dlls/wlanapi/tests/Makefile.in

Source group: `group-019809-05c15b89bc1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wlanapi/tests/Makefile.in`

- **Purpose**: Declares the WLAN API test module build inputs for Wine’s test system.
- **Important symbols/configuration**:
  - `TESTDLL = wlanapi.dll`: binds tests to the `wlanapi` DLL test target.
  - `IMPORTS = wlanapi`: links test binary against WLAN API import library.
  - `SOURCES = wlanapi.c`: single test source file compiled into this test unit.
- **Dependencies**: Wine test build framework plus exported `wlanapi` symbols.
- **Integration role**: Minimal wiring layer so `wlanapi.c` tests are discovered/built/run in Wine’s DLL test suite.
- **Risks**:
  - Very narrow source set; missing files here means tests are silently absent.
  - Coupling to import name (`wlanapi`) can break if DLL/import naming changes.
- **Study notes**:
  - This file is declarative only; behavior expectations are entirely in `wlanapi.c`.

### FILE: `sources/gaming/wine/dlls/wlanapi/tests/wlanapi.c`

- **Purpose**: Validates Wine’s `wlanapi` behavior against Windows semantics for handle lifecycle, memory API behavior, and interface enumeration.
- **Important symbols/configuration**:
  - `test_WlanOpenHandle()`: checks version negotiation, reserved-parameter rejection, invalid-parameter handling, multiple opens, and close semantics.
  - `test_WlanAllocateFreeMemory()`: checks `WlanAllocateMemory(0)` failure + last-error behavior, normal allocation/free, and `WlanFreeMemory(NULL)` safety.
  - `test_WlanEnumInterfaces()`: validates parameter checks and successful enumeration contract (`WLAN_INTERFACE_INFO_LIST` ownership/frees).
  - `START_TEST(wlanapi)`: global gate; skips all tests if WLAN service is inactive (`ERROR_SERVICE_NOT_ACTIVE`).
  - XP compatibility branch (`is_xp`) captures historical behavior differences in `WlanOpenHandle`.
- **Dependencies**:
  - Win32/WLAN headers: `<windows.h>`, `<wlanapi.h>`.
  - Wine test framework: `"wine/test.h"` (`ok`, `skip`, `win_skip`, `trace`, debug string helpers).
  - Runtime dependency on WLAN service and potentially available wireless interfaces.
- **Integration role**:
  - Acts as conformance regression coverage for Wine’s `dlls/wlanapi` implementation.
  - Encodes expected Windows error codes (`ERROR_NOT_SUPPORTED`, `ERROR_INVALID_PARAMETER`, `ERROR_INVALID_HANDLE`, etc.), guarding API compatibility.
- **Risks**:
  - Environment-sensitive outcomes (service state, hardware presence) reduce deterministic coverage in CI.
  - XP special-case logic may age poorly if platform assumptions drift.
  - Tests focus on selected APIs only; broader WLAN API surface remains unverified here.
- **Study notes**:
  - Key behavioral detail: Windows may check service state before client version validity.
  - Memory ownership pattern is explicit: successful `WlanEnumInterfaces` output must be released via `WlanFreeMemory`.
  - The test suite emphasizes error-code fidelity as primary compatibility signal.

