# Research: sources/base-system/glibc/include/arpa/nameser_compat.h

Source group: `group-002332-30d119732caf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/include/arpa/ftp.h`
- **Purpose**: Internal glibc wrapper that forwards to `inet/arpa/ftp.h`.
- **Important symbols/config**: No local symbols; acts as a re-export layer.
- **Dependencies**: `inet/arpa/ftp.h`.
- **Integration role**: Keeps internal include layout stable while using the canonical inet header content.
- **Risks**: Any API/ABI behavior comes from the included header; this file itself adds no guards or overrides.
- **Study notes**: Real protocol constants/macros for FTP must be examined in `inet/arpa/ftp.h`.

### `sources/base-system/glibc/include/arpa/inet.h`
- **Purpose**: Internal arpa/inet aggregation and hardening declarations on top of `inet/arpa/inet.h`.
- **Important symbols/config**:
  - Include guard pattern depends on `_ARPA_INET_H` being defined by the downstream header.
  - `_ISOMAC` gates internal-only declarations.
  - Pulls `bits/inet-fortified-decl.h` unconditionally (inside `!_ISOMAC`) for fortified declarations even when fortify is disabled upstream.
  - Internal entry points/aliases: `__inet_aton_exact`, `__inet_ntop`, `__inet_pton`, `__inet_makeaddr`, `__inet_network`.
  - Visibility controls: `libc_hidden_proto(...)` on both public and internal names.
- **Dependencies**: `inet/arpa/inet.h`, `bits/inet-fortified-decl.h`, `struct in_addr`, and public inet function types (`__typeof` usage).
- **Integration role**: Bridges installed/public inet APIs to glibc internal symbol namespace and hidden linkage strategy.
- **Risks**:
  - Guard coupling to another header defining `_ARPA_INET_H` is fragile if include ordering changes.
  - Hidden/internal alias mismatches could create subtle linkage issues.
- **Study notes**: Track where `__inet_aton_exact` and `__inet_*` are implemented and how fortify wrappers resolve calls under different build flags.

### `sources/base-system/glibc/include/arpa/nameser.h`
- **Purpose**: Internal resolver/nameserver extensions layered over `resolv/arpa/nameser.h`, with faster/internal parsing helpers.
- **Important symbols/config**:
  - `_ISOMAC` separates internal resolver machinery.
  - Declares `_ns_flagdata[]` and redefines `ns_msg_getflag` using mask/shift table.
  - Internal wire helpers: `__ns_get16`, `__ns_get32`, `__ns_name_ntop`, `__ns_name_unpack`, `__ns_samebinaryname`.
  - Hidden prototypes for many resolver APIs via `libresolv_hidden_proto` and `libc_hidden_proto`.
  - Packet parsing helpers:
    - `__ns_name_length_uncompressed`
    - `struct ns_rr_cursor` + inline readers (`rcode`, `ancount`, `nscount`, `adcount`, `qname`, `qtype`, `qclass`)
    - `__ns_rr_cursor_init`, `struct ns_rr_wire`, `__ns_rr_cursor_next`
- **Dependencies**: `resolv/arpa/nameser.h`, `string.h`, `stdint.h`, `netinet/in.h`, DNS constants/types (e.g., `NS_MAXCDNAME`).
- **Integration role**: Central internal DNS packet parsing contract used by libc/libresolv internals with hidden visibility and wire-format-safe helpers.
- **Risks**:
  - Inline accessors assume valid DNS header layout and previously validated packet bounds.
  - Cursor helpers depend on strict initialization invariants (`question count == 1`, full uncompressed question).
  - Name compression/uncompression paths are historically error-prone; malformed packet handling must be consistent (`EMSGSIZE` path).
- **Study notes**: Follow call graph for `__ns_rr_cursor_init/next` and compare with legacy `ns_*` parser flows to understand transition from macro-based parsing to structured cursor parsing.

### `sources/base-system/glibc/include/arpa/nameser_compat.h`
- **Purpose**: Internal compatibility wrapper for legacy nameserver compatibility header.
- **Important symbols/config**:
  - Includes `resolv/arpa/nameser_compat.h`.
  - Internal-only macro: `T_QUERY_A_AND_AAAA 439963904` (outside 16-bit RR type range; implementation-private sentinel).
- **Dependencies**: `resolv/arpa/nameser_compat.h`.
- **Integration role**: Preserves compatibility API while injecting a private pseudo-type for combined A/AAAA query handling.
- **Risks**: Accidental exposure or misuse of `T_QUERY_A_AND_AAAA` as real RR type could break assumptions.
- **Study notes**: Locate consumers of `T_QUERY_A_AND_AAAA` to understand where dual-stack query synthesis is implemented.

### `sources/base-system/glibc/include/arpa/telnet.h`
- **Purpose**: Internal forwarding header to `inet/arpa/telnet.h`.
- **Important symbols/config**: No local declarations.
- **Dependencies**: `inet/arpa/telnet.h`.
- **Integration role**: Include-path compatibility shim.
- **Risks**: None local; behavior entirely inherited.
- **Study notes**: Inspect downstream inet header for TELNET command/options constants.

### `sources/base-system/glibc/include/arpa/tftp.h`
- **Purpose**: Internal forwarding header to `inet/arpa/tftp.h`.
- **Important symbols/config**: No local declarations.
- **Dependencies**: `inet/arpa/tftp.h`.
- **Integration role**: Include-path compatibility shim.
- **Risks**: None local; behavior entirely inherited.
- **Study notes**: Protocol opcode/layout definitions live in the included inet header.

