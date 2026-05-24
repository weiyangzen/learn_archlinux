# Research: sources/base-system/nftables/tests/py/bridge/vlan.t.payload.netdev

Source group: `group-004194-b4ec4a376ed7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/bridge/chains.t`
- **Purpose / role:** Defines baseline bridge-family chain creation coverage for all filter hooks (`prerouting`, `input`, `forward`, `output`, `postrouting`).
- **Key symbols/config:** Chain declarations use `type filter hook ... priority 0`; table instance is `*bridge;test-bridge;...`.
- **Dependencies/integration:** Feeds parser + chain-instantiation path in the Python test harness; no rule expressions here.
- **Risks / study notes:** Good sentinel for hook availability regressions; if any hook support changes, many downstream bridge tests may fail early.

### `sources/base-system/nftables/tests/py/bridge/chains.t.payload`
- **Purpose / role:** Empty payload golden for `chains.t`.
- **Key symbols/config:** No VM instructions expected because only chains/tables are declared.
- **Dependencies/integration:** Confirms harness behavior for “declaration-only” tests.
- **Risks / study notes:** If compiler starts emitting payload artifacts for declarations, this file will need update.

### `sources/base-system/nftables/tests/py/bridge/ether.t`
- **Purpose / role:** Validates bridge-family Ethernet field matching/mangling and statement ordering behavior.
- **Key symbols/config:** `ether saddr/daddr`, `iiftype ether`, mixed `ip`+`ether` predicates, `ether saddr set ... drop`, and negative case for set-valued `ether daddr set {...}`.
- **Dependencies/integration:** Depends on bridge input chain and parser normalization (e.g., short MAC nibble normalized to full byte form).
- **Risks / study notes:** Tracks subtle canonicalization/order behavior; useful when touching parser reorder logic or link-layer mangle validation.

### `sources/base-system/nftables/tests/py/bridge/ether.t.json`
- **Purpose / role:** Golden JSON AST for accepted rules in `ether.t`.
- **Key symbols/config:** `match` on `payload` and `meta` (`iiftype`), plus `mangle` of `ether saddr`, terminal verdicts (`accept`, `drop`).
- **Dependencies/integration:** Couples CLI syntax to internal JSON representation used by nft JSON tests.
- **Risks / study notes:** Strong indicator of AST schema compatibility; field/protocol naming changes will break this immediately.

### `sources/base-system/nftables/tests/py/bridge/ether.t.json.output`
- **Purpose / role:** Checks normalized JSON output after parsing/pretty-printing.
- **Key symbols/config:** Shows canonical MAC formatting and omission of explicit `iiftype ether` from printed output.
- **Dependencies/integration:** Exercises round-trip serializer behavior, not just parser acceptance.
- **Risks / study notes:** Reveals optimizer/canonicalizer effects; regressions may appear as “missing” predicates even when semantically preserved.

### `sources/base-system/nftables/tests/py/bridge/ether.t.payload`
- **Purpose / role:** Verifies compiled rule VM for Ethernet/IP/TCP bridge matches and link-layer write.
- **Key symbols/config:** `meta load l4proto/protocol/iiftype`, `payload load` from transport/network/link headers, `payload write` for MAC rewrite.
- **Dependencies/integration:** Tied to netlink expression generation and bridge-family header offset logic.
- **Risks / study notes:** High-value for detecting backend changes in instruction ordering, implicit protocol guards, and payload write encoding.

### `sources/base-system/nftables/tests/py/bridge/icmpX.t`
- **Purpose / role:** Tests ICMP/ICMPv6 matching in bridge family, both explicit L3 protocol predicates and shorthand forms.
- **Key symbols/config:** `icmp type echo-request`, `icmpv6 type echo-request`, and explicit `ip protocol icmp` / `ip6 nexthdr icmpv6`.
- **Dependencies/integration:** Bridges parser alias resolution (`icmp`/`icmpv6`) with transport-level type matching.
- **Risks / study notes:** Useful for family-dependent protocol inference regressions.

### `sources/base-system/nftables/tests/py/bridge/icmpX.t.json`
- **Purpose / role:** AST golden for ICMP/ICMPv6 bridge matches.
- **Key symbols/config:** `payload.protocol` comparisons plus `payload.type` on `icmp`/`icmpv6`.
- **Dependencies/integration:** Captures symbolic protocol tokens before numeric normalization.
- **Risks / study notes:** Good reference for where symbolic names are expected in input JSON path.

### `sources/base-system/nftables/tests/py/bridge/icmpX.t.json.output`
- **Purpose / role:** Normalized JSON output golden for explicit protocol cases.
- **Key symbols/config:** Converts `icmp` to `1` and `icmpv6` to `58` in L3 protocol/nexthdr matches.
- **Dependencies/integration:** Serializer normalization check.
- **Risks / study notes:** Highlights symbolic-to-numeric conversion boundary; round-trip changes here may affect tooling that diff JSON outputs.

