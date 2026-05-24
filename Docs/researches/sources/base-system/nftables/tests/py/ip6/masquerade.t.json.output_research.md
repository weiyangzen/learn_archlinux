# Research: sources/base-system/nftables/tests/py/ip6/masquerade.t.json.output

Source group: `group-004199-88842b9cc9f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/ip6/chains.t`
- **Purpose:** Declares valid IPv6 chain/hook combinations across `filter`, `nat`, and `route` families for parser/semantic acceptance tests.
- **Key symbols/config:** Chain declarations with `type`, `hook`, `priority`; table header `*ip6;test-ip6;...`.
- **Dependencies/integration:** Baseline fixture for ip6 chain semantics used by test harness before rule tests.
- **Risks/study notes:** Comment says `forward` twice for filter and mentions nat `forward` though no nat-forward chain is created; likely stale comment vs actual kernel support.

### `sources/base-system/nftables/tests/py/ip6/ct.t`
- **Purpose:** Validates `ct mark set` expressions derived from IPv6 DSCP fields.
- **Key symbols/config:** Bitwise ops (`<<`, `|`, `&`) and mixed source (`ct mark | ip6 dscp | const`), `counter` tail statement.
- **Dependencies/integration:** Requires conntrack expression support and ip6 payload extractor.
- **Risks/study notes:** Includes large shifts (`<< 26`) that test width/sign handling; canonical rewrite expected in outputs.

### `sources/base-system/nftables/tests/py/ip6/ct.t.json`
- **Purpose:** Expected JSON AST for `ct.t` rules.
- **Key symbols/config:** `mangle.key.ct.mark`, expression trees under `value` (`|`, `<<`, `&`), explicit numeric normalization (e.g., `0xff000000` -> `4278190080`).
- **Dependencies/integration:** Couples parser front-end to JSON serializer shape.
- **Risks/study notes:** One source rule text (`& 0x0f << 2`) is normalized to mask `60`; operator precedence is tested implicitly.

### `sources/base-system/nftables/tests/py/ip6/ct.t.payload`
- **Purpose:** Verifies nft VM payload/bytecode lowering for conntrack mark assignments.
- **Key symbols/config:** DSCP extraction sequence (`payload load` + mask + `ntoh` + shift), `ct set mark`, optional `counter`.
- **Dependencies/integration:** Backend codegen correctness for register ops and ct write.
- **Risks/study notes:** Good reference for DSCP-to-mark pipeline; catches endianness mistakes.

### `sources/base-system/nftables/tests/py/ip6/dnat.t`
- **Purpose:** Tests IPv6 DNAT syntax variants (address range, single address, prefix-equivalent range, port/range).
- **Key symbols/config:** `dnat to [addr]-[addr]:ports`, prefix `/64`, explicit low-high address range.
- **Dependencies/integration:** NAT expression parser and canonicalizer.
- **Risks/study notes:** Last two rules assert range-to-prefix normalization equivalence.

### `sources/base-system/nftables/tests/py/ip6/dnat.t.json`
- **Purpose:** JSON AST expectations for DNAT rules.
- **Key symbols/config:** `dnat.addr` as `range` or `prefix`; `port` scalar/range.
- **Dependencies/integration:** Serializer for NAT statements and match preconditions (tcp dport range).
- **Risks/study notes:** Canonical prefix representation used for explicit full-range input.

### `sources/base-system/nftables/tests/py/ip6/dnat.t.payload.ip6`
- **Purpose:** Confirms bytecode generation for IPv6 DNAT.
- **Key symbols/config:** Protocol guard (`l4proto`), dport range compare, immediate regs for addr/port bounds, `nat dnat ... flags 0x2`.
- **Dependencies/integration:** NAT backend, register assignment, rule ordering.
- **Risks/study notes:** Useful for understanding how single-port and range-port map to `proto_min/proto_max`.

### `sources/base-system/nftables/tests/py/ip6/dst.t`
- **Purpose:** Tests Destination Options (`dst`) extension header field matches (`nexthdr`, `hdrlength`) in `ip6` and `inet`.
- **Key symbols/config:** Equality/inequality/range/set, symbolic protocol names, alias `icmp`.
- **Dependencies/integration:** exthdr parser plus proto-name resolution.
- **Risks/study notes:** Mixed symbolic/numeric assertions verify canonical translation behavior.

