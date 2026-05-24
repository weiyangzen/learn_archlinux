# Research: sources/gaming/wine/dlls/nsi/tests/Makefile.in

Source group: `group-019234-6bf05b12053b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/nsi/tests/Makefile.in`
- Purpose: Builds the Wine test module for NSI (`nsi.dll` test suite).
- Important symbols/configuration:
  - `TESTDLL = nsi.dll` targets NSI test binary.
  - `IMPORTS = nsi uuid iphlpapi ws2_32` links NSI API + GUID + IP helper + Winsock dependencies.
  - `SOURCES = nsi.c` defines a single test source file.
- Dependencies: Wine test build system conventions (`Makefile.in` variables), NSI/IP helper/Winsock import libs.
- Integration role: Registers NSI conformance tests into Wine’s DLL test pipeline.
- Risks: Minimal here; primary risk is link/runtime dependency drift if imported DLL APIs or struct contracts change.
- Study notes: Treat this file as harness metadata; substantive behavior is entirely in `nsi.c`.

## `sources/gaming/wine/dlls/nsi/tests/nsi.c`
- Purpose: End-to-end conformance tests for Wine NSI behavior against Windows networking APIs/tables (NDIS/IP/TCP/UDP) and change notification semantics.
- Important symbols/configuration:
  - Helpers: `expect_bounded()` validates counter values across time windows; `unstable()` relaxes assertions for volatile fields, especially non-interactive runs.
  - Core NSI API coverage: `NsiAllocateAndGetTable`, `NsiGetAllParameters`, `NsiGetAllParametersEx`, `NsiGetParameter`, `NsiGetParameterEx`, `NsiEnumerateObjectsAllParameters`, `...Ex`, `NsiRequestChangeNotification`, `NsiCancelChangeNotification`.
  - Modules/tables heavily exercised:
    - NDIS: `NPI_MS_NDIS_MODULEID`, `NSI_NDIS_IFINFO_TABLE`, `NSI_NDIS_INDEX_LUID_TABLE`
    - IPv4/IPv6: compartment, IP stats, ICMP stats, unicast, neighbour, forward, interface tables
    - TCP/UDP: stats and endpoint/connection tables
  - Variable struct-size probing: many tests try multiple `rw_size`/`dyn_size` values using `FIELD_OFFSET(...)` to handle historical/partial layouts.
- Dependencies:
  - Windows networking headers/types: `winsock2.h`, `iphlpapi.h`, `netioapi.h`, `ws2ipdef.h`, `netiodef.h`, `iptypes.h`.
  - Wine internals/testing: `wine/nsi.h`, `wine/test.h`, NT status types.
  - Compares NSI results to `GetIfTable2`, `GetIpStatisticsEx`, `GetIcmpStatisticsEx`, `GetUnicastIpAddressTable`, `GetIpNetTable2`, `GetIpForwardTable2`, `GetIpInterfaceTable`, `GetExtendedTcpTable`, `GetExtendedUdpTable`.
- Integration role:
  - Acts as a compatibility contract between Wine’s NSI implementation and observable Windows IP Helper outputs.
  - Validates both data correctness and API behavior (errors like `ERROR_FILE_NOT_FOUND`, `ERROR_MORE_DATA`, async cancellation behavior).
  - Exercises IPv4 and IPv6 paths throughout.
- Risks:
  - Flakiness from live counters/state changes; mitigated via double-sampling and bounded checks but still timing-sensitive.
  - Order assumptions: many comparisons are index-based between independent snapshots/tables.
  - Platform/version variability acknowledged (e.g., pre-Win10 1709 IP interface layout; `todo_wine` for IPv6 neighbour behavior and notification parameter validation).
  - Potential false negatives/positives when table contents mutate between repeated NSI/IPHLPAPI calls.
- Study notes:
  - Good map of NSI table schema expectations (key/rw/dynamic/static split and offset-based field access).
  - Key behavioral patterns to preserve when modifying NSI implementation:
    - tolerate multiple historical struct sizes,
    - preserve error-code semantics,
    - keep change notification handle/overlapped behavior consistent,
    - maintain parity with IP Helper representations for both families.

