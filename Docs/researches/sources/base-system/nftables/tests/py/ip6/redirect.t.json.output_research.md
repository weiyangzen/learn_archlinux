# Research: sources/base-system/nftables/tests/py/ip6/redirect.t.json.output

Source group: `group-004200-4951b9c6fe81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/py/ip6/mh.t`
- **Purpose:** Source test vector for IPv6 Mobility Header (`mh`) expression parsing/validation in `ip6` and `inet` families.
- **Important symbols/config:** Exercises `mh` fields `nexthdr`, `hdrlength`, `type`, `reserved`, `checksum`; covers scalar, inequality, ranges, sets, protocol-name aliases, and named MH types.
- **Dependencies/integration:** Feeds expected AST (`.json`) and lowered payload IR (`.payload.*`) generation in nftables Python test harness.
- **Risks/study notes:** Alias normalization is critical (`icmp` -> `1` here); broad set coverage helps catch enum mapping drift and negated-set semantics regressions.

## FILE: `sources/base-system/nftables/tests/py/ip6/mh.t.json`
- **Purpose:** Expected JSON AST for accepted rules in `mh.t`.
- **Important symbols/config:** Uses `exthdr` with `name: "mh"` and field-specific `match`; includes `set` and `range` encodings and string protocol/type forms.
- **Dependencies/integration:** Compared against parser JSON output before netlink lowering.
- **Risks/study notes:** String-vs-numeric representation intentionally mixed to test canonicalization path.

## FILE: `sources/base-system/nftables/tests/py/ip6/mh.t.json.output`
- **Purpose:** Canonicalized JSON output expectations after parser normalization.
- **Important symbols/config:** Demonstrates name-to-number conversion in `nexthdr` sets and `icmp` normalization to `1`.
- **Dependencies/integration:** Validates “pretty/normalized output” stage, not initial input AST form.
- **Risks/study notes:** Good reference for expected ordering/normalization behavior in emitted sets.

## FILE: `sources/base-system/nftables/tests/py/ip6/mh.t.payload.inet`
- **Purpose:** Expected low-level rule payload for `inet` table rules using `mh`.
- **Important symbols/config:** Includes `meta nfproto == 0x0a` guard plus `exthdr load ipv6` from MH base offset `@ 135` with field offsets `+0..+4`; set lookups for collections.
- **Dependencies/integration:** Confirms family-gated lowering path for dual-stack `inet`.
- **Risks/study notes:** Offsets/widths (1-byte vs 2-byte checksum) are regression-sensitive.

## FILE: `sources/base-system/nftables/tests/py/ip6/mh.t.payload.ip6`
- **Purpose:** Expected low-level payload for pure `ip6` family `mh` rules.
- **Important symbols/config:** Same MH field extraction logic as `inet` path but without `nfproto` gate.
- **Dependencies/integration:** Verifies ip6-native compiler backend output.
- **Risks/study notes:** Useful baseline to diff against `inet` output and isolate family-guard differences.

## FILE: `sources/base-system/nftables/tests/py/ip6/redirect.t`
- **Purpose:** Parser/semantic tests for IPv6 `redirect` statement in NAT output hook.
- **Important symbols/config:** Covers empty redirect, port targets, port ranges/maps, NAT flags (`random`, `persistent`, `fully-random`), terminal-statement constraints, and fail cases.
- **Dependencies/integration:** Drives JSON AST expectations and payload flag encoding checks.
- **Risks/study notes:** Flag ordering normalization and “redirect must be terminal” semantics are key failure points.

## FILE: `sources/base-system/nftables/tests/py/ip6/redirect.t.json`
- **Purpose:** Expected AST for valid redirect rules.
- **Important symbols/config:** `redirect` object with optional `flags`, `port`, `range`, and `map`; also composes with match/counter/vmap expressions.
- **Dependencies/integration:** Validates parser structure for complex redirect composition.
- **Risks/study notes:** Mixed scalar/list encoding for flags in source AST is later normalized in `.json.output`.

