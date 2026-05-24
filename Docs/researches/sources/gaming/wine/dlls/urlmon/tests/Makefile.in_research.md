# Research: sources/gaming/wine/dlls/urlmon/tests/Makefile.in

Source group: `group-019535-3cd82eec2f73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/urlmon/tests/Makefile.in`

- **Purpose:** Build configuration for the `urlmon` Wine test module.
- **Important symbols/configuration:**
  - `TESTDLL = urlmon.dll` ties tests to URLMON behavior.
  - `IMPORTS = urlmon wininet ole32 oleaut32 shlwapi user32 advapi32` defines runtime DLL dependencies.
  - `SOURCES` includes `generated.c`, `misc.c`, `protocol.c`, `sec_mgr.c`, `stream.c`, `uri.c`, `url.c`.
- **Dependencies:** Core COM/OLE and networking-related Wine/Windows components via imports.
- **Integration role:** Entry point for compiling and linking this test suite into Wine’s test harness.
- **Risks:** Missing/changed imports or source list drift can silently drop coverage or break linking.
- **Study notes:** Use this file first to understand test module composition and cross-file coverage scope.

## `sources/gaming/wine/dlls/urlmon/tests/generated.c`

- **Purpose:** Auto-generated ABI/packing conformance checks for URLMON-related types.
- **Important symbols/configuration:**
  - Generated from `tools/winapi/tests.dat` (explicit “do not edit”).
  - Compile-time assertion helpers: `TEST_TYPE_SIZE`, `TEST_FIELD_OFFSET`, `TEST_TYPE_ALIGN`, etc.
  - Architecture split via `#ifdef _WIN64` for pointer-size/layout differences.
  - Validates structures/types like `BINDINFO`, `RemBINDINFO`, `RemFORMATETC`, pointer typedefs.
  - `START_TEST(generated)` only calls `test_pack()`.
- **Dependencies:** `urlmon.h`, Wine test framework (`wine/test.h`), compiler alignment builtins/macros.
- **Integration role:** Guards wire/COM marshalling compatibility by asserting exact struct sizes/offsets.
- **Risks:** As generated code, manual edits are lost; stale generator input can freeze wrong expectations.
- **Study notes:** This file checks binary layout only, not runtime behavior; pair with `misc.c` for semantic/API behavior.

## `sources/gaming/wine/dlls/urlmon/tests/misc.c`

- **Purpose:** Large behavioral test suite for URLMON APIs, COM interfaces, MIME sniffing, URL parsing, feature control, and marshalling.
- **Important symbols/configuration:**
  - Dynamic API binding via `GetProcAddress` into function pointers (`pCoInternetParseUrl`, `pFindMimeFromData`, `pObtainUserAgentString`, etc.; one by ordinal `445`).
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`) enforce callback/control-flow ordering.
  - Extensive static test vectors:
    - `parse_tests` for schema/security/domain/path/rootdocument parsing.
    - `mime_tests`/`mime_tests2` for content sniffing precedence and signature detection.
    - Feature-control tables (`default_feature_tests`, `internet_feature_tests`).
  - Custom COM stubs:
    - `IInternetProtocolInfo` and class factories for protocol namespace behavior.
    - `IBindStatusCallbackEx` + marshaling thread for `BINDINFO`/`STGMEDIUM` marshaling semantics.
- **Dependencies:** `urlmon`, COM/OLE (`ole2.h`, `IBindCtx`, `IMoniker`, `IStream`), Win32 registry/process/thread APIs, Wine test helpers (`ok`, `todo_wine`, `broken`, `win_skip`).
- **Integration role:** Main regression/conformance suite for URLMON implementation fidelity versus Windows behavior, including legacy/version-conditional behavior.
- **Risks:**
  - Environment/version sensitivity (many `win_skip`, `todo_wine`, `broken` paths).
  - Registry mutation in feature tests (`HKCU`/`HKLM` FeatureControl); privilege-dependent and stateful caching behavior.
  - Uses `TerminateThread` in marshaling test, which can leak/skip normal cleanup.
  - Hardcoded UA/version assumptions may age as platform behavior changes.
  - Test logic subtlety: some loops query `query_info_tests[0].url` while asserting against per-index expectations.
- **Study notes:**
  - Prioritize understanding MIME detection precedence: data signatures vs URL/proposed MIME.
  - Track namespace registration stacking/unregistration order (`RegisterNameSpace`/`UnregisterNameSpace`).
  - Feature-control tests model real IE caching quirks; behavior is process-lifetime sensitive.
  - Marshaling sections are key for cross-apartment correctness of `BINDINFO` and `STGMEDIUM` fields.

