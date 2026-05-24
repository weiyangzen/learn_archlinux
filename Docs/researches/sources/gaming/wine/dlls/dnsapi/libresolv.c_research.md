# Research: sources/gaming/wine/dlls/dnsapi/libresolv.c

Source group: `group-018770-7c0a02d64435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dnsapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `dnsapi` implementation (`dnsapi.dll`) plus Unix sidecar (`dnsapi.so`).
- **Important config/symbols**:
  - `MODULE = dnsapi.dll`, `UNIXLIB = dnsapi.so`, `IMPORTLIB = dnsapi`.
  - `DELAYIMPORTS = netapi32` (NetBIOS fallback path depends on delayed load).
  - `UNIX_LIBS = $(RESOLV_LIBS)` ties Unix backend to system resolver libs.
  - `SOURCES`: `libresolv.c`, `main.c`, `name.c`, `query.c`, `record.c`.
- **Dependencies**: Wine build system, `RESOLV_LIBS`, optional resolver headers/libs on host.
- **Integration role**: Defines dual-world architecture: Win32-facing DLL + Unix resolver bridge.
- **Risks**: Feature coverage depends on `HAVE_RESOLV`; missing resolver support degrades runtime behavior.
- **Study notes**: Start here to understand compilation boundaries and why resolver code is split.

## `sources/gaming/wine/dlls/dnsapi/dnsapi.h`
- **Purpose**: Internal shared header for dnsapi implementation and Unix-call parameter ABI.
- **Important symbols/configuration**:
  - Charset conversion helpers: `strdup_aw/uw/wa/wu/au/ua`.
  - Unix call payload structs: `get_searchlist_params`, `get_serverlist_params`, `query_params`.
  - `enum unix_funcs` indexes dispatch table shared with `libresolv.c`.
  - `RESOLV_CALL(func, params)` wraps `WINE_UNIX_CALL`.
- **Dependencies**: Win32 char conversion APIs, Wine unixlib glue (`wine/unixlib.h`), DNS structs from `windns.h`.
- **Integration role**: Contract layer between PE-side dnsapi code and Unix backend function table.
- **Risks**: Memory ownership is manual for conversion helpers; bad caller discipline can leak/free wrong charset allocations.
- **Study notes**: Track `enum unix_funcs` order carefully; it must match `__wine_unix_call_funcs` arrays.

## `sources/gaming/wine/dlls/dnsapi/dnsapi.spec`
- **Purpose**: Export table defining implemented vs stubbed public `dnsapi.dll` entrypoints.
- **Important symbols/configuration**:
  - Many APIs marked `@ stub` (unimplemented).
  - Implemented exports include key paths: `DnsQuery_*`, `DnsQueryConfig`, `DnsExtractRecordsFromMessage_*`, `DnsRecord*`, `DnsValidateName_*`, etc.
  - Calling conventions and ordinal export metadata are fixed here.
- **Dependencies**: Wine loader/spec tooling; implementation files must match signatures.
- **Integration role**: User-visible compatibility surface for Windows applications.
- **Risks**: Large stub surface can cause app feature gaps despite successful symbol resolution.
- **Study notes**: Use this as quick capability matrix before diving into C files.

## `sources/gaming/wine/dlls/dnsapi/libresolv.c`
- **Purpose**: Unix backend implementing resolver/searchlist/serverlist/query via libc resolver (`res_*` APIs).
- **Important symbols/configuration**:
  - `init_resolver()` initializes `_res`.
  - `map_options()` maps `DNS_QUERY_*` flags to `RES_*` flags, with multiple `FIXME` unimplemented options.
  - `resolv_get_searchlist`, `resolv_get_serverlist`, `resolv_set_serverlist`, `resolv_query`.
  - Dispatch tables: `__wine_unix_call_funcs` and WOW64 variant `__wine_unix_call_wow64_funcs`.
- **Dependencies**: `resolv.h`, `arpa/nameser.h`, `_res` global state, Wine NTSTATUS/error mapping, sockaddr/DNS_ADDR types.
- **Integration role**: Backend invoked by `RESOLV_CALL(...)` from `query.c`/config paths.
- **Risks**:
  - Global `_res.options` mutation can have thread/ordering side effects.
  - Partial flag mapping diverges from Windows semantics.
  - Platform-specific resolver structure paths (`HAVE_*` branches) are fragile.
- **Study notes**: Compare `HAVE_RES_GETSERVERS` and fallback branch for portability behavior.

## `sources/gaming/wine/dlls/dnsapi/main.c`
- **Purpose**: DLL entry/init plus miscellaneous dnsapi entrypoints, mostly stubs.
- **Important symbols/configuration**:
  - `DllMain`: calls `__wine_init_unix_call()`, warns if no libresolv support.
  - Context APIs (`DnsAcquireContextHandle_*`) return dummy `0xdeadbeef`.
  - Cache/modify/replace/service APIs mostly `FIXME` stubs with success or false placeholders.
- **Dependencies**: Wine init glue, debug logging, WinDNS type definitions.
- **Integration role**: Provides exported shell for APIs not implemented elsewhere; startup hook for Unix bridge.
- **Risks**:
  - Stubbed APIs may falsely report success, hiding unsupported behavior.
  - Dummy context handle can break callers expecting real stateful context.
- **Study notes**: Treat this file as compatibility scaffolding, not functional DNS logic.

## `sources/gaming/wine/dlls/dnsapi/name.c`
- **Purpose**: Name comparison and DNS name validation logic (`A/UTF8/W` variants).
- **Important symbols/configuration**:
  - `DnsNameCompare_W`: case-insensitive ordinal compare, trims trailing dots.
  - `DnsValidateName_W`: state-flag parser enforcing format-specific rules (`DnsNameDomain`, `Wildcard`, `SrvRecord`, etc.).
  - Invalid character set and constraints: label length, total length, dot rules, extended chars, underscore/asterisk handling.
- **Dependencies**: NLS/string APIs (`CompareStringOrdinal`, `lstrlenW`, conversion helpers).
- **Integration role**: Common validation utilities used by higher-level DNS consumers/apps.
- **Risks**:
  - Behavior is policy-heavy and may not fully match Windows edge cases/IDN semantics.
  - ASCII-centric validation (`>127 => extended`) can reject internationalized forms.
- **Study notes**: Validation flags (`HAS_*`) are the core mental model for format outcomes.

## `sources/gaming/wine/dlls/dnsapi/query.c`
- **Purpose**: Query orchestration APIs (`DnsQuery_*`, `DnsQueryConfig`, partial `DnsQueryEx`).
- **Important symbols/configuration**:
  - `DnsQuery_UTF8` is primary path: literal IP short-circuit for A/AAAA, optional custom server set, Unix resolver call, DNS header RCODE mapping.
  - NetBIOS fallback: `do_query_netbios()` when A lookup gets NXDOMAIN and `DNS_QUERY_NO_NETBT` not set.
  - `DnsQuery_A/W` are charset wrappers around UTF-8 core.
  - `DnsQueryConfig` supports hostname/domain lookups and DNS server/searchlist retrieval.
- **Dependencies**: `RESOLV_CALL(...)`, record conversion (`DnsRecordSetCopyEx`), message parse functions, NetBIOS (`netapi32`/`nb30.h`), IP parse helpers.
- **Integration role**: Main runtime entrypoint translating Windows DNS API calls into Unix resolver + Wine record model.
- **Risks**:
  - `DnsQueryEx` unimplemented.
  - Fixed 4096-byte response buffer may truncate large responses.
  - Server override and fallback behaviors may differ from native Windows.
- **Study notes**: Follow call chain: `DnsQuery_W/A -> DnsQuery_UTF8 -> RESOLV_CALL(query) -> DnsExtractRecordsFromMessage_*`.

## `sources/gaming/wine/dlls/dnsapi/record.c`
- **Purpose**: DNS record parsing, copying, comparison, set operations, and freeing.
- **Important symbols/configuration**:
  - Debug helpers: `debugstr_type`, `debugstr_section`.
  - Packet parsing primitives: `get_name`, `skip_record`, `extract_rdata`, `extract_record`, `extract_message_records`.
  - API surface: `DnsExtractRecordsFromMessage_*`, `DnsRecordCopyEx`, `DnsRecordSetCopyEx`, `DnsRecordCompare`, `DnsRecordSetCompare`, `DnsRecordListFree`, `DnsRecordSetDetach`.
- **Dependencies**: DNS wire-format constants/structs, charset converters, Wine memory/logging utilities.
- **Integration role**: Converts raw DNS responses into Windows-style `DNS_RECORD` linked lists and manages their lifecycle.
- **Risks**:
  - Some RR types are `FIXME`/unimplemented in `extract_rdata`.
  - Complex per-type allocation/free paths are error-prone.
  - `DnsRecordSetCompare` performs nested comparisons and may over-report diffs for multi-record sets.
- **Study notes**: This is the densest logic; review parse+allocation invariants alongside free paths per RR type.