### `sources/base-system/nftables/tests/py/bridge/icmpX.t.payload`
- **Purpose / role:** VM-level verification of ICMP/ICMPv6 bridge matching paths.
- **Key symbols/config:** Explicit forms use `meta protocol` checks; shorthand forms show implicit ether-type + `meta l4proto` gating.
- **Dependencies/integration:** Depends on bridge dissector path for IPv4/IPv6 and L4 protocol extraction.
- **Risks / study notes:** Critical for validating implicit dependency insertion by compiler.

### `sources/base-system/nftables/tests/py/bridge/meta.t`
- **Purpose / role:** Covers bridge-specific metadata keys and protocol-scoped matching.
- **Key symbols/config:** `meta obrname`, `ibrname`, `ibrvproto`, `ibrpvid`, plus `meta protocol ip/ip6 udp dport 67`; negative checks for `meta broute set 1` and `meta ibrhwaddr`.
- **Dependencies/integration:** Depends on bridge meta key availability and hook/context legality.
- **Risks / study notes:** Good for permission/scope regressions on meta keys across chain types.

### `sources/base-system/nftables/tests/py/bridge/meta.t.json`
- **Purpose / role:** AST golden for valid bridge meta rules.
- **Key symbols/config:** `meta` key comparisons and mixed `meta protocol` + `udp dport` payload match; `vlan` normalized to `8021q`.
- **Dependencies/integration:** Tests parser alias normalization inside JSON AST.
- **Risks / study notes:** Sensitive to meta key naming changes (`obrname`/`ibrname` etc.) and alias handling.

### `sources/base-system/nftables/tests/py/bridge/meta.t.payload`
- **Purpose / role:** VM golden for bridge metadata loads and protocol+port filtering.
- **Key symbols/config:** `meta load bri_oifname`, `bri_iifname`, `bri_iifvproto`, `bri_iifpvid`; plus `meta load protocol/l4proto`.
- **Dependencies/integration:** Tied to kernel meta register mapping for bridge-only keys.
- **Risks / study notes:** Valuable when adjusting meta key backend enums or protocol-dispatch logic.

### `sources/base-system/nftables/tests/py/bridge/pass_up.t`
- **Purpose / role:** Tests “pass-up” behavior around bridge ingress hardware address metadata.
- **Key symbols/config:** Allowed: `ether daddr set meta ibrhwaddr`; disallowed reverse assignment to `meta ibrhwaddr`.
- **Dependencies/integration:** Depends on mutability/read-only semantics of `ibrhwaddr`.
- **Risks / study notes:** Protects against accidental write-enable of read-only bridge metadata.

### `sources/base-system/nftables/tests/py/bridge/pass_up.t.json`
- **Purpose / role:** AST golden for legal pass-up mangle rule.
- **Key symbols/config:** `mangle.key = ether daddr`, `mangle.value = meta ibrhwaddr`.
- **Dependencies/integration:** Verifies cross-domain assignment representation (meta -> payload).
- **Risks / study notes:** Useful for validating expression type compatibility checks.

### `sources/base-system/nftables/tests/py/bridge/pass_up.t.payload`
- **Purpose / role:** VM golden for copying `ibrhwaddr` into Ethernet destination MAC.
- **Key symbols/config:** `meta load ibrhwaddr` then `payload write ... @ link header + 0`.
- **Dependencies/integration:** Requires bridge prerouting context and correct link-header write sizing.
- **Risks / study notes:** Any offset/size mismatch here can corrupt L2 header rewrites.

### `sources/base-system/nftables/tests/py/bridge/redirect.t`
- **Purpose / role:** Minimal coverage for bridge redirection control via `broute`.
- **Key symbols/config:** `meta broute set 1` in `prerouting`.
- **Dependencies/integration:** Depends on hook legality (works in prerouting, rejected in `meta.t` input).
- **Risks / study notes:** Confirms context-sensitive write permissions for `broute`.

### `sources/base-system/nftables/tests/py/bridge/redirect.t.json`
- **Purpose / role:** AST golden for `broute` meta mangle.
- **Key symbols/config:** `mangle.key.meta=broute`, `value=1`.
- **Dependencies/integration:** Ensures parser maps redirect syntax to generic mangle form.
- **Risks / study notes:** Small but important for stable JSON schema around redirect features.

### `sources/base-system/nftables/tests/py/bridge/redirect.t.payload`
- **Purpose / role:** VM golden for setting bridge `broute` metadata.
- **Key symbols/config:** `immediate reg 1 0x01` then `meta set broute`.
- **Dependencies/integration:** Backend encoding check for meta-set operation.
- **Risks / study notes:** Regression here can silently break bridge redirect workflows.

