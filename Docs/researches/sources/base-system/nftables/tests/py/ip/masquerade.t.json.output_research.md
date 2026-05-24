# Research: sources/base-system/nftables/tests/py/ip/masquerade.t.json.output

Source group: `group-004198-31e188d1e68a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/ip/ip.t.payload.netdev`
- **Purpose:** Golden netlink/payload output for IPv4 field expressions in `netdev` family (match + set + bitwise + vmap + writes).
- **Key symbols/config:** Repeated `meta load protocol == 0x0800` guard; offsets for IPv4 header fields (`+2 len`, `+4 id`, `+6 frag`, `+8 ttl`, `+9 proto`, `+10 csum`, `+12/+16 addr`); anonymous `__set%d`/`__map%d`; verdict registers (`reg 0`) and `payload write` with checksum metadata.
- **Dependencies/integration:** Depends on compiler lowering from high-level `ip` syntax into byte/bit operations for netdev ingress chains.
- **Risks/study notes:** Very sensitive to endian/offset correctness and bitmask math (DSCP/ECN/version/ihl). Good reference for how negation/ranges/sets/concat map to VM instructions.

### `sources/base-system/nftables/tests/py/ip/ip_tcp.t`
- **Purpose:** Parser/normalization tests for `ip protocol tcp` combined with TCP dport, including optimization behavior.
- **Key symbols/config:** `ok;...` expected normalized forms; one case drops redundant `ip protocol tcp`, one keeps explicit proto check due to side-effect statement in between.
- **Dependencies/integration:** Exercises rule optimizer and dependency tracking.
- **Risks/study notes:** Demonstrates that optimizer must preserve protocol guard when later operations (e.g., `meta mark set`) could affect evaluation context.

### `sources/base-system/nftables/tests/py/ip/ip_tcp.t.json`
- **Purpose:** JSON AST expectations for the two `ip_tcp.t` rules.
- **Key symbols/config:** `match` on `ip.protocol`, `mangle` for mark, `match` on `tcp.dport`.
- **Dependencies/integration:** Validates parser-to-JSON frontend.
- **Risks/study notes:** Uses symbolic `"tcp"` in input; downstream canonicalizer may convert to numeric protocol.

### `sources/base-system/nftables/tests/py/ip/ip_tcp.t.json.output`
- **Purpose:** Canonicalized JSON output after normalization.
- **Key symbols/config:** First rule removes redundant proto check; second converts proto to numeric `6` and retains it.
- **Dependencies/integration:** Captures optimizer + serializer output contract.
- **Risks/study notes:** Useful for detecting regressions in dead-match elimination.

### `sources/base-system/nftables/tests/py/ip/ip_tcp.t.payload`
- **Purpose:** Low-level payload instructions for the same TCP protocol tests.
- **Key symbols/config:** `network header +9 == 0x06`, `transport header +2 == 22`, optional `meta set mark`.
- **Dependencies/integration:** Backend codegen check from AST to VM.
- **Risks/study notes:** Confirms protocol guard placement before transport-header access.

### `sources/base-system/nftables/tests/py/ip/masquerade.t`
- **Purpose:** Syntax/semantics tests for IPv4 `masquerade` NAT statement.
- **Key symbols/config:** NAT flag permutations (`random/persistent/fully-random`), port ranges, terminal-statement failures, sets/vmap composition.
- **Dependencies/integration:** NAT parser, statement-order validator, and canonical flag ordering.
- **Risks/study notes:** Ensures `masquerade` is terminal; catches invalid chaining after terminal verdict-like NAT statement.

### `sources/base-system/nftables/tests/py/ip/masquerade.t.json`
- **Purpose:** JSON AST for all masquerade variants.
- **Key symbols/config:** `"masquerade": null|{flags|port}`; maps/sets/ranges in match expressions.
- **Dependencies/integration:** Parser JSON encoding for NAT statements.
- **Risks/study notes:** Input allows varied flag order; output normalization handled in `.json.output`.

