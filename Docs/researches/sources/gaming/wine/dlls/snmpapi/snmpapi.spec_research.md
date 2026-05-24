# Research: sources/gaming/wine/dlls/snmpapi/snmpapi.spec

Source group: `group-019477-3425d93ae9b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/snmpapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `snmpapi.dll` compatibility module.
- **Important symbols/config**:
  - `MODULE = snmpapi.dll`
  - `IMPORTLIB = snmpapi`
  - `EXTRADLLFLAGS = -Wb,--prefer-native`
  - `SOURCES = main.c`
- **Dependencies**: Wine build system (`Makefile.in` conventions, winebuild flags).
- **Integration role**: Declares a single-compilation-unit DLL whose exports are later defined by `snmpapi.spec`.
- **Risks**:
  - `--prefer-native` means native Windows `snmpapi` may override builtin behavior; Wine implementation gaps can stay hidden until native DLL is absent.
  - Single-source layout concentrates all utility/service logic in one file, making regressions broad-impact.
- **Study notes**: Track this file together with `snmpapi.spec` to understand what is truly shipped vs stubbed.

### `sources/gaming/wine/dlls/snmpapi/main.c`
- **Purpose**: Partial implementation of SNMPAPI utility/runtime functions for Wine (memory helpers, ASN/OID/VarBind copy/free/compare/print, uptime shim).
- **Important symbols/configuration**:
  - Internal helpers: `asn_any_copy`, `asn_any_free`.
  - Lifecycle: `DllMain` sets `startTime`; `SnmpSvcGetUptime` returns centiseconds since DLL load.
  - Exported utility surface: `SnmpUtilMem*`, `SnmpUtilAsnAny*`, `SnmpUtilOctets*`, `SnmpUtilOid*`, `SnmpUtilVarBind*`, `SnmpUtilIdsToA`, `SnmpUtilOidToA`, print helpers.
  - Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(snmpapi)`.
- **Dependencies**:
  - Win32/Wine headers: `windef.h`, `winbase.h`, `snmp.h`, `wine/debug.h`.
  - CRT: `malloc/realloc/free`, `memcpy/memset`, `sprintf/strcat/strlen`.
- **Integration role**: Supplies concrete implementations for the non-stub exports listed in `snmpapi.spec`; acts as compatibility glue for apps using classic Windows SNMP utility APIs.
- **Risks**:
  - `SnmpUtilOctetsNCmp` compares `count` bytes without checking string lengths (possible out-of-bounds reads).
  - `SnmpUtilVarBindListCpy` failure cleanup uses unsigned decrement (`--i`) and can underflow when `i==0`; also misses freeing first copied element in other failure cases.
  - `SnmpUtilIdsToA` uses static buffers (`oid`, `one`): non-reentrant/thread-unsafe and truncates long OIDs.
  - `SnmpUtilDbgPrint` is effectively unimplemented (`FIXME`, ignores varargs payload formatting).
  - Semantics mismatch is documented: uptime is since DLL attach, not SNMP service start.
  - `SnmpUtilPrintAsnAny` uses `object.idLength` in `ASN_BITS`/`ASN_OPAQUE` spacing logic (likely wrong union field usage).
- **Study notes**:
  - Prioritize fuzz/negative tests around copy/free + partial-failure cleanup paths.
  - Compare behavior against native Windows for edge cases: null pointers, zero-length buffers, and long OIDs.

### `sources/gaming/wine/dlls/snmpapi/snmpapi.spec`
- **Purpose**: Export map for `snmpapi.dll` (entrypoints + calling conventions + stub declarations).
- **Important symbols/configuration**:
  - Many `SnmpSvc*` and Unicode conversion APIs are `stub`.
  - Implemented exports marked `stdcall` and linked to `main.c` functions.
  - `SnmpUtilDbgPrint` correctly marked `varargs` (matches the C implementation note).
- **Dependencies**: Wine spec/winebuild pipeline that generates export thunks and loader-visible symbols.
- **Integration role**: Defines the externally visible contract; determines which APIs are callable vs hard unimplemented at runtime.
- **Risks**:
  - Large stub surface can break applications that depend on SNMP service-side APIs.
  - Any spec/signature drift from `snmp.h` or implementation can cause ABI-level failures.
- **Study notes**:
  - Use this file as the authoritative checklist for implementation coverage and compatibility gaps.
  - Useful next pass: map every `stub` to app impact severity (startup blocker vs optional feature).