### `sources/base-system/nftables/tests/py/ip6/dst.t.json`
- **Purpose:** AST expectations for `dst` extension header matches.
- **Key symbols/config:** `exthdr.name="dst"`, `field` selectors, set/range nodes.
- **Dependencies/integration:** JSON encoding of extension-header expressions.
- **Risks/study notes:** Keeps symbolic names in `.json`; numeric conversion expected in `.json.output`.

### `sources/base-system/nftables/tests/py/ip6/dst.t.json.output`
- **Purpose:** Canonicalized JSON output checks.
- **Key symbols/config:** Symbolic protocol names converted to numeric IDs (e.g., `icmp` -> `1` in this context).
- **Dependencies/integration:** Pretty-printer / canonicalizer stage.
- **Risks/study notes:** Confirms deterministic ordering/content of sets after normalization.

### `sources/base-system/nftables/tests/py/ip6/dst.t.payload.inet`
- **Purpose:** Backend expectations for `inet` family lowering of `dst` exthdr matches.
- **Key symbols/config:** `meta nfproto == 0x0a` guard before IPv6 exthdr loads; set lookups for set expressions.
- **Dependencies/integration:** Family-dispatch logic for inet dual-stack chains.
- **Risks/study notes:** Includes some `ip6 test-ip6` labels in file; indicates mixed fixture naming but same semantic intent.

### `sources/base-system/nftables/tests/py/ip6/dst.t.payload.ip6`
- **Purpose:** Native `ip6` bytecode expectations for destination-options header field matches.
- **Key symbols/config:** Direct `exthdr load ipv6 @ 60 + offset`, `cmp/range/lookup`.
- **Dependencies/integration:** IPv6-only path without `nfproto` guard.
- **Risks/study notes:** Good contrast with inet payload file to study family guard insertion.

### `sources/base-system/nftables/tests/py/ip6/dup.t`
- **Purpose:** Tests packet duplication (`dup`) to fixed addr, addr+device, and map-derived addr.
- **Key symbols/config:** `dup to ...`, `device "lo"`, `ip6 saddr map { ... }`.
- **Dependencies/integration:** Dup action parser plus map expression support.
- **Risks/study notes:** Exercises dynamic destination resolution through map lookup.

### `sources/base-system/nftables/tests/py/ip6/dup.t.json`
- **Purpose:** AST expectations for dup actions.
- **Key symbols/config:** `dup.addr` scalar or `map` object, optional `dev`.
- **Dependencies/integration:** JSON representation of statement actions and map key/data sets.
- **Risks/study notes:** Map form uses payload key (`ip6 saddr`) and inline set tuple data.

### `sources/base-system/nftables/tests/py/ip6/dup.t.payload`
- **Purpose:** Bytecode expectations for dup statement lowering.
- **Key symbols/config:** Immediate addr/device regs for static dup; map lookup into dest reg for dynamic dup.
- **Dependencies/integration:** Backend register conventions for `dup sreg_addr` and `sreg_dev`.
- **Risks/study notes:** First two entries have odd chain label (`ip6 test test`), likely fixture typo, but third is canonical.

### `sources/base-system/nftables/tests/py/ip6/ether.t`
- **Purpose:** Validates Ethernet L2 source matching combined with IPv6/TCP predicates.
- **Key symbols/config:** `ether saddr`, optional `iiftype ether`, varied predicate ordering, optional `accept`.
- **Dependencies/integration:** Requires link-layer payload access from ip6 chain context.
- **Risks/study notes:** Tests parser normalization of MAC format (`...:4` -> `...:04`) and possible implicit iiftype insertion.

### `sources/base-system/nftables/tests/py/ip6/ether.t.json`
- **Purpose:** Expected AST for mixed L2/L3/L4 predicates.
- **Key symbols/config:** `payload.protocol="ether"` for MAC, `meta.iiftype`, `accept`.
- **Dependencies/integration:** Cross-layer expression serialization.
- **Risks/study notes:** Captures user-specified order; backend may reorder for safety/availability.

### `sources/base-system/nftables/tests/py/ip6/ether.t.json.output`
- **Purpose:** Canonical output sample for first ether test.
- **Key symbols/config:** `iiftype` condition removed from canonical JSON though present in input.
- **Dependencies/integration:** Canonicalizer optimization/elision behavior.
- **Risks/study notes:** Potential semantic drift risk if optimization removes explicit user constraint unexpectedly.