### `sources/base-system/nftables/tests/py/ip/masquerade.t.json.output`
- **Purpose:** Canonical JSON for selected masquerade cases.
- **Key symbols/config:** Flags become normalized arrays even for single flag; deterministic ordering.
- **Dependencies/integration:** Canonical serializer behavior check.
- **Risks/study notes:** Important for stable golden outputs across runs.

### `sources/base-system/nftables/tests/py/ip/masquerade.t.payload`
- **Purpose:** VM payload/netlink encoding for masquerade rules.
- **Key symbols/config:** `masq` op with flag bitmasks (`0x4`, `0x8`, `0x1c`, etc.), optional `proto_min/proto_max`.
- **Dependencies/integration:** NAT backend instruction emission.
- **Risks/study notes:** Flag bitmask correctness is critical; includes vmap/set interop before NAT op.

### `sources/base-system/nftables/tests/py/ip/meta.t`
- **Purpose:** `meta` expression behavior in `ip` table context.
- **Key symbols/config:** `meta l4proto`, `meta protocol`, bridge meta keys expected fail (`ibrname/obrname`), `sdif/sdifname`, mark assignment from IP DSCP and arithmetic.
- **Dependencies/integration:** Meta key availability by family + expression evaluator.
- **Risks/study notes:** Cross-family quirks (`icmpv6` in ip tests) intentionally validate parser/backend flexibility.

### `sources/base-system/nftables/tests/py/ip/meta.t.json`
- **Purpose:** JSON representation of meta rules.
- **Key symbols/config:** `meta` keys (`l4proto`, `sdif`, `mark`), arithmetic trees (`<<`, `|`) for mark value.
- **Dependencies/integration:** AST encoding for meta and expression operators.
- **Risks/study notes:** Good reference for expression tree shape in JSON.

### `sources/base-system/nftables/tests/py/ip/meta.t.json.output`
- **Purpose:** Normalized JSON for cases where `meta l4proto` predicate is redundant.
- **Key symbols/config:** Retains only effective `icmp/icmpv6 type` match in output.
- **Dependencies/integration:** Optimizer simplification for protocol inference.
- **Risks/study notes:** Highlights dedup elimination rules.

### `sources/base-system/nftables/tests/py/ip/meta.t.payload`
- **Purpose:** VM instructions for meta tests.
- **Key symbols/config:** `meta load l4proto`, `meta load/set mark`, bitwise extraction of DSCP, interface id/name matches.
- **Dependencies/integration:** Backend correctness for meta loads and expression lowering.
- **Risks/study notes:** `ip6 test-ip4 input` lines for `sdif*` show family/key routing subtleties worth double-checking when debugging.

### `sources/base-system/nftables/tests/py/ip/numgen.t`
- **Purpose:** Tests `numgen inc` in ct mark mangle and DNAT mapping.
- **Key symbols/config:** `mod`, optional `offset`, direct and mapped DNAT.
- **Dependencies/integration:** Numgen expression engine + NAT integration.
- **Risks/study notes:** Validates large offset handling (e.g., `167772161`).

### `sources/base-system/nftables/tests/py/ip/numgen.t.json`
- **Purpose:** JSON AST for numgen usage.
- **Key symbols/config:** `"numgen": {"mode":"inc","mod":...,"offset":...}` nested under `mangle`/`dnat`.
- **Dependencies/integration:** Parser encoding for numgen in scalar and map contexts.
- **Risks/study notes:** Distinguishes explicit vs omitted offset.

### `sources/base-system/nftables/tests/py/ip/numgen.t.json.output`
- **Purpose:** Canonical JSON output showing default offset materialization.
- **Key symbols/config:** Adds `"offset": 0` when omitted.
- **Dependencies/integration:** Serializer normalization contract.
- **Risks/study notes:** Useful for asserting default-value insertion behavior.

