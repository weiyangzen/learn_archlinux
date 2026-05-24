# Research: sources/gaming/wine/dlls/wbemprox/tests/Makefile.in

Source group: `group-019613-c45c303b5cfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wbemprox/tests/Makefile.in`
- **Purpose:** Declares the `wbemprox` test module build inputs for Wine’s test system.
- **Important symbols/configuration:**
  - `TESTDLL = wbemprox.dll` ties tests to the `wbemprox` component.
  - `IMPORTS = uuid oleaut32 ole32 user32 advapi32` pulls COM/automation/security/runtime dependencies needed by WMI-style tests.
  - `SOURCES = query.c services.c` defines the two compiled test units.
- **Dependencies:** Wine test infrastructure + core COM/OLE/advapi Win32 libraries.
- **Integration role:** Build glue that ensures both API-surface tests (`services.c`) and query/class behavior tests (`query.c`) are compiled into the wbemprox test target.
- **Risks:** Missing/changed import libs or source list drift can silently drop coverage from CI.
- **Study notes:** Use this file first to map test entry points and linked runtime surface before diving into test logic.

## FILE: `sources/gaming/wine/dlls/wbemprox/tests/query.c`
- **Purpose:** Large end-to-end conformance suite for `IWbemServices`/`IWbemClassObject` behavior in Wine `wbemprox`, focused on query parsing/execution, class property typing, method invocation, async paths, and namespace coverage.
- **Important symbols/configuration:**
  - Core helpers: `exec_query`, `_check_property` (+ `check_property` macros), `check_ip_address_order`, custom async `IWbemObjectSink` (`sink_vtbl`).
  - Entry point: `START_TEST(query)` initializes COM/security, connects to namespaces (`ROOT\\CIMV2`, later `ROOT\\DEFAULT`, plus `ROOT\\WMI` and storage namespace via dedicated tests), sets proxy blanket, runs broad test matrix.
  - Query semantics coverage: `SELECT`, `LIKE`, `ASSOCIATORS OF`, malformed object paths, semisync/async behavior, enumeration behavior (`Next`, `Reset`, property enumeration).
  - Class coverage includes many Win32/WMI providers (`Win32_Process`, `Win32_Service`, `Win32_OperatingSystem`, `Win32_NetworkAdapter*`, `StdRegProv`, `__SystemSecurity`, `MSFT_PhysicalDisk`, etc.).
- **Dependencies:**
  - COM/WMI APIs (`wbemcli.h`, `objidl.h`, `ocidl.h`), OLE automation/BSTR/VARIANT/SAFEARRAY, security APIs (`sddl.h`, well-known SID helpers), Win32 process and registry APIs.
  - Wine test macros (`ok`, `todo_wine`, `broken`, `win_skip`, `trace`).
- **Integration role:** Primary behavioral contract test for Wine’s WMI provider emulation; guards parser behavior, typing fidelity (VARTYPE/CIMTYPE), method signatures/return values, and cross-namespace availability expectations.
- **Risks:**
  - Environment-sensitive/flaky expectations (host OS version, privileges, installed providers/classes, hardware inventory differences).
  - Many `todo_wine`/`broken` branches indicate known divergence from native; refactors can regress subtle compatibility contracts.
  - Tests invoke side-effecting methods (`StartService`, `CreateProcess`, registry and restore APIs), increasing nondeterminism/sandbox sensitivity.
- **Study notes:**
  - Start with helper functions and macros; they define most assertion semantics.
  - Track tests by category: query parser, enumeration mechanics, class schema typing, method invocation, async.
  - Pay attention to case-insensitivity and path-format tests; they encode compatibility quirks likely to break during parser cleanup.

## FILE: `sources/gaming/wine/dlls/wbemprox/tests/services.c`
- **Purpose:** Focused API-level tests for service/locator/context plumbing: `IWbemLocator::ConnectServer`, `IClientSecurity` QI/refcount behavior, `IWbemContext` value and enumeration behavior, and namespace availability.
- **Important symbols/configuration:**
  - `EXPECT_REF` macro validates COM refcount expectations.
  - `test_IClientSecurity` checks interface identity, release ordering, and expected ref transitions (with `todo_wine` where Wine diverges).
  - `test_IWbemLocator` validates many namespace/path syntaxes and expected HRESULTs, including malformed UNC/path variants and case/separator flexibility.
  - `test_IWbemContext` validates key-value semantics, case-insensitive key lookup, overwrite behavior, and enumeration API status (some `todo_wine`).
  - `test_namespaces` probes canonical namespace availability (`ROOT\\CIMV2`, `ROOT\\WMI`, optional Win8+ namespaces).
- **Dependencies:** COM instantiation (`CoCreateInstance`), WMI interfaces (`IWbemLocator`, `IWbemServices`, `IWbemContext`, `IClientSecurity`), Wine test harness.
- **Integration role:** Verifies foundational COM/WMI connection semantics that `query.c` relies on; effectively a lower-level contract layer for namespace resolution and context handling.
- **Risks:**
  - Refcount assertions are brittle if implementation changes ownership subtly.
  - Namespace/path expected HRESULTs can vary by platform/provider and may require `broken` handling updates.
- **Study notes:**
  - Read alongside `query.c` startup logic; this file explains many connection/proxy assumptions used there.
  - Treat `todo_wine` blocks as known gaps and likely future implementation targets.