## FILE: `sources/base-system/nftables/tests/py/ip6/redirect.t.json.output`
- **Purpose:** Canonical output form for redirect-related AST normalization.
- **Important symbols/config:** Reorders flags to canonical sequence and normalizes protocol alias (`tcp` -> `6`) in `ip6 nexthdr`.
- **Dependencies/integration:** Asserts stable output formatting/canonicalization for round-tripping.
- **Risks/study notes:** Sorting/normalization bugs surface here even if parser accepts input.

## FILE: `sources/base-system/nftables/tests/py/ip6/redirect.t.payload.ip6`
- **Purpose:** Expected netlink VM-like instructions for IPv6 redirect.
- **Important symbols/config:** Uses `[ redir ]` plus flag bitmasks (`0x4/0x8/0x10` combinations), `proto_min/proto_max` for port/range, map lookups, and protocol guards.
- **Dependencies/integration:** Verifies nat expression lowering to kernel instruction format.
- **Risks/study notes:** Flag bitmask composition and register assignment for mapped ports are high-value checks.

## FILE: `sources/base-system/nftables/tests/py/ip6/reject.t`
- **Purpose:** IPv6 `reject` statement behavior tests.
- **Important symbols/config:** ICMPv6 reject reasons, numeric code aliasing, TCP reset form, and explicit invalid forms (`host-unreachable`, IPv4 `icmp`).
- **Dependencies/integration:** Ensures family-correct reject reason validation.
- **Risks/study notes:** Default `reject` semantics differ by family; this file confirms IPv6 defaults.

## FILE: `sources/base-system/nftables/tests/py/ip6/reject.t.json`
- **Purpose:** Expected AST for accepted reject expressions.
- **Important symbols/config:** `reject` object with `type` and optional `expr`; includes meta mark + TCP reset combo.
- **Dependencies/integration:** Parser-level contract for reject syntax.
- **Risks/study notes:** Numeric `icmpv6 3` is mapped to named `addr-unreachable` in expected AST.

## FILE: `sources/base-system/nftables/tests/py/ip6/reject.t.json.output`
- **Purpose:** Canonicalized output expectations for reject rules.
- **Important symbols/config:** Bare `reject` normalized to explicit `icmpv6 port-unreachable`; mark hex normalized to decimal.
- **Dependencies/integration:** Validates output normalization layer.
- **Risks/study notes:** Important for tooling that compares normalized rule exports.

## FILE: `sources/base-system/nftables/tests/py/ip6/reject.t.payload.ip6`
- **Purpose:** Low-level reject instruction expectations.
- **Important symbols/config:** Encodes ICMPv6 reject as `type 0 code X`; TCP reset as `type 1 code 0` with TCP protocol guard.
- **Dependencies/integration:** Backend lowering correctness for reject actions.
- **Risks/study notes:** Code mapping must stay aligned with userspace symbolic names.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt.t`
- **Purpose:** IPv6 Routing Header (`rt`) exthdr match tests for `ip6` and `inet`.
- **Important symbols/config:** Fields `nexthdr`, `hdrlength`, `type`, `seg-left`; scalar/range/set/negation and alias forms.
- **Dependencies/integration:** Mirrors MH-style matrix for RT header parsing/lowering coverage.
- **Risks/study notes:** Large combinatorial coverage helps detect field-offset or operator lowering regressions.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt.t.json`
- **Purpose:** Expected AST definitions for `rt.t` valid rules.
- **Important symbols/config:** `exthdr` with `name: "rt"` and field-specific match payloads.
- **Dependencies/integration:** Parser acceptance/shape contract.
- **Risks/study notes:** Mixed symbolic/numeric forms deliberately preserved pre-normalization.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt.t.json.output`
- **Purpose:** Canonical output for RT nexthdr symbolic inputs.
- **Important symbols/config:** Converts protocol-name sets and `icmp` alias to numeric values.
- **Dependencies/integration:** Output normalization assertions.
- **Risks/study notes:** Confirms stable canonical ordering of protocol IDs.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt.t.payload.inet`
- **Purpose:** Expected lowered instructions for RT matches in `inet`.
- **Important symbols/config:** `nfproto` guard + `exthdr load ipv6 @ 43 + offset` (`+0..+3`) and set/range operations.
- **Dependencies/integration:** Tests dual-stack family discrimination plus RT extraction offsets.
- **Risks/study notes:** Offset base `43` is critical (IPv6 Routing Header location semantics).