### `sources/base-system/nftables/tests/py/ip/numgen.t.payload`
- **Purpose:** VM output for numgen rules.
- **Key symbols/config:** `numgen reg 1 = inc mod ... [offset ...]`; `byteorder hton` before map lookup/DNAT.
- **Dependencies/integration:** Backend instruction selection for numeric generator + NAT.
- **Risks/study notes:** Endian conversion step is easy to regress in mapped/ranged cases.

### `sources/base-system/nftables/tests/py/ip/objects.t`
- **Purpose:** Named object tests (`counter`, `quota`, `ct helper`, `limit`, `ct timeout`, `ct expectation`, `synproxy`).
- **Key symbols/config:** Object declarations via `%name type ...`; valid/invalid references; map-based object dispatch.
- **Dependencies/integration:** Object registry, type validation, protocol/l3 constraints.
- **Risks/study notes:** Includes many negative tests for schema enforcement.

### `sources/base-system/nftables/tests/py/ip/objects.t.json`
- **Purpose:** JSON AST for object references and object maps.
- **Key symbols/config:** `"counter":"cnt2"` or map-form object selectors; `ct helper/timeout/expectation`; `synproxy` maps.
- **Dependencies/integration:** JSON encoding of object references and map dispatch.
- **Risks/study notes:** Map data ordering may be normalized later.

### `sources/base-system/nftables/tests/py/ip/objects.t.json.output`
- **Purpose:** Canonicalized JSON for selected object map cases.
- **Key symbols/config:** Deterministic map key ordering (`22,80,443`).
- **Dependencies/integration:** Serializer stable ordering.
- **Risks/study notes:** Detects ordering regressions in object-map serialization.

### `sources/base-system/nftables/tests/py/ip/objects.t.payload`
- **Purpose:** VM payload for object references.
- **Key symbols/config:** `objref type N name ...`; `__objmap%d` with `objref sreg`.
- **Dependencies/integration:** Backend mapping from object class to numeric `type` IDs and map lookup.
- **Risks/study notes:** Type-ID mapping is implicit here; changes in enum mappings would break goldens.

### `sources/base-system/nftables/tests/py/ip/osf.t`
- **Purpose:** OS fingerprint (`osf`) expression and mapping tests.
- **Key symbols/config:** `osf name/version`, TTL modes (`loose`, `skip`), string length limits, set/map operations into `ct mark`.
- **Dependencies/integration:** OSF matcher + parser constraints + map/mangle integration.
- **Risks/study notes:** Includes strict validation on identifier length and required fields.

### `sources/base-system/nftables/tests/py/ip/osf.t.json`
- **Purpose:** JSON AST for OSF expressions and maps.
- **Key symbols/config:** `"osf":{"key":"name|version","ttl":"..."}`; map from fingerprint string to mark.
- **Dependencies/integration:** Parser/AST support for OSF-specific node.
- **Risks/study notes:** String set/map ordering not guaranteed pre-canonicalization.

### `sources/base-system/nftables/tests/py/ip/osf.t.json.output`
- **Purpose:** Canonical JSON ordering for OSF sets/maps.
- **Key symbols/config:** Sorted set/map entries (`MacOs` before `Windows`).
- **Dependencies/integration:** Deterministic serializer behavior.
- **Risks/study notes:** Useful to pin output stability for textual keys.

### `sources/base-system/nftables/tests/py/ip/osf.t.payload`
- **Purpose:** VM instructions for OSF matching and mapped ct-mark assignment.
- **Key symbols/config:** `osf dreg 1`; string data stored as fixed 16-byte chunks; lookup in `__set`/`__map`.
- **Dependencies/integration:** OSF kernel expression + generic lookup/mangle backend.
- **Risks/study notes:** Fixed-width string packing/zero-padding is a common failure point.