### `sources/base-system/nftables/tests/py/bridge/reject.t`
- **Purpose / role:** Broad reject-behavior matrix for bridge family (icmp/icmpv6/icmpx/tcp reset/default reject/type constraints).
- **Key symbols/config:** Tests verdict variants, protocol-family compatibility, aliases (`ip6`/`ipv6`), and numerous `;fail` invalid combinations.
- **Dependencies/integration:** Exercises parser validation, family-aware reject mapping, and auto-default behavior.
- **Risks / study notes:** High regression surface; especially around default `reject`, `icmpx` abstraction, and tcp-reset preconditions.

### `sources/base-system/nftables/tests/py/bridge/reject.t.json`
- **Purpose / role:** AST goldens for accepted reject rules and relevant transformed forms.
- **Key symbols/config:** `reject` objects with `type/expr`, `reject:null`, meta/payload preconditions, and canonical `8021q` representation.
- **Dependencies/integration:** Captures front-end semantics before final output normalization.
- **Risks / study notes:** Good artifact to diff when reject grammar or aliases change.

### `sources/base-system/nftables/tests/py/bridge/reject.t.json.output`
- **Purpose / role:** Normalized JSON output for selected reject rules.
- **Key symbols/config:** Shows semantic rewriting: `ip protocol tcp` -> numeric `6`, plain `reject` -> explicit `icmpx port-unreachable`, and per-family default mapping.
- **Dependencies/integration:** Serializer + semantic canonicalization path.
- **Risks / study notes:** Can look surprising versus input (`reject:null`); essential to understand expected rewrites before flagging as bug.

### `sources/base-system/nftables/tests/py/bridge/reject.t.payload`
- **Purpose / role:** VM-level reject implementation coverage.
- **Key symbols/config:** Numeric `reject type/code` mappings for each variant, protocol guards (`0x0800`/`0x86dd`), tcp-reset encoded as `type 1 code 0`.
- **Dependencies/integration:** Ties high-level reject semantics to low-level opcodes and family checks.
- **Risks / study notes:** Crucial for correctness/security semantics; wrong type/code mapping changes on-wire control-plane behavior.

### `sources/base-system/nftables/tests/py/bridge/vlan.t`
- **Purpose / role:** Comprehensive VLAN/QinQ bridge+netdev grammar and semantics test.
- **Key symbols/config:** VLAN ID bounds, DEI/CFI/PCP checks, sets/ranges, dependency rules, nested `8021ad` + inner `8021q`, mangling (`vlan id set`), concatenations, counters.
- **Dependencies/integration:** Integrates bridge and netdev families in one test file (`input` + `ingress`/`egress`), stressing parser and dependency engine.
- **Risks / study notes:** Very high complexity; frequent source of regressions in dependency validation and header offset handling.

### `sources/base-system/nftables/tests/py/bridge/vlan.t.json`
- **Purpose / role:** AST golden for successful VLAN/QinQ expressions.
- **Key symbols/config:** Payload matches on `vlan` fields (`id/dei/pcp/type`), prefix/range/set/concat forms, counters, and mangle of VLAN ID.
- **Dependencies/integration:** Encodes canonical AST for complex expression composition.
- **Risks / study notes:** Excellent reference for advanced nft JSON shapes (concat sets, range objects, nested vlan type chains).

### `sources/base-system/nftables/tests/py/bridge/vlan.t.json.output`
- **Purpose / role:** Normalized output JSON for selected VLAN cases.
- **Key symbols/config:** Alias normalization (`vlan`->`8021q`), numeric protocol conversion (`ip protocol` -> `1/6`), and counter simplified to `null`.
- **Dependencies/integration:** Verifies output canonical form after parser/serializer passes.
- **Risks / study notes:** Distinguishes semantic equivalence from textual equivalence; expected diffs here should not be treated as regressions.

### `sources/base-system/nftables/tests/py/bridge/vlan.t.payload`
- **Purpose / role:** Bridge-family VM golden for VLAN parsing/matching/mangling and stacked VLAN traversal.
- **Key symbols/config:** EtherType checks (`0x8100`/`0x88a8`), bitmasks for VID/DEI/PCP, set lookups (`__set%d`), range ops, nested offset progression, VLAN ID rewrite preserving high TCI bits.
- **Dependencies/integration:** Depends on correct link-header offset math and payload bitwise operations.
- **Risks / study notes:** Core artifact for validating QinQ implementation details and data-plane-safe mangle behavior.

### `sources/base-system/nftables/tests/py/bridge/vlan.t.payload.netdev`
- **Purpose / role:** Netdev-family VM counterpart of VLAN tests, mainly for ingress path.
- **Key symbols/config:** Adds `meta iiftype == ether` guard before VLAN parsing; otherwise mirrors bridge payload logic.
- **Dependencies/integration:** Validates netdev frontend emits expected prechecks and same VLAN decode pipeline.
- **Risks / study notes:** Contains one notable inconsistency at end (`bridge test-bridge input` appears in netdev payload file), worth verifying as expected fixture quirk vs copy/paste error.