## FILE: `sources/base-system/nftables/tests/py/ip6/rt.t.payload.ip6`
- **Purpose:** `ip6`-family payload expectations for RT rules.
- **Important symbols/config:** Same RT field extraction/range/set logic without `nfproto` gate.
- **Dependencies/integration:** Backend reference for direct IPv6 path.
- **Risks/study notes:** Good comparator against `inet` variant for only-family-delta verification.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt0.t`
- **Purpose:** Route metadata (`rt nexthop`) family-type validation tests.
- **Important symbols/config:** Rejects IPv4 nexthop literal; accepts IPv6 literal and canonical rewrite `rt ip6 nexthop`.
- **Dependencies/integration:** Parser semantic checks for route key family correctness.
- **Risks/study notes:** Guards against ambiguous family inference bugs.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt0.t.json`
- **Purpose:** Expected AST for accepted `rt ip6 nexthop` match.
- **Important symbols/config:** `rt` node with `family: "ip6"`, `key: "nexthop"`.
- **Dependencies/integration:** Route-metadata expression parser contract.
- **Risks/study notes:** Family tag presence is essential for deterministic lowering.

## FILE: `sources/base-system/nftables/tests/py/ip6/rt0.t.payload`
- **Purpose:** Lowered payload for IPv6 nexthop route match.
- **Important symbols/config:** `rt load nexthop6` then 128-bit compare.
- **Dependencies/integration:** Backend translation for route key retrieval.
- **Risks/study notes:** Distinguishes `nexthop6` path from IPv4 route key path.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t`
- **Purpose:** IPv6 set/map declaration and usage tests across `ip6`, `inet`, and `netdev`.
- **Important symbols/config:** Typed sets (`ipv6_addr`, intervals), concatenations, dynamic set/map add/delete, tuple keys, map values (`mark`, `ipv6_addr . inet_service`), and invalid element checks.
- **Dependencies/integration:** Exercises parser, type checker, and dynset lowering across families/hooks.
- **Risks/study notes:** Strong coverage for type-safety and interval validation edge cases.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t.json`
- **Purpose:** AST expectations for rule statements that consume/update sets/maps.
- **Important symbols/config:** `@set` membership, concatenated keys, `set` ops (`add/delete`), and `map` ops with computed data.
- **Dependencies/integration:** Validates high-level rule AST for dynset/map expressions.
- **Risks/study notes:** Concat operand ordering is semantically significant.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t.payload`
- **Purpose:** Placeholder payload file with no entries for this test subset.
- **Important symbols/config:** Empty content.
- **Dependencies/integration:** Indicates backend expectations are split into family-specific payload files.
- **Risks/study notes:** No direct assertions here; avoid assuming missing coverage.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t.payload.inet`
- **Purpose:** Lowered `inet` payload for set/map membership and dynset operations.
- **Important symbols/config:** `nfproto` gate, IPv6 saddr/daddr loads, concat across registers, `dynset add/delete`, map data source from `meta mark` or immediates.
- **Dependencies/integration:** Validates dynamic update support in dual-stack context.
- **Risks/study notes:** Register packing for concatenated keys/data is easy to regress.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t.payload.ip6`
- **Purpose:** `ip6` family lowering for same set/map scenarios.
- **Important symbols/config:** Direct payload loads (no family guard), lookup and dynset operations mirroring inet logic.
- **Dependencies/integration:** Baseline native IPv6 dynset behavior.
- **Risks/study notes:** Useful to isolate whether failures are family-guard related vs dynset core logic.

## FILE: `sources/base-system/nftables/tests/py/ip6/sets.t.payload.netdev`
- **Purpose:** `netdev` ingress lowering for IPv6 set/map operations.
- **Important symbols/config:** Ethernet protocol guard `0x86dd` before IPv6 field loads; then lookup/dynset logic.
- **Dependencies/integration:** Confirms hook-specific protocol gating in netdev path.
- **Risks/study notes:** Netdev path has distinct metadata key (`protocol`) and can diverge from `inet/ip6`.

## FILE: `sources/base-system/nftables/tests/py/ip6/snat.t`
- **Purpose:** IPv6 SNAT parsing tests with address range + port range/singleton.
- **Important symbols/config:** `snat to [addr]-[addr]:port[-port]` forms under postrouting NAT.
- **Dependencies/integration:** Feeds AST and payload checks for NAT parameter binding.
- **Risks/study notes:** Combined addr+port range lowering is sensitive to register sequencing.

## FILE: `sources/base-system/nftables/tests/py/ip6/snat.t.json`
- **Purpose:** AST expectations for valid SNAT rules.
- **Important symbols/config:** `snat.addr.range` and `snat.port` as range or scalar.
- **Dependencies/integration:** Parser contract for NAT target structure.
- **Risks/study notes:** Confirms mixed-range representations are accepted and preserved.

## FILE: `sources/base-system/nftables/tests/py/ip6/snat.t.payload.ip6`
- **Purpose:** Low-level SNAT instruction expectations.
- **Important symbols/config:** TCP protocol/dport match, immediate IPv6 min/max addresses, port min/max, then `nat snat ip6 ... flags 0x2`.
- **Dependencies/integration:** NAT backend encoding verification.
- **Risks/study notes:** Address/port register binding errors would break translation silently.

## FILE: `sources/base-system/nftables/tests/py/ip6/srh.t`
- **Purpose:** Segment Routing Header (`srh`) field validation tests.
- **Important symbols/config:** `last-entry`, `flags`, `tag`, `sid[index]`; boundary checks for 8-bit/16-bit ranges and invalid overflow cases.
- **Dependencies/integration:** Parser/type/range validation for SRH-specific exthdr support.
- **Risks/study notes:** Indexing syntax (`sid[1]`, `sid[2]`) and range limits are primary correctness points.

## FILE: `sources/base-system/nftables/tests/py/ip6/srh.t.json`
- **Purpose:** AST expectations for valid SRH rules.
- **Important symbols/config:** `exthdr` with `name: "srh"` and fields including indexed `sid[...]`; set entries include nested ranges.
- **Dependencies/integration:** Parser-level SRH expression shape.
- **Risks/study notes:** Hex literal handling for `tag` is tested before normalization.

## FILE: `sources/base-system/nftables/tests/py/ip6/srh.t.json.output`
- **Purpose:** Canonicalization expectation for SRH tag set.
- **Important symbols/config:** Converts `"0xffff"` to numeric `65535`.
- **Dependencies/integration:** Output normalization stage validation.
- **Risks/study notes:** Numeric canonicalization consistency matters for reproducible exports.

## FILE: `sources/base-system/nftables/tests/py/ip6/srh.t.payload`
- **Purpose:** Lowered payload expectations for SRH matches.
- **Important symbols/config:** SRH base offset `@ 43`; field offsets `+4/+5/+6`; `sid[1]` at `+8`, `sid[2]` at `+24`; interval sets materialized with sentinel elements/flags.
- **Dependencies/integration:** Backend extraction logic for SRH fields and interval-set encoding.
- **Risks/study notes:** SID stride and interval encoding are subtle and high-risk for off-by-one bugs.

## FILE: `sources/base-system/nftables/tests/py/ip6/tproxy.t`
- **Purpose:** IPv6 transparent proxy (`tproxy`) semantic tests in prerouting filter hook.
- **Important symbols/config:** Rejects unqualified tproxy forms; accepts forms gated by `meta l4proto` and optional explicit `ip6` family keyword.
- **Dependencies/integration:** Enforces prerequisite protocol context for tproxy statement validity.
- **Risks/study notes:** Validates parser/semantic rule that tproxy needs transport protocol awareness.

## FILE: `sources/base-system/nftables/tests/py/ip6/tproxy.t.json`
- **Purpose:** Expected AST for valid tproxy invocations.
- **Important symbols/config:** `tproxy` object with optional `addr`, `port`, `family`; always preceded by `meta l4proto` match in tests.
- **Dependencies/integration:** Parser structure for tproxy parameters.
- **Risks/study notes:** Explicit `family: ip6` accepted but may be omitted after normalization.

## FILE: `sources/base-system/nftables/tests/py/ip6/tproxy.t.json.output`
- **Purpose:** Canonical output for tproxy rules with explicit `ip6`.
- **Important symbols/config:** Drops redundant `family: "ip6"` when rule family already implies IPv6.
- **Dependencies/integration:** Output normalization/round-trip behavior check.
- **Risks/study notes:** Important for avoiding noisy diffs in rule export/import workflows.

## FILE: `sources/base-system/nftables/tests/py/ip6/tproxy.t.payload`
- **Purpose:** Lowered payload for tproxy operations.
- **Important symbols/config:** `meta l4proto` compare, immediate address/port loads, then `tproxy ip6 addr/port reg`.
- **Dependencies/integration:** Backend codegen validation for transparent proxy targets.
- **Risks/study notes:** Register usage differs for addr-only vs addr+port vs port-only forms.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t`
- **Purpose:** Extensive IPv6 address parser coverage through `vmap` expressions across families/hooks.
- **Important symbols/config:** Tests many compressed IPv6 forms, prefix key (`::/64`), multi-entry vmaps, alternate normalized equivalents, and malformed syntax failures.
- **Dependencies/integration:** Stress-tests scanner/parser canonicalization and vmap rule construction.
- **Risks/study notes:** This is a high-value lexer/parser regression suite for IPv6 textual forms.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t.json`
- **Purpose:** AST expectations for valid IPv6 `vmap` inputs.
- **Important symbols/config:** `vmap.key` on `ip6 saddr`; `data.set` pairs map address/prefix keys to verdicts (`accept`/`drop`).
- **Dependencies/integration:** Parser contract for verdict maps and prefix objects.
- **Risks/study notes:** Confirms acceptance of multiple equivalent textual forms pre-normalization.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t.json.output`
- **Purpose:** Canonicalized AST output for selected vmap cases.
- **Important symbols/config:** Normalizes IPv6 forms (expanded zero-hextets, embedded IPv4 in `::1234:1234` case) and reorders set elements.
- **Dependencies/integration:** Output canonicalization behavior for map key formatting/sorting.
- **Risks/study notes:** Element reorder shows set semantics (unordered) and can affect snapshot comparisons.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t.payload.inet`
- **Purpose:** `inet` lowering expectations for IPv6 `vmap`.
- **Important symbols/config:** `nfproto` guard, map object creation (`__map%d`), 128-bit key encodings, prefix interval representation, lookup with verdict destination register.
- **Dependencies/integration:** Verifies map materialization + lookup in dual-stack family.
- **Risks/study notes:** Prefix map encoding (`flags 1` interval markers) is a nuanced backend detail.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t.payload.ip6`
- **Purpose:** `ip6` lowering expectations for same `vmap` cases.
- **Important symbols/config:** Direct IPv6 saddr load and map lookup; map elements encoded as 128-bit words and verdict payloads.
- **Dependencies/integration:** Native IPv6 backend parity with inet/netdev outputs.
- **Risks/study notes:** Canonical hex-word encodings are useful for validating parser canonical address transformations.

## FILE: `sources/base-system/nftables/tests/py/ip6/vmap.t.payload.netdev`
- **Purpose:** `netdev` ingress lowering for IPv6 `vmap`.
- **Important symbols/config:** Adds EtherType check (`0x86dd`) before payload extraction; otherwise mirrors map lookup pattern.
- **Dependencies/integration:** Confirms hook/family-specific guard insertion for layer-2 context.
- **Risks/study notes:** Distinct netdev metadata path makes this an important cross-backend consistency check.