### `sources/base-system/nftables/tests/py/ip/redirect.t`
- **Purpose:** IPv4 `redirect` NAT tests (syntax, flags, ports, maps, terminal behavior).
- **Key symbols/config:** Same flag combinations as masquerade; port-only or range; invalid argument order; map-based redirect ports.
- **Dependencies/integration:** NAT redirect parser + statement validator + canonicalization.
- **Risks/study notes:** Ensures `flags` must be last and redirect is terminal.

### `sources/base-system/nftables/tests/py/ip/redirect.t.json`
- **Purpose:** JSON AST for redirect variants.
- **Key symbols/config:** `"redirect": null|{flags|port}` including mapped port expressions.
- **Dependencies/integration:** Parser JSON translation for redirect.
- **Risks/study notes:** Mixed symbolic (`"tcp"`) and numeric forms are normalized later.

### `sources/base-system/nftables/tests/py/ip/redirect.t.json.output`
- **Purpose:** Canonical JSON for selected redirect cases.
- **Key symbols/config:** Single flags become arrays; protocol symbolic `tcp` normalized to `6`.
- **Dependencies/integration:** Canonical serializer + normalizer.
- **Risks/study notes:** Tracks deterministic flag ordering.

### `sources/base-system/nftables/tests/py/ip/redirect.t.payload`
- **Purpose:** VM payload for redirect NAT.
- **Key symbols/config:** `redir` op, flag bitmasks (`0x4/0x8/0x1c/...`), `proto_min/proto_max`, map lookup for dynamic ports.
- **Dependencies/integration:** NAT backend + lookup pipeline.
- **Risks/study notes:** Distinguishes generic redirect vs port-redirect (`flags 0x2` when proto port present).

### `sources/base-system/nftables/tests/py/ip/reject.t`
- **Purpose:** Reject action tests for IPv4 filter output chain.
- **Key symbols/config:** default reject, ICMP reject codes, TCP reset mode, invalid icmpv6/no-route cases.
- **Dependencies/integration:** Reject parser and family-specific code mapping.
- **Risks/study notes:** Confirms default `reject` canonicalizes to ICMP port-unreachable in IPv4.

### `sources/base-system/nftables/tests/py/ip/reject.t.json`
- **Purpose:** JSON AST for reject rules.
- **Key symbols/config:** `"reject":{"type":"icmp|tcp reset","expr":"..."}` and mark match.
- **Dependencies/integration:** Reject AST construction.
- **Risks/study notes:** Includes symbolic hex mark string pre-normalization.

### `sources/base-system/nftables/tests/py/ip/reject.t.json.output`
- **Purpose:** Canonical JSON output for reject.
- **Key symbols/config:** bare `reject` expanded to explicit ICMP port-unreachable; mark converted to integer `2147483648`.
- **Dependencies/integration:** Normalizer for defaults and numeric literals.
- **Risks/study notes:** Important for default-behavior regression checks.

### `sources/base-system/nftables/tests/py/ip/reject.t.payload`
- **Purpose:** VM encoding for reject behaviors.
- **Key symbols/config:** `reject type 0 code X` for ICMP, `type 1 code 0` for TCP reset; includes l4proto guard for tcp reset.
- **Dependencies/integration:** Backend mapping from semantic reject types to kernel codes.
- **Risks/study notes:** Correct code mapping is protocol-family sensitive.

### `sources/base-system/nftables/tests/py/ip/rt.t`
- **Purpose:** Route metadata expression tests in `ip` family.
- **Key symbols/config:** `rt nexthop` valid for IPv4; IPv6 nexthop rejected in ip table.
- **Dependencies/integration:** `rt` expression family validation.
- **Risks/study notes:** Asserts strict family scoping for route keys.

### `sources/base-system/nftables/tests/py/ip/rt.t.json`
- **Purpose:** JSON AST for IPv4 route nexthop match.
- **Key symbols/config:** `"rt":{"family":"ip","key":"nexthop"}`.
- **Dependencies/integration:** Parser encoding for route expression.
- **Risks/study notes:** Minimal but useful as canonical schema example.