### `sources/base-system/nftables/tests/py/ip6/ether.t.payload`
- **Purpose:** Bytecode validation for ether/ip6/tcp mixed matches.
- **Key symbols/config:** `meta load iiftype` guard before link-header access; MAC compare at `link header + 6`.
- **Dependencies/integration:** Backend ensures L2 read safety in routed contexts.
- **Risks/study notes:** Shows implicit `iiftype ether` insertion in rules that omit it but use `ether saddr`.

### `sources/base-system/nftables/tests/py/ip6/exthdr.t`
- **Purpose:** Tests extension header presence/absence (`exists`/`missing`) and boolean/equivalent numeric forms.
- **Key symbols/config:** `exthdr hbh|rt|frag|dst|mh`, comparisons with `==/!=`, literal `1/0`.
- **Dependencies/integration:** exthdr presence semantics and parser aliases.
- **Risks/study notes:** Validates that `1`/`0` normalize to `true`/`false`.

### `sources/base-system/nftables/tests/py/ip6/exthdr.t.json`
- **Purpose:** AST expectations for exthdr presence predicates.
- **Key symbols/config:** `exthdr.name` without field for presence tests; boolean and numeric right-hand values.
- **Dependencies/integration:** Parser acceptance for boolean synonyms.
- **Risks/study notes:** Numeric form retained here; canonicalized in `.json.output`.

### `sources/base-system/nftables/tests/py/ip6/exthdr.t.json.output`
- **Purpose:** Canonical JSON normalization check.
- **Key symbols/config:** Converts `1/0` into `true/false`.
- **Dependencies/integration:** Serializer normalization phase.
- **Risks/study notes:** Important for tooling expecting strict boolean forms.

### `sources/base-system/nftables/tests/py/ip6/exthdr.t.payload.ip6`
- **Purpose:** Bytecode expectations for exthdr presence checks.
- **Key symbols/config:** `present => reg` loads at header-type offsets (`0`, `43`, `44`, `60`, `135`), cmp against `0x01/0x00`.
- **Dependencies/integration:** Kernel exthdr presence probing support.
- **Risks/study notes:** Useful offset map for common IPv6 extension headers.

### `sources/base-system/nftables/tests/py/ip6/frag.t`
- **Purpose:** Comprehensive fragment-header field tests across `ip6`, `inet`, and `netdev`.
- **Key symbols/config:** `nexthdr`, `reserved`, `frag-off`, `reserved2`, `more-fragments`, `id`; set/range/neq; ingress/egress hooks.
- **Dependencies/integration:** Exthdr field parser + family-specific pipeline generation.
- **Risks/study notes:** Covers bitfield extraction semantics (`frag-off`, flags), high value for regression detection.

### `sources/base-system/nftables/tests/py/ip6/frag.t.json`
- **Purpose:** AST expectations for all fragment-header predicates.
- **Key symbols/config:** `exthdr.name="frag"` and field-specific selectors.
- **Dependencies/integration:** JSON serializer coverage for scalar/range/set and symbolic protocol names.
- **Risks/study notes:** Large matrix; failures here often indicate parser grammar regressions.

### `sources/base-system/nftables/tests/py/ip6/frag.t.json.output`
- **Purpose:** Canonicalized protocol-name conversion checks for frag `nexthdr`.
- **Key symbols/config:** Symbolic values reduced to integers (`tcp`->`6`, `esp`->`50`, etc.).
- **Dependencies/integration:** Name resolver canonicalization.
- **Risks/study notes:** Set ordering and numeric mapping are strict expected outputs.

### `sources/base-system/nftables/tests/py/ip6/frag.t.payload.inet`
- **Purpose:** Inet-family bytecode expectations for frag field extraction.
- **Key symbols/config:** `nfproto` guard, exthdr offsets at `44 + n`, mask operations (`0xfff8`, `0x06`, `0x01`) for bitfields.
- **Dependencies/integration:** Backend bitmask/shift logic, set lookup generation.
- **Risks/study notes:** Demonstrates frag-off unit scaling (shifted encoding) and per-field masking.

