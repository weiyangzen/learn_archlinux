# Research: sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/iana/const.go

Source group: `group-034273-6feca4821e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/net/internal/iana/const.go`

**Purpose**
- Auto-generated constant table for IANA-managed networking identifiers in `golang.org/x/net/internal/iana`.
- Centralizes numeric values for:
  - DSCP/ECN codepoints
  - IP protocol numbers
  - address family numbers

**Important Symbols / Configuration**
- Generated-file guardrails:
  - Header: `// go generate gen.go`
  - `// Code generated ... DO NOT EDIT.`
- DSCP/ECN constants (e.g., `DiffServEF`, `DiffServAFxx`, `ECNTransport0/1`, `CongestionExperienced`).
- Protocol constants (e.g., `ProtocolTCP=6`, `ProtocolUDP=17`, `ProtocolIPv6=41`, `ProtocolSCTP=132`).
- Address family constants (e.g., `AddrFamilyIPv4=1`, `AddrFamilyIPv6=2`, plus higher private/service-family values like `16384+`).
- “Updated” comments embed snapshot dates (2017/2018), indicating registry sync point.

**Dependencies**
- No runtime dependencies or logic; pure compile-time constants.
- Indirect build dependency on generator workflow (`gen.go`) for refreshes.

**Integration Role**
- Provides canonical numeric identifiers for internal x/net codepaths that parse/build packet headers or protocol metadata.
- Reduces magic numbers and improves correctness/readability across vendored networking internals.

**Risks**
- Staleness risk: registry snapshots are dated; newer IANA assignments may be missing.
- Semantic ambiguity risk from intentional numeric aliases:
  - `ProtocolIP` and `ProtocolHOPOPT` both `0`
  - `ProtocolTTP` and `ProtocolIPTM` both `84`
- Vendor drift risk: updating Moby/vendor may silently change constants used elsewhere.

**Study Notes**
- Treat this file as generated data, not hand-maintained logic.
- When debugging protocol decoding, verify whether a value is absent due to outdated generated tables.
- Prefer symbol names over raw numbers in call sites to preserve meaning where aliases exist.