### `sources/base-system/nftables/tests/py/ip/rt.t.payload`
- **Purpose:** VM output for route nexthop expression.
- **Key symbols/config:** `rt load nexthop4 => reg 1` then compare.
- **Dependencies/integration:** Backend route expression lowering.
- **Risks/study notes:** Confirms dedicated `nexthop4` loader path.

### `sources/base-system/nftables/tests/py/ip/sets.t`
- **Purpose:** Broad set/map feature coverage in ip/inet/netdev families, including dynamic updates and wildcard/vmap.
- **Key symbols/config:** Set declarations (`!set`), element ops (`?set`, `add`), interval/prefix sets, concatenations, map/vmap with `*`.
- **Dependencies/integration:** Set engine, dynamic set (`dynset`), family-specific chain hooks (`ingress/egress`).
- **Risks/study notes:** Strong negative coverage for missing sets and bad element types.

### `sources/base-system/nftables/tests/py/ip/sets.t.json`
- **Purpose:** JSON AST for set/map/vmap expressions.
- **Key symbols/config:** `@set` references, `concat` keys, `set` literals, `vmap`, `map` updates, wildcard `*`.
- **Dependencies/integration:** Parser AST model for static and dynamic set operations.
- **Risks/study notes:** Good schema reference for compound keys and value concatenations.

### `sources/base-system/nftables/tests/py/ip/sets.t.payload.inet`
- **Purpose:** Backend payload for `inet` family versions of set tests.
- **Key symbols/config:** `meta nfproto == 0x02` gate before IPv4 payload loads; `dynset add`; wildcard map entries with `flags 2`.
- **Dependencies/integration:** Dual-stack family backend with protocol discrimination.
- **Risks/study notes:** Demonstrates extra nfproto checks absent in pure `ip` family.

### `sources/base-system/nftables/tests/py/ip/sets.t.payload.ip`
- **Purpose:** Backend payload for `ip` family set/map rules.
- **Key symbols/config:** Direct IPv4 payload loads (no nfproto gate), `lookup`, `dynset`, concat key registers (`reg1/reg9/reg10`).
- **Dependencies/integration:** ip-family codegen for set lookup/update.
- **Risks/study notes:** Clear contrast point against `inet` and `netdev` backends.

### `sources/base-system/nftables/tests/py/ip/sets.t.payload.netdev`
- **Purpose:** Backend payload for `netdev` ingress set/map rules.
- **Key symbols/config:** `meta protocol == 0x0800` guard; same lookup/dynset patterns as ip with L2 protocol gating.
- **Dependencies/integration:** netdev-family payload parsing and set operations.
- **Risks/study notes:** Highlights required Ethernet protocol check before IP header access.

### `sources/base-system/nftables/tests/py/ip/snat.t`
- **Purpose:** IPv4 SNAT test matrix: ranges, sets, maps, prefixes, concat address+port mapping.
- **Key symbols/config:** `snat to` addr/range/prefix; `meta l4proto` constraints; map-based address/port translation; expected fail cases for invalid map shapes.
- **Dependencies/integration:** NAT SNAT parser, map typing, concat typing, netmap semantics.
- **Risks/study notes:** Important for validating type-flag combinations (`prefix`, `concat`, `netmap`).

### `sources/base-system/nftables/tests/py/ip/snat.t.json`
- **Purpose:** JSON AST for SNAT variants.
- **Key symbols/config:** `"snat":{"addr":...,"family":"ip",...}` with range/prefix/map/concat forms; proto matches may be symbolic.
- **Dependencies/integration:** Parser output for complex NAT transformations.
- **Risks/study notes:** Demonstrates rich map typing that is easy to mis-handle in tooling.

### `sources/base-system/nftables/tests/py/ip/snat.t.json.output`
- **Purpose:** Canonical JSON for selected SNAT cases.
- **Key symbols/config:** Set sorting, l4proto numeric normalization (`17`, `{6,17}`), normalized flags arrays.
- **Dependencies/integration:** Serializer and optimizer normalization.
- **Risks/study notes:** Tracks deterministic representation for multi-field NAT objects.

