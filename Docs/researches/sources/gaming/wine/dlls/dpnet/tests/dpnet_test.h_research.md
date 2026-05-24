# Research: sources/gaming/wine/dlls/dpnet/tests/dpnet_test.h

Source group: `group-018778-a4663e2d856d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/dpnet/tests/Makefile.in`
- **Purpose:** Defines the `dpnet.dll` test module build for Wine’s test harness.
- **Important symbols/config:** `TESTDLL = dpnet.dll`; `SOURCES = address.c client.c server.c thread.c`; `IMPORTS = dxguid uuid dpnet ole32 oleaut32 version advapi32`.
- **Dependencies:** Links DirectPlay (`dpnet`), COM/OLE runtime, GUID libs, version APIs, and Advapi (token/elevation use in helpers).
- **Integration role:** Aggregates all dpnet behavior tests into one test DLL.
- **Risks:** Missing/incorrect imports would fail link or runtime COM/WinAPI calls.
- **Study notes:** Import list hints which subsystems tests rely on (networking, COM, firewall/elevation, version-stub checks).

### FILE: `sources/gaming/wine/dlls/dpnet/tests/address.c`
- **Purpose:** Validates `IDirectPlay8Address` behavior: provider GUID handling, component add/query rules, URL serialization, duplication.
- **Important symbols/config:** `IID_Random` (custom GUID payload), `localhost`; functions `create_directplay_address`, `address_addcomponents`, `address_setsp`, `address_urlW`, `address_urlA`, `address_duplicate`.
- **Dependencies:** `dplay8.h`, Wine test macros, shared `is_stub_dll()` gate from `dpnet_test.h`.
- **Integration role:** Establishes address-object contract used by higher-level client/peer/server flows.
- **Risks:** Asserts exact HRESULTs, URL text ordering, and buffer-length semantics; these are strict and can be platform-variation sensitive.
- **Study notes:** Good reference for expected validation matrix (`E_POINTER` vs `DPNERR_*`) and “error must not mutate state” behavior.

### FILE: `sources/gaming/wine/dlls/dpnet/tests/client.c`
- **Purpose:** End-to-end coverage for `IDirectPlay8Client` and `IDirectPlay8Peer`, including enum/async/cancel paths, SP caps, player info, lobby objects, and close semantics.
- **Important symbols/config:** Globals `server`, `client`, `peer`, `lobbied`; shared `appguid`; loopback `localhost`; async tracking via `lastAsyncCode`, `lastAsyncHandle`, `enumevent`, `handlecnt`.
- **Dependencies:** `dplay8.h`, `dplobby8.h`, `winver.h`, firewall/elevation/stub helpers from `dpnet_test.h`; COM initialization required.
- **Integration role:** Central integration test: spins a server, probes client+peer API contracts against real host enumeration and callback delivery.
- **Risks:** Contains `todo_wine` and `flaky` expectations around async completion/cancel; timing-sensitive waits (`WaitForSingleObject(…,1000)`); firewall/elevation requirements can skip coverage.
- **Study notes:** Useful map of lifecycle invariants: uninitialized errors, sync vs async enum behavior, per-object async handle ownership, SP caps mutability (some fields effectively fixed).

### FILE: `sources/gaming/wine/dlls/dpnet/tests/dpnet_test.h`
- **Purpose:** Shared test helper interface for firewall/stub/elevation checks.
- **Important symbols/config:** `enum firewall_op { APP_ADD, APP_REMOVE }`; externs for `is_firewall_enabled`, `is_process_elevated`, `set_firewall`, `is_stub_dll`.
- **Dependencies:** Implementations live elsewhere (in this group, `server.c`).
- **Integration role:** Common preflight and environment-control API reused by `client`, `server`, and `thread` tests.
- **Risks:** Tight cross-file coupling; if helper signatures/behavior change, multiple tests break.
- **Study notes:** This header defines environment policy gates, not DirectPlay protocol logic.

### FILE: `sources/gaming/wine/dlls/dpnet/tests/server.c`
- **Purpose:** Tests `IDirectPlay8Server` behavior and provides shared environment helper implementations.
- **Important symbols/config:** `appguid`, `sessionname`, flags `nCreatePlayer/nDestroyPlayer`; tests `create_server`, `test_server_info`, `test_enum_service_providers`.
- **Dependencies:** DirectPlay COM APIs plus firewall COM (`netfw.h` interfaces like `INetFwMgr`, `INetFwAuthorizedApplications`) and version APIs for stub detection.
- **Integration role:** Server API validation and shared infra provider (`is_process_elevated`, `is_firewall_enabled`, `set_firewall`, `is_stub_dll`) consumed by other test files.
- **Risks:** Firewall rule mutation on host system (requires robust add/remove cleanup); some expectations marked `todo_wine`; helper failures can cause broad test skips.
- **Study notes:** `set_firewall()` authorizes both current test executable and `%SystemRoot%\System32\dpnsvr.exe`, explaining dual app entries.

### FILE: `sources/gaming/wine/dlls/dpnet/tests/thread.c`
- **Purpose:** Verifies `IDirectPlay8ThreadPool` singleton/initialization semantics and thread behavior under async `EnumHosts`.
- **Important symbols/config:** Counters `cnt_thread_create`, `cnt_thread_destroy`, `cnt_complete`; callback `DirectPlayThreadHandler`; tests `create_threadpool`, `test_enum_hosts`, `test_singleton`.
- **Dependencies:** DirectPlay client/address/threadpool COM objects; shared firewall/stub helpers.
- **Integration role:** Concurrency-focused complement to client/server tests, checking threadpool state changes and async operation completion signaling.
- **Risks:** Timing/race sensitivity; several `todo_wine` expectations on thread counts and callbacks; network loopback assumptions.
- **Study notes:** Demonstrates intended global-threadpool behavior: multiple COM instances, single initialized backend, and stable thread count across cancel operations.

