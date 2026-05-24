# Research: sources/base-system/glibc/inet/arpa/telnet.h

Source group: `group-002344-8dcf1462ddad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/inet/arpa/ftp.h`
- **Purpose**: Legacy FTP protocol constant definitions (reply classes, transfer type/form/structure/mode, record/block markers) for code that implements or parses RFC-era FTP control/data behavior.
- **Important symbols/config**:
  - Reply class macros: `PRELIM`..`ERROR` (1..5).
  - Transfer parameters: `TYPE_*`, `FORM_*`, `STRU_*`, `MODE_*`.
  - Record/block framing tokens: `REC_*`, `BLK_*`, `BLK_BYTECOUNT`.
  - Optional name tables behind `#ifdef FTP_NAMES` (`typenames`, `formnames`, etc.).
- **Dependencies**: None beyond standard preprocessing; standalone protocol macro header.
- **Integration role**: Shared vocabulary between FTP client/server code and diagnostics; helps map numeric protocol fields to semantic categories.
- **Risks**:
  - `FTP_NAMES` arrays are definitions in-header, which can cause multiple-definition/link issues if enabled in multiple translation units.
  - Historic RFC reference (`RFC-765`) and legacy protocol semantics; modern FTP extensions are not represented.
- **Study notes**:
  - Treat as ABI/compat header, not an implementation.
  - If symbolic names are needed, prefer one TU owning `FTP_NAMES` or convert to `extern` pattern.

### `sources/base-system/glibc/inet/arpa/inet.h`
- **Purpose**: Public libc API declarations for IPv4/IPv6 address text/binary conversion and related legacy network-number helpers.
- **Important symbols/config**:
  - Core APIs: `inet_addr`, `inet_aton` (misc), `inet_ntoa`, `inet_pton`, `inet_ntop`.
  - Legacy network-number APIs: `inet_network`, `inet_makeaddr`, `inet_lnaof`, `inet_netof`, `inet_neta`, `inet_net_ntop`, `inet_net_pton`.
  - NSAP helpers: `inet_nsap_addr`, `inet_nsap_ntoa`.
  - Feature gating: `__USE_MISC` controls non-XNS extensions; fortify include under `__USE_FORTIFY_LEVEL > 0`.
  - Local typedef guard for `socklen_t`.
- **Dependencies**:
  - Includes `<features.h>` and `<netinet/in.h>` (`struct in_addr`, `in_addr_t`).
  - Uses glibc macros/attributes (`__BEGIN_DECLS`, `__THROW`, deprecation attribute, fortify hooks).
- **Integration role**: Central arpa interface consumed by userland networking code for parsing/formatting addresses; bridges historical BSD APIs and modern `inet_pton/ntop`.
- **Risks**:
  - `inet_ntoa` returns pointer to internal storage (thread-safety/reentrancy caveat).
  - `inet_addr` ambiguity (`INADDR_NONE` collision) and IPv4-only limitations.
  - Deprecated API (`inet_neta`) indicates migration expectation.
- **Study notes**:
  - Prefer `inet_pton`/`inet_ntop` for new code.
  - Read together with `bits/inet-fortified.h` for fortified behavior and diagnostics.

### `sources/base-system/glibc/inet/arpa/telnet.h`
- **Purpose**: Comprehensive TELNET protocol constants and helper macros for command bytes, options, subnegotiation qualifiers, linemode SLC, authentication, and encryption negotiation.
- **Important symbols/config**:
  - Command bytes: `IAC`, `DO/DONT/WILL/WONT`, `SB/SE`, control commands (`AYT`, `IP`, etc.).
  - Option IDs: `TELOPT_*` (0..39 plus `EXOPL`), `NTELOPTS`.
  - Mapping helpers/macros: `TELCMD_OK`, `TELCMD`, `TELOPT_OK`, `TELOPT`.
  - Linemode/SLC constants: `LM_*`, `MODE_*`, `SLC_*`, flags (`SLC_ACK`, `SLC_FLUSH*`).
  - Auth/encrypt enums and name helpers: `AUTHTYPE_*`, `ENCRYPT_*`, `ENCTYPE_*`.
  - Optional in-header arrays via `TELCMDS`, `TELOPTS`, `SLC_NAMES`, `AUTH_NAMES`, `ENCRYPT_NAMES`.
- **Dependencies**: No required includes; macro-only header with optional global array definitions.
- **Integration role**: Protocol dictionary for telnet daemons/clients and troubleshooting tools, enabling parse/emit of negotiated options and suboptions.
- **Risks**:
  - Same multiple-definition pattern when option/name arrays are enabled in multiple TUs.
  - Security-related options (`AUTHENTICATION`, `ENCRYPT`) are historical and weak by modern standards; presence does not imply secure implementation.
  - Large legacy surface increases risk of inconsistent interpretation across implementations.
- **Study notes**:
  - Separate protocol constants from local convenience bits (`MODE_FLOW`, etc.) when auditing behavior.
  - For modern systems, telnet usage is mainly compatibility/legacy maintenance.

### `sources/base-system/glibc/inet/arpa/tftp.h`
- **Purpose**: TFTP wire-format definitions: opcodes, fixed segment size, packet header layout, and standard error codes.
- **Important symbols/config**:
  - `SEGSIZE` = 512 (classic data block size).
  - Opcodes: `RRQ`, `WRQ`, `DATA`, `ACK`, `ERROR`.
  - Packed `struct tftphdr` with unions for request/data/error packet views.
  - Field alias macros: `th_block`, `th_code`, `th_data`, `th_msg`, etc.
  - Error codes: `EUNDEF`..`ENOUSER`.
- **Dependencies**: No external includes required here; relies on compiler support for `__attribute__((__packed__))`.
- **Integration role**: Low-level packet construction/parsing contract for TFTP implementations.
- **Risks**:
  - Packed struct + zero-length arrays (`char ...[0]`) are compiler-extension-dependent and can be brittle for strict portability/tooling.
  - Uses `short` for opcode/code fields; code must handle network byte order explicitly outside this header.
  - `SEGSIZE` reflects baseline TFTP, not negotiated option extensions (e.g., larger blocksize).
- **Study notes**:
  - Verify callers perform correct `htons`/`ntohs`.
  - Prefer careful bounds checks when accessing variable tail data via `th_data`/`th_stuff`.