### `sources/base-system/nftables/tests/py/ip6/frag.t.payload.ip6`
- **Purpose:** Native ip6 bytecode for fragment header predicates.
- **Key symbols/config:** Same extraction/mask pipeline as inet minus family guard.
- **Dependencies/integration:** IPv6-only chain backend path.
- **Risks/study notes:** Diffing with inet payload helps isolate guard-related regressions.

### `sources/base-system/nftables/tests/py/ip6/frag.t.payload.netdev`
- **Purpose:** Netdev ingress bytecode expectations for frag predicates.
- **Key symbols/config:** `meta protocol == 0x86dd` gate, otherwise similar exthdr logic.
- **Dependencies/integration:** L2 protocol gating for netdev family.
- **Risks/study notes:** Set declarations include explicit `size`; useful for netdev-specific allocator behavior.

### `sources/base-system/nftables/tests/py/ip6/hbh.t`
- **Purpose:** Tests Hop-by-Hop extension header fields (`hdrlength`, `nexthdr`) for ip6/inet.
- **Key symbols/config:** Scalar/range/set/neq and symbolic protocol aliases (`ip`, `icmpv6`, etc.).
- **Dependencies/integration:** exthdr field parser + protocol alias mapping.
- **Risks/study notes:** `ip` alias expected as `0`; important corner of name resolution.

### `sources/base-system/nftables/tests/py/ip6/hbh.t.json`
- **Purpose:** AST expectations for hbh tests.
- **Key symbols/config:** `exthdr.name="hbh"` with field-specific match nodes.
- **Dependencies/integration:** Serialization of symbolic protocol sets.
- **Risks/study notes:** Pre-canonical symbolic values maintained here.

### `sources/base-system/nftables/tests/py/ip6/hbh.t.json.output`
- **Purpose:** Canonical numeric output for hbh nexthdr symbols.
- **Key symbols/config:** Set converted to numeric protocol IDs; `ip` -> `0`.
- **Dependencies/integration:** Canonicalizer determinism.
- **Risks/study notes:** Verifies both conversion and output ordering.

### `sources/base-system/nftables/tests/py/ip6/hbh.t.payload.inet`
- **Purpose:** Inet-family bytecode for hbh predicates.
- **Key symbols/config:** `nfproto` gate, exthdr loads at `0 + 0/1`, set lookup paths.
- **Dependencies/integration:** Inet dispatch + exthdr backend.
- **Risks/study notes:** Mirrors ip6 payload with added family guard; stable reference for mixed-family behavior.

### `sources/base-system/nftables/tests/py/ip6/hbh.t.payload.ip6`
- **Purpose:** ip6 bytecode expectations for hbh predicates.
- **Key symbols/config:** Direct exthdr field loads and comparisons/lookups.
- **Dependencies/integration:** IPv6 extension-header match backend.
- **Risks/study notes:** Minimal pipeline makes it a good sanity-check fixture.

### `sources/base-system/nftables/tests/py/ip6/icmpv6.t`
- **Purpose:** Large coverage suite for ICMPv6 type/code/field semantics, including type-gated fields and known bugs.
- **Key symbols/config:** Many named types/codes, set/range ops, fields (`checksum`, `mtu`, `id`, `sequence`, `max-delay`, `taddr`, `daddr`), explicit bug comments.
- **Dependencies/integration:** ICMPv6 parser, field-validity constraints, implicit type guards.
- **Risks/study notes:** Documents unresolved parser bugs (inet table note, parameter-problem/pptr syntax); high-value regression corpus.

### `sources/base-system/nftables/tests/py/ip6/icmpv6.t.json`
- **Purpose:** Expected AST for the icmpv6 rule matrix.
- **Key symbols/config:** `payload.protocol="icmpv6"` fields; action tails (`accept`, `log`); some rules intentionally omit explicit type guard in source AST.
- **Dependencies/integration:** Front-end parsing and AST serialization breadth.
- **Risks/study notes:** For `id/sequence/taddr/daddr`, canonical phase may inject additional type constraints not present here.

### `sources/base-system/nftables/tests/py/ip6/icmpv6.t.json.output`
- **Purpose:** Canonicalized AST showing normalization and implicit constraints.
- **Key symbols/config:** Alias collapse (`mld-listener-reduction` -> `mld-listener-done`), set reordering, implicit `echo-request/echo-reply` guards for `id/sequence`, auto type-set for `taddr`.
- **Dependencies/integration:** Semantic rewriter/canonicalizer.
- **Risks/study notes:** Essential for understanding hidden semantic enrichment done by parser.

