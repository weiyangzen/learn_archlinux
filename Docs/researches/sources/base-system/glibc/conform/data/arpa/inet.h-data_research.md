# Research: sources/base-system/glibc/conform/data/arpa/inet.h-data

Source group: `group-002264-9b41f156c539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/conform/data/arpa/inet.h-data`

### Purpose
Conformance-spec data for `arpa/inet.h` in glibc’s test/conformance framework. It encodes which types, macros, functions, and allowed dependent headers must be visible when non-ISO/POSIX/XPG4 feature modes are active.

### Important symbols / configuration
- Feature guard:
  - Active only when **none** of these are defined: `ISO`, `ISO99`, `ISO11`, `ISO23`, `POSIX`, `XPG4`.
  - This means checks target “legacy/BSD-ish extensions” exposure rather than strict standards profiles.
- Required types:
  - `in_port_t` (expected 16-bit width comment)
  - `in_addr_t` (expected 32-bit width comment)
  - `uint32_t`, `uint16_t`
- Required macros:
  - `INET_ADDRSTRLEN`
  - `INET6_ADDRSTRLEN`
- Declared networking conversion/address APIs:
  - byte-order: `htonl`, `htons`, `ntohl`, `htons` (note duplicate `htons`, missing `ntohs` in this snippet)
  - text/binary and legacy IPv4 routines: `inet_addr`, `inet_lnaof`, `inet_makeaddr`, `inet_netof`, `inet_network`, `inet_ntoa`, `inet_ntop`, `inet_pton`
- Allowed includes:
  - `netinet/in.h`
  - `inttypes.h`

### Dependencies
- Depends on socket/network type ecosystem (`struct in_addr`, `socklen_t`) indirectly from networking headers.
- Depends on fixed-width integer typedef availability (`uint16_t`, `uint32_t`), permitted via `inttypes.h`.

### Integration role
This file is a declarative input to glibc conformance machinery, not runtime library code. It drives automated checks that `arpa/inet.h` exports the expected API surface under selected feature-test macro combinations.

### Risks / anomalies
- Possible typo/inconsistency: `htons` appears twice; typical set should include `ntohs`.
- Width requirements for `in_port_t`/`in_addr_t` are expressed in comments, so enforcement relies on the conformance harness behavior rather than C type declarations in this file.
- Legacy IPv4 APIs (`inet_addr`, `inet_ntoa`, etc.) remain listed; portability/security guidance often prefers newer interfaces (`inet_pton`/`inet_ntop`), but this is expected for conformance coverage.

### Study notes
- Compare this data with the actual `arpa/inet.h` header and feature-test macro logic to confirm exposure gating.
- Verify whether duplicate `htons` is intentional in this dataset format or a real defect in test expectations.
- Cross-check neighboring conformance data files for how strict profiles (`POSIX`, `ISO*`) differ in symbol exposure.

