# Research: sources/gaming/wine/dlls/hnetcfg/tests/Makefile.in

Source group: `group-018880-707fbdda688e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/hnetcfg/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `hnetcfg.dll` and lists its test source file.
- **Important symbols/configuration:**  
  - `TESTDLL = hnetcfg.dll` ties this test target to the `hnetcfg` DLL test suite.  
  - `IMPORTS = ole32 uuid oleaut32 advapi32 mpr` declares required runtime DLL imports for COM, OLE automation, GUIDs, registry/security helpers, and network provider APIs.  
  - `SOURCES = policy.c` sets a single test translation unit.
- **Dependencies:** Build-time and runtime dependency on Wine test framework and COM/OLE/network-related Windows APIs via imported DLLs.
- **Integration role:** Entry point for Wine’s test build system to compile and link the `policy.c` tests into the `hnetcfg` test binary.
- **Risks:** Missing import entries or wrong `TESTDLL` mapping can cause link/runtime failures even when test code is correct.
- **Study notes:** This file is minimal but defines the contract between test code and Wine’s test harness; imports reveal external API surface used by tests.

## `sources/gaming/wine/dlls/hnetcfg/tests/policy.c`
- **Purpose:** COM conformance/regression tests for firewall (`netfw`) and UPnP NAT (`natupnp`) interfaces exposed through `hnetcfg`.
- **Important symbols/configuration:**  
  - `get_refcount()` probes COM lifetime behavior via `AddRef/Release`.  
  - `test_policy2_rules()` validates `INetFwPolicy2`, `INetFwRules`, enum behavior, service restriction, and pointer/ref semantics.  
  - `test_interfaces()` checks class/interface availability and expected `E_NOINTERFACE` boundaries for `INetFwMgr`, `INetFwPolicy`, `INetFwPolicy2`.  
  - `test_NetFwAuthorizedApplication()` tests path validation/normalization and `ProcessImageFileName` get/put behavior.  
  - `test_static_port_mapping_collection()` deeply validates `IStaticPortMappingCollection` args, error codes, enumeration, add/remove behavior, and protocol case-sensitivity (`"UDP"` valid, `"udp"` invalid).  
  - `test_IUPnPNAT()` verifies `IUPnPNAT` sub-objects and platform variance (`E_NOTIMPL` accepted on Windows 8.1 for dynamic mappings).  
  - `test_manager()` checks `INetFwMgr_IsPortAllowed` output variant types.  
  - `START_TEST(policy)` initializes COM, runs all tests, uninitializes COM.
- **Dependencies:** `windows.h`, `ole2.h`, `oleauto.h`, `olectl.h`, `wine/test.h`, `netfw.h`, `natupnp.h`; COM classes like `CLSID_NetFwMgr`, `CLSID_NetFwPolicy2`, `CLSID_UPnPNAT`, `CLSID_NetFwAuthorizedApplication`.
- **Integration role:** Acts as behavior-spec tests for Wine’s `hnetcfg` implementation and compatibility checks against Windows behavior, including expected failures via `todo_wine`/`win_skip`.
- **Risks:**  
  - Environment-sensitive behavior (UPnP gateway presence, OS differences) can make outcomes conditional.  
  - Hard-coded expectations for HRESULTs and case handling may drift if upstream Windows behavior changes.  
  - COM object availability differences can hide regressions behind skips.
- **Study notes:**  
  - Error-path assertions are a major part of compatibility coverage, not just success paths.  
  - `todo_wine` markers identify known Wine gaps and are key targets for implementation progress.  
  - Enum and reference-count checks are important for COM correctness beyond API signatures.

