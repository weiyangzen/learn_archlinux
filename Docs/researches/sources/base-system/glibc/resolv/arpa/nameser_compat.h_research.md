# Research: sources/base-system/glibc/resolv/arpa/nameser_compat.h

Source group: `group-002561-fc5c792e6b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/resolv/arpa/nameser.h`

**Purpose**
Defines the core DNS resolver protocol interface used by glibc resolver code: wire-format constants, DNS enums (sections/opcodes/rcodes/types/classes), message/record structs, byte-order marshaling macros, and parser/name utility function declarations.

**Important symbols and configuration**
- Size/format constants: `NS_PACKETSZ`, `NS_HFIXEDSZ`, `NS_QFIXEDSZ`, `NS_RRFIXEDSZ`, `NS_CMPRSFLGS`, `NS_DEFAULTPORT`.
- Section model: `ns_sect` (`ns_s_qd`, `ns_s_an`, `ns_s_ns`, `ns_s_ar`) with update aliases.
- Parsed handles:
  - `ns_msg` (opaque-ish parse state; comments warn external code to use accessors).
  - `ns_rr` (parsed RR metadata and `rdata` pointer).
- Accessors/macros: `ns_msg_*`, `ns_rr_*`, endian-safe wire helpers `NS_GET16/32`, `NS_PUT16/32`.
- Protocol enums:
  - Flags `ns_flag`
  - Opcode `ns_opcode`
  - RCODE `ns_rcode` (including EDNS/TSIG-related values)
  - RR types `ns_type` (large registry snapshot)
  - Class `ns_class`
- TSIG-related structs/constants: `ns_tsig_key`, `ns_tcp_tsig_state`, `NS_TSIG_*`.
- API surface: parse (`ns_initparse`, `ns_parserr`), skip (`ns_skiprr`), print/format helpers, name pack/unpack/compress functions.
- Deprecation control: `__NAMESER_DEPRECATED` differs for `_LIBC` vs external consumers.

**Dependencies**
- Includes `sys/param.h`, `sys/types.h`, `stdint.h`.
- Uses glibc declaration wrappers `__BEGIN_DECLS`, `__END_DECLS`, `__THROW`, and attribute macro `__attribute_deprecated__`.
- Depends on matching implementation tables/functions (notably `_ns_flagdata` and comments referencing `ns_parse.c` sync requirements).
- Includes `arpa/nameser_compat.h` for legacy aliases.

**Integration role**
- Central contract header for resolver/parser internals and external BSD-style resolver consumers.
- Bridges modern enum/macro interface with legacy compatibility layer.
- Used by code that reads/writes DNS wire packets, decomposes compressed names, and iterates RR sections.

**Risks**
- Macro parsing helpers (`NS_GET*`/`NS_PUT*`) do pointer arithmetic without bounds checks; caller must enforce packet limits.
- `ns_msg` is documented as opaque but structurally exposed; misuse of internal fields can break across versions.
- Enum/type registry can age vs current IANA DNS type assignments.
- Deprecated APIs remain declared; downstream code may continue using obsolete behavior.
- TSIG structs reference external `struct dst_key` and legacy algorithm constant (`HMAC-MD5`) with security/maintenance implications.

**Study notes**
- Treat `ns_initparse` + `ns_parserr` + accessor macros as the canonical safe usage path.
- Pay attention to comments requiring synchronization with parser implementation (`ns_parserecord`, `ns_flagdata`).
- Distinguish DNS wire compressed names (`ns_name_unpack/uncompress`) from presentation conversion (`ns_name_ntop/pton`).

---

## `sources/base-system/glibc/resolv/arpa/nameser_compat.h`

**Purpose**
Provides backward-compatibility aliases and legacy wire-header view (`HEADER`) mapping old resolver names/macros onto the newer `nameser.h` namespace.

**Important symbols and configuration**
- Legacy DNS header struct: `HEADER` with bitfields for flags/opcode/rcode and count fields.
- Endianness-dependent bit layout via `#if __BYTE_ORDER == ...` for big vs little/PDP.
- Macro aliases:
  - Packet constants (`PACKETSZ`, `MAXDNAME`, etc.) -> `NS_*`
  - Section/opcode/rcode/update operation names (`S_ZONE`, `QUERY`, `NOERROR`, `ADD`, `DELETE`)
  - RR type/class aliases (`T_A`, `T_AAAA`, `C_IN`, `C_ANY`, etc.)
  - Byte helpers (`GETSHORT`, `PUTLONG`) -> `NS_GET16`, `NS_PUT32`.

**Dependencies**
- Includes `<endian.h>`.
- Assumes `nameser.h` is already in scope (all aliases target `NS_*` and `ns_*` symbols defined there).

**Integration role**
- Compatibility shim for older BSD/BIND-style resolver codebases that still use historic symbol names.
- Helps glibc keep source-level compatibility while internally standardizing on `ns_*` APIs.

**Risks**
- `HEADER` uses compiler/ABI-sensitive bitfields; even with endian guards, bitfield packing is fragile for wire protocol handling.
- Alias-heavy surface can hide which modern symbol is actually used, making maintenance/debugging harder.
- Legacy naming may encourage continued use of older patterns instead of safer parser APIs from `nameser.h`.

**Study notes**
- Prefer direct `ns_*` APIs for new code; treat this header as migration support.
- If debugging flag interpretation bugs, inspect `__BYTE_ORDER` path and confirm no direct raw-cast of packet buffers to `HEADER` in unsafe contexts.