### `sources/base-system/nftables/tests/py/ip/snat.t.payload`
- **Purpose:** VM payload for SNAT rules.
- **Key symbols/config:** `nat snat ip addr_min/addr_max/proto_min`; map lookups yielding concat tuple in registers; netmap via `flags 0x40`.
- **Dependencies/integration:** NAT backend register-layout conventions.
- **Risks/study notes:** Register pairing (`reg1`,`reg9`) and concat unpacking are key debugging anchors.

### `sources/base-system/nftables/tests/py/ip/tcp.t`
- **Purpose:** Basic protocol+service-name resolution tests in ip family.
- **Key symbols/config:** `ssh` service name to port 22; protocol inequality form `ne`.
- **Dependencies/integration:** Service resolver + protocol parser + optimizer.
- **Risks/study notes:** Tests mixed protocol contexts (`ip protocol != tcp` with UDP dport).

### `sources/base-system/nftables/tests/py/ip/tcp.t.json`
- **Purpose:** JSON AST before canonicalization for `tcp.t`.
- **Key symbols/config:** symbolic `"tcp"` and `"ssh"` in comparisons.
- **Dependencies/integration:** Parser front-end symbol preservation.
- **Risks/study notes:** Shows pre-resolution representation.

### `sources/base-system/nftables/tests/py/ip/tcp.t.json.output`
- **Purpose:** Canonical JSON after simplification/resolution.
- **Key symbols/config:** `ssh -> 22`; redundant proto check removed in first rule; proto numeric `6` in second.
- **Dependencies/integration:** Constant/service resolution + dead-match elimination.
- **Risks/study notes:** Confirms optimizer is context-aware (cannot drop inequality proto check in second rule).

### `sources/base-system/nftables/tests/py/ip/tcp.t.payload`
- **Purpose:** VM payload for TCP tests.
- **Key symbols/config:** First rule uses IP proto byte directly; second rule uses proto inequality then `meta l4proto` for UDP guard before dport read.
- **Dependencies/integration:** Backend ordering logic for safe transport-header access.
- **Risks/study notes:** Good example of additional `meta l4proto` insertion in mixed-protocol rule.

### `sources/base-system/nftables/tests/py/ip/tproxy.t`
- **Purpose:** Transparent proxy statement validation in prerouting filter chain.
- **Key symbols/config:** Bare `tproxy` invalid; valid only with proto context and addr/port forms; `ip to` explicit family accepted and canonicalized.
- **Dependencies/integration:** TPROXY parser + hook/chain constraints + family handling.
- **Risks/study notes:** Negative tests enforce required argument structure.

### `sources/base-system/nftables/tests/py/ip/tproxy.t.json`
- **Purpose:** JSON AST for valid tproxy expressions.
- **Key symbols/config:** `"tproxy":{"addr","port","family"}` under protocol matches.
- **Dependencies/integration:** JSON encoding for tproxy node.
- **Risks/study notes:** Shows both implicit and explicit family forms prior to normalization.

### `sources/base-system/nftables/tests/py/ip/tproxy.t.json.output`
- **Purpose:** Canonical JSON after removing redundant `family:"ip"` for ip table context.
- **Key symbols/config:** Same addr/port content, family dropped.
- **Dependencies/integration:** Normalizer behavior for implicit family.
- **Risks/study notes:** Useful when comparing user input vs stored canonical state.

### `sources/base-system/nftables/tests/py/ip/tproxy.t.payload`
- **Purpose:** VM payload for tproxy rules.
- **Key symbols/config:** `tproxy ip addr reg ... [port reg ...]`; proto checks via `meta l4proto` or IP header protocol byte.
- **Dependencies/integration:** Backend instruction generation for transparent proxy action.
- **Risks/study notes:** Confirms explicit `ip` form compiles identically to implicit form in ip family.

