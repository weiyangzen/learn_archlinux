# Research: sources/gaming/wine/dlls/inetmib1/inetmib1.spec

Source group: `group-018914-eb1697193ff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/inetmib1/Makefile.in`
- **Purpose**: Build definition for Wine’s `inetmib1.dll` SNMP extension module.
- **Important config/symbols**:
  - `MODULE = inetmib1.dll`
  - `IMPORTS = snmpapi ws2_32`
  - `DELAYIMPORTS = iphlpapi` (load IP Helper APIs lazily)
  - `SOURCES = main.c`
- **Dependencies**:
  - Hard link-time: SNMP API, Winsock.
  - Delay-loaded runtime: IP Helper (`GetIfTable`, `GetIpAddrTable`, etc. in `main.c`).
- **Integration role**: Connects this DLL into Wine’s build + import graph; delay import matches runtime use of network stack introspection.
- **Risks**:
  - If `iphlpapi` entrypoints differ/missing on target, failures surface at first call (not module load).
- **Study notes**:
  - Keep this aligned with any new source files or added Win32 imports from `main.c`.

---

### `sources/gaming/wine/dlls/inetmib1/inetmib1.spec`
- **Purpose**: Export table for the DLL’s SNMP extension entrypoints.
- **Important config/symbols**:
  - Implemented exports: `SnmpExtensionInit`, `SnmpExtensionQuery`.
  - Stubbed exports: `SnmpExtensionInitEx`, `SnmpExtensionTrap`.
- **Dependencies**:
  - Consumer-side compatibility with Windows SNMP extension contract.
- **Integration role**: Defines ABI surface used by SNMP service/clients in Wine.
- **Risks**:
  - Stubbed functions may break apps expecting trap/initEx behavior.
- **Study notes**:
  - Confirm whether upstream Wine intends partial parity here; trap support is explicitly absent.

---

### `sources/gaming/wine/dlls/inetmib1/main.c`
- **Purpose**: Core implementation of MIB-II SNMP query handling via Win32 IP Helper snapshots.
- **Important symbols/configuration**:
  - Entry points: `SnmpExtensionInit`, `SnmpExtensionQuery`, `DllMain`.
  - Dispatch table: `supportedIDs[]` (must stay lexicographically sorted).
  - OID helpers: `getItemFromOid`, `getItemAndIntegerInstanceFromOid`, `getItemAndInstanceFromTable`, `setOidWithItem*`.
  - Data mapping: `structToAsnValue` + per-table maps (`mib2IfEntryMap`, `mib2IpMap`, etc.).
  - Snapshot globals: `ifTable`, `ipAddrTable`, `ipRouteTable`, `ipNetTable`, `udpTable`, and stats structs.
- **Dependencies**:
  - SNMP utils (`SnmpUtilOid*`, `SnmpUtilAsnAnyCpy`) for ASN/OID management.
  - IP Helper API (`GetIfTable`, `GetIpStatistics`, `GetUdpTable`, etc.) for metric/table retrieval.
  - Winsock byte-order ops (`ntohl`, `htons`, `ntohs`) for OID/table key comparisons.
- **Integration role**:
  - Implements Wine’s `inetmib1` subagent behavior for MIB-II branches:
    - interfaces (`1.3.6.1.2.1.2.*`)
    - IP (`...4.*`), ICMP (`...5`), TCP (`...6`), UDP (`...7`)
  - `SnmpExtensionQuery` resolves best matching OID prefix and handles GET/GETNEXT traversal across implementations.
- **Risks**:
  - **State freshness**: tables/stats are mostly captured at init; long-lived process may serve stale values.
  - **Ordering assumptions**: table lookups use `bsearch` and comparator ordering; correctness depends on IP Helper returning sorted data as expected.
  - **Potential indexing bug**: in `mib2IpNetQuery`, mapping uses `&ipNetTable[tableIndex - 1]` instead of `&ipNetTable->table[tableIndex - 1]`, which looks suspicious and worth validating.
  - **Partial feature parity**: SET requests are read-only; some SNMP extension exports are stubbed (from `.spec`).
  - **Duplicate-key traversal**: GETNEXT intentionally skips duplicate-key rows to avoid loops, causing potentially incomplete enumeration.
- **Study notes**:
  - Good file to trace Wine SNMP behavior: start at `SnmpExtensionQuery` then jump into each `mib2*Query`.
  - The OID parsing helpers encode most protocol semantics; verify edge cases there first when debugging GETNEXT behavior.
  - Keep `supportedIDs[]` sorted; binary search in `findSupportedQuery` relies on it.