### `sources/base-system/nftables/tests/py/ip6/icmpv6.t.payload.ip6`
- **Purpose:** Bytecode expectations for ICMPv6 matching and gated subfields.
- **Key symbols/config:** Common `l4proto=0x3a` guard; type checks before field loads; set lookups for multi-type and echo constraints.
- **Dependencies/integration:** Backend validation of implicit type guards and offsets (`taddr` +8, redirect `daddr` +24).
- **Risks/study notes:** Contains a few truncated chain labels (`ip6` only), but instruction sequences still capture intended semantics.

### `sources/base-system/nftables/tests/py/ip6/ip6.t`
- **Purpose:** Core IPv6 header/addr manipulation and matching suite, plus bug markers and negative tests.
- **Key symbols/config:** DSCP/ECN/flowlabel/length/nexthdr/hoplimit, massive IPv6 address-format acceptance matrix, field `set` mutations, map/vmap usage, fail cases for out-of-range values.
- **Dependencies/integration:** Parser scanner for IPv6 literals, symbolic QoS names, payload mangle backend, map infra.
- **Risks/study notes:** Contains disabled/known-bug rules (`- ...`, comments). Critical reference for canonical IPv6 address normalization behavior.

### `sources/base-system/nftables/tests/py/ip6/ip6.t.json`
- **Purpose:** AST expectations for broad IPv6 rule set.
- **Key symbols/config:** `payload.protocol="ip6"` field matches, concat/map/vmap nodes, mangle writes under `meta iif == lo`.
- **Dependencies/integration:** Serializer coverage for large expression space and many IPv6 literal forms.
- **Risks/study notes:** Keeps many symbolic values pre-normalization; compare with `.json.output` for canonical forms.

### `sources/base-system/nftables/tests/py/ip6/ip6.t.json.output`
- **Purpose:** Canonical output for selected `ip6.t` rules.
- **Key symbols/config:** DSCP name normalization, protocol numeric conversion, IPv6 zero-compression expansion, hex-to-decimal normalization (`0xfffff` -> `1048575`).
- **Dependencies/integration:** Canonical pretty-printer and resolver.
- **Risks/study notes:** Demonstrates that equivalent IPv6 textual forms collapse to canonical addresses.

### `sources/base-system/nftables/tests/py/ip6/ip6.t.payload.inet`
- **Purpose:** Inet-family bytecode for IPv6 header matches and writes.
- **Key symbols/config:** `nfproto` gating, bit masks for DSCP/flowlabel/ECN, payload writes for daddr/hoplimit/dscp/ecn/flowlabel.
- **Dependencies/integration:** Read/write payload engine plus family dispatch.
- **Risks/study notes:** Excellent study artifact for field bit layouts and write-side masking strategies.

### `sources/base-system/nftables/tests/py/ip6/ip6.t.payload.ip6`
- **Purpose:** ip6-family backend expectations for the same IPv6 header operations.
- **Key symbols/config:** Direct extraction and compare/set ops without family guards.
- **Dependencies/integration:** IPv6-only compilation path and map/set lookup backend.
- **Risks/study notes:** Good baseline for diagnosing inet-vs-ip6 behavioral differences.

### `sources/base-system/nftables/tests/py/ip6/map.t`
- **Purpose:** Tests map lookup with expression key (`ip6 saddr & ::ffff`) feeding `meta mark`.
- **Key symbols/config:** `mark set ... map { key:value ... }`, explicit alias normalization in expected string.
- **Dependencies/integration:** Bitwise-on-address expressions as map keys.
- **Risks/study notes:** Ensures masked IPv6 keys can drive scalar mark results.

### `sources/base-system/nftables/tests/py/ip6/map.t.json`
- **Purpose:** AST for expression-keyed map assignment.
- **Key symbols/config:** `mangle.meta.mark` with `value.map.key` as `&` expression; map data set of IPv6->mark pairs.
- **Dependencies/integration:** JSON encoding of mixed-type map keys/values.
- **Risks/study notes:** Values expressed as hex strings before canonicalization.

### `sources/base-system/nftables/tests/py/ip6/map.t.json.output`
- **Purpose:** Canonicalized map AST.
- **Key symbols/config:** Hex mark values normalized to integers (`42`, `23`).
- **Dependencies/integration:** Numeric normalization in output serializer.
- **Risks/study notes:** Confirms no structural change, only value canonicalization.

### `sources/base-system/nftables/tests/py/ip6/map.t.payload`
- **Purpose:** Backend bytecode for masked IPv6 map-to-mark operation.
- **Key symbols/config:** 128-bit mask bitwise op on source addr, map lookup (`dreg 1`), `meta set mark`.
- **Dependencies/integration:** Wide-register bitwise and map lookup execution.
- **Risks/study notes:** Clear example of 128-bit address masking in VM representation.

### `sources/base-system/nftables/tests/py/ip6/masquerade.t`
- **Purpose:** Tests IPv6 MASQUERADE statement semantics, flags, port ranges, terminal behavior, and composition with sets/vmaps.
- **Key symbols/config:** Flags `random/persistent/fully-random`, `to :port[-port]`, fail cases where statements follow terminal masquerade.
- **Dependencies/integration:** NAT statement parser, flag canonicalization, rule validator.
- **Risks/study notes:** Validates commutative flag input canonicalization and terminality enforcement.

### `sources/base-system/nftables/tests/py/ip6/masquerade.t.json`
- **Purpose:** AST expectations for masquerade cases.
- **Key symbols/config:** `masquerade` object with optional `flags`/`port`; contextual matches (`ct state`, `vmap`, sets).
- **Dependencies/integration:** JSON serializer for NAT terminal statement plus preceding match graph.
- **Risks/study notes:** Flags may be scalar or array pre-canonicalization.

### `sources/base-system/nftables/tests/py/ip6/masquerade.t.json.output`
- **Purpose:** Canonical flag ordering/shape checks.
- **Key symbols/config:** Flags normalized order, scalar-to-array normalization in some single-flag cases.
- **Dependencies/integration:** Output canonicalizer behavior.
- **Risks/study notes:** Important for stable golden tests across parser refactors.

### `sources/base-system/nftables/tests/py/ip6/masquerade.t.payload.ip6`
- **Purpose:** Bytecode expectations for MASQ actions and options.
- **Key symbols/config:** `masq` with flags bitmasks (`0x4`, `0x8`, `0x14`, `0x1c`, etc.), optional `proto_min/proto_max`.
- **Dependencies/integration:** NAT backend opcode emission and flag bit encoding.
- **Risks/study notes:** Useful mapping from textual flags to numeric bitmask representation.

### `sources/base-system/nftables/tests/py/ip6/meta.t`
- **Purpose:** Tests meta-field interactions in ip6 chains (`l4proto`, `protocol`, `sdif`, `sdifname`, mark mangle from DSCP).
- **Key symbols/config:** Redundant/meta+payload combinations, device metadata matches, DSCP-derived mark expressions.
- **Dependencies/integration:** Meta expression simplification and mixed protocol handling.
- **Risks/study notes:** Contains cross-family oddities likely intentional to test simplifier pruning.

### `sources/base-system/nftables/tests/py/ip6/meta.t.json`
- **Purpose:** AST expectations for meta tests.
- **Key symbols/config:** `meta.key` nodes and payload matches/actions.
- **Dependencies/integration:** Serializer for meta comparisons and mark mangle expressions.
- **Risks/study notes:** Includes expressions that canonical output later simplifies away.

### `sources/base-system/nftables/tests/py/ip6/meta.t.json.output`
- **Purpose:** Canonicalized output demonstrating simplification.
- **Key symbols/config:** Drops redundant `meta l4proto`/`meta protocol ip6` checks when implied by payload context.
- **Dependencies/integration:** Semantic optimizer in output path.
- **Risks/study notes:** Important to track if simplification ever removes non-redundant constraints.

### `sources/base-system/nftables/tests/py/ip6/meta.t.payload`
- **Purpose:** Bytecode verification for meta rule lowering and simplification side effects.
- **Key symbols/config:** `meta load sdif/sdifname/protocol/l4proto`, DSCP extraction then `meta set mark`.
- **Dependencies/integration:** Meta backend and optimizer interplay.
- **Risks/study notes:** First two entries show `ip test-ip4` labels inside ip6 suite, suggesting fixture naming inconsistency; treat as expected golden quirk, not necessarily semantic issue.

