# Research: sources/base-system/nftables/tests/py/ip/ether.t.json.output

Source group: `group-004197-cca6e01555da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/py/ip/chains.t`
- **Purpose:** Declares valid base chains for `ip` tests across `filter`, `nat`, and `route` types.
- **Important symbols/config:** Chain declarations with `type`, `hook`, `priority`; table init line `*ip;test-ip4;...`.
- **Dependencies:** nftables chain-type/hook validation logic; parser for chain metadata.
- **Integration role:** Baseline fixture proving hook availability matrix before rule-expression tests run.
- **Risks/study notes:** Easy to regress when hook support changes by family/type; good canary for chain registration semantics.

### `sources/base-system/nftables/tests/py/ip/ct.t`
- **Purpose:** Functional parser tests for conntrack (`ct`) expressions and ct-mark writes.
- **Important symbols/config:** `ct original/reply`, `l3proto`, `protocol`, tuple concatenation (`.`), maps, arithmetic/bitwise on `ip dscp`, expected `ok/fail`.
- **Dependencies:** Conntrack expression subsystem, type checking by address family, arithmetic folding.
- **Integration role:** Verifies user syntax acceptance/rejection and normalization hints (third field in `ok;...` cases).
- **Risks/study notes:** Direction-specific semantics are subtle (e.g., `original protocol` normalization); mixed family inputs (`dead::beef`) validate strict AF guards.

### `sources/base-system/nftables/tests/py/ip/ct.t.json`
- **Purpose:** Expected JSON IR for accepted `ct.t` rules.
- **Important symbols/config:** `match`, `mangle`, `ct` keys (`dir`, `key`), `concat`, `map`, shifts/bitwise trees, `counter`.
- **Dependencies:** nft JSON printer/IR serializer and canonical representation of expressions.
- **Integration role:** Golden output for parse-tree correctness independent of bytecode backend.
- **Risks/study notes:** Numeric normalization (`0x...` to ints) and symbolic handling (`af33`) are common drift points.

### `sources/base-system/nftables/tests/py/ip/ct.t.json.output`
- **Purpose:** Canonicalized JSON diff fixture for cases where output differs from input JSON expectation.
- **Important symbols/config:** `ct original protocol 17` collapses to non-directional `ct protocol` in output.
- **Dependencies:** Normalization logic in pretty-printer/AST simplifier.
- **Integration role:** Catches semantic-preserving rewrites that should be stable.
- **Risks/study notes:** Direction-dropping optimization can mask regressions if not cross-checked with payload fixture.

### `sources/base-system/nftables/tests/py/ip/ct.t.payload`
- **Purpose:** Expected low-level payload/netlink-like instruction emission for `ct` rules.
- **Important symbols/config:** `ct load`, `cmp`, set/map lookup, bitwise pipelines, `ct set mark`, registers (`reg 1/9/...`).
- **Dependencies:** nft bytecode generator, register allocator, concat/set lookup lowering.
- **Integration role:** Backend validation that parsed ct expressions compile to correct VM ops.
- **Risks/study notes:** Register packing for concatenations/maps is fragile; arithmetic shifts on DSCP are good stress cases for optimizer consistency.

### `sources/base-system/nftables/tests/py/ip/dnat.t`
- **Purpose:** DNAT syntax/semantics tests for scalar, range, set, and map-driven targets.
- **Important symbols/config:** `dnat to`, port/address ranges, concat keys (`ct mark . ip daddr`, `iifname . ip saddr`), `dnat ip to ...`.
- **Dependencies:** NAT expression parser, protocol-gated port handling (TCP), map/concat typing.
- **Integration role:** Primary acceptance tests for advanced destination NAT transformations.
- **Risks/study notes:** Mixed address/port tuple mappings are high-risk for type/length mismatches.

### `sources/base-system/nftables/tests/py/ip/dnat.t.json`
- **Purpose:** JSON IR expectations for DNAT rule set.
- **Important symbols/config:** `dnat` object with `addr`, optional `port`, `family`, `map`/`concat`, `range`, `prefix`.
- **Dependencies:** JSON conversion of NAT targets and map key/value tuple encodings.
- **Integration role:** Confirms front-end parsing preserves DNAT structure in normalized IR.
- **Risks/study notes:** Ordering and representation of map entries/ranges can vary if canonicalization rules change.

### `sources/base-system/nftables/tests/py/ip/dnat.t.json.output`
- **Purpose:** Canonical output fixture showing normalized numeric treatment in DNAT maps.
- **Important symbols/config:** `0x00000014` becomes decimal `20`, including in concat keys.
- **Dependencies:** Literal normalization rules in JSON output path.
- **Integration role:** Guards stable output formatting and semantic normalization.
- **Risks/study notes:** Hex-vs-decimal normalization can create noisy diffs; semantic equivalence must be preserved.

### `sources/base-system/nftables/tests/py/ip/dnat.t.payload.ip`
- **Purpose:** Expected compiled instruction stream for IP-family DNAT cases.
- **Important symbols/config:** `nat dnat ip addr_min/addr_max proto_min/proto_max`, lookup maps/sets, implicit `l4proto` checks.
- **Dependencies:** NAT backend emitter, register stitching for tuple lookups, map lowering.
- **Integration role:** Verifies complex DNAT expressions compile correctly to runtime operations.
- **Risks/study notes:** Multi-register outputs (addr+port min/max) are prone to allocator/order regressions; one case compiles in `output` hook despite prerouting declaration, worth tracking.

### `sources/base-system/nftables/tests/py/ip/dup.t`
- **Purpose:** Tests packet duplication (`dup`) action for fixed and map-derived destination/device.
- **Important symbols/config:** `dup to <ip>`, optional `device`, map from `ip saddr`.
- **Dependencies:** dup action support and device resolution.
- **Integration role:** Ensures action parser supports direct and lookup-based duplication targets.
- **Risks/study notes:** Device binding behavior depends on interface-index mapping in backend.

### `sources/base-system/nftables/tests/py/ip/dup.t.json`
- **Purpose:** JSON IR golden data for `dup` actions.
- **Important symbols/config:** `dup.addr`, `dup.dev`, map key via `payload saddr`.
- **Dependencies:** JSON serialization for `dup` statement and map nodes.
- **Integration role:** Confirms AST representation for dup semantics.
- **Risks/study notes:** Map value typing for addresses is a likely future compatibility edge.

### `sources/base-system/nftables/tests/py/ip/dup.t.payload`
- **Purpose:** Backend emission expectations for `dup` rules.
- **Important symbols/config:** `immediate` loads, optional device register, `dup sreg_addr ... sreg_dev`.
- **Dependencies:** VM opcode generation for duplication and interface index constants.
- **Integration role:** Confirms runtime action lowering from AST.
- **Risks/study notes:** Hardcoded `lo` index assumptions can be brittle across environments unless abstracted by harness.

### `sources/base-system/nftables/tests/py/ip/ether.t`
- **Purpose:** Validates `ether saddr` matching inside `ip` family rules and ordering interactions.
- **Important symbols/config:** `iiftype ether`, `ip daddr`, `ether saddr`, `accept`.
- **Dependencies:** Link-layer payload access from ip family path and prerequisite interface type checks.
- **Integration role:** Cross-layer matching coverage (L2+L3+L4) in parser tests.
- **Risks/study notes:** Canonical MAC formatting normalization (`...:4` -> `...:04`) is intentional and tested.

### `sources/base-system/nftables/tests/py/ip/ether.t.json`
- **Purpose:** JSON expectations for mixed TCP/IP/Ether matches.
- **Important symbols/config:** `payload.protocol` values `tcp`, `ip`, `ether`; optional `meta iiftype`.
- **Dependencies:** Expression ordering preservation in JSON.
- **Integration role:** Asserts parser retains match sequence and action nodes.
- **Risks/study notes:** `iiftype ether` may be optimized away from canonical output despite being required for valid runtime evaluation.

### `sources/base-system/nftables/tests/py/ip/ether.t.json.output`
- **Purpose:** Canonical output showing normalized rule form for first test.
- **Important symbols/config:** Drops explicit `iiftype ether` from JSON output while keeping main matches.
- **Dependencies:** Output normalizer/optimizer.
- **Integration role:** Detects stable simplification behavior.
- **Risks/study notes:** Simplification can obscure implicit preconditions; payload fixture is needed to verify they still exist.

### `sources/base-system/nftables/tests/py/ip/ether.t.payload`
- **Purpose:** Backend instruction expectations for Ether/IP mixed rules.
- **Important symbols/config:** Explicit `meta load iiftype == 0x0001`, link-header offset match for MAC source.
- **Dependencies:** Backend insertion of L2 guard and payload offset correctness.
- **Integration role:** Confirms compiled code keeps safety checks even if JSON canonical output omits them.
- **Risks/study notes:** Ordering changes are semantically relevant for short-circuit behavior and should stay deterministic.

### `sources/base-system/nftables/tests/py/ip/hash.t`
- **Purpose:** Tests hash expressions (`jhash`, `symhash`) for marking and DNAT map selection.
- **Important symbols/config:** `mod`, optional `seed`, `offset`, concat hash input, map from hash bucket to IP.
- **Dependencies:** Hash expression parser and runtime hash opcode support.
- **Integration role:** Coverage for load-balancing/consistent-routing style rule constructs.
- **Risks/study notes:** Seed defaulting (`0`) and concat width are sensitive; output must remain stable for policy predictability.

### `sources/base-system/nftables/tests/py/ip/hash.t.json`
- **Purpose:** JSON IR for hash-based mark/NAT operations.
- **Important symbols/config:** `jhash.expr/mod/seed/offset`, `symhash`, map keyed by hash expression.
- **Dependencies:** Serializer for complex expression nodes and nested map keys.
- **Integration role:** Ensures frontend preserves all hash parameters.
- **Risks/study notes:** Missing optional fields vs explicit zero values is a frequent compatibility pitfall.

### `sources/base-system/nftables/tests/py/ip/hash.t.payload`
- **Purpose:** Expected backend lowering for hash expressions.
- **Important symbols/config:** `hash reg = jhash(...) % mod ...`, `symhash()`, subsequent `ct set mark` or `nat dnat`.
- **Dependencies:** Kernel opcode support for jhash/symhash; register packing of concat input.
- **Integration role:** Confirms computational expression compilation path.
- **Risks/study notes:** Hash input length (`4` vs `8` bytes) must track expression shape exactly.

### `sources/base-system/nftables/tests/py/ip/icmp.t`
- **Purpose:** Extensive ICMP parser tests for type/code/checksum/id/sequence/mtu/gateway and valid/invalid combos.
- **Important symbols/config:** Symbolic ICMP names, set/range ops, implicit echo-type constraints for `id`/`sequence`, one explicit `fail`.
- **Dependencies:** ICMP field validity matrix and contextual constraints by type.
- **Integration role:** Broad protocol-specific semantic regression suite.
- **Risks/study notes:** File explicitly notes an `inet`-family bug; high chance of behavior drift in context-dependent fields.

### `sources/base-system/nftables/tests/py/ip/icmp.t.json`
- **Purpose:** JSON IR expectations for ICMP rule coverage.
- **Important symbols/config:** Payload protocol `icmp`, sets/ranges, inserted type guards for `id`/`sequence` rules.
- **Dependencies:** Canonical rule expansion logic (implicit constraints become explicit matches).
- **Integration role:** Verifies parser+normalizer correctness for ICMP semantics.
- **Risks/study notes:** Large fixture; ordering and set canonicalization changes can cause broad snapshot churn.

### `sources/base-system/nftables/tests/py/ip/icmp.t.json.output`
- **Purpose:** Canonical output overrides for selected ICMP cases.
- **Important symbols/config:** Shows enforced type-set precondition and normalized set-of-range form.
- **Dependencies:** Output canonicalizer and semantic completion logic.
- **Integration role:** Pins expected rewritten output when input shorthand expands.
- **Risks/study notes:** If implicit-guard rules change, these outputs are first to break.

### `sources/base-system/nftables/tests/py/ip/icmp.t.payload.ip`
- **Purpose:** Backend instruction expectations for ICMP rules in IP family.
- **Important symbols/config:** Mandatory `l4proto == 0x01`, typed offsets (`type/code/checksum/id/sequence/...`), set lookups, combined 4-byte id+seq compare optimization.
- **Dependencies:** Protocol dispatcher, payload offset tables, optimizer for adjacent fields.
- **Integration role:** Proves frontend semantics are compiled with correct runtime guards and offsets.
- **Risks/study notes:** Some fixture lines look noisy/inconsistent (format artifacts), so diffs should be interpreted with care.

### `sources/base-system/nftables/tests/py/ip/igmp.t`
- **Purpose:** IGMP parser tests for type/checksum/max-response-time (`mrt`) with scalar/range/set ops.
- **Important symbols/config:** Named IGMP types (`membership-*`, `leave-group`), inequality/set forms.
- **Dependencies:** IGMP protocol field parsing and enum mapping.
- **Integration role:** Complements ICMP coverage for another control protocol over IPv4.
- **Risks/study notes:** `inet` commented out like ICMP area, suggesting family-handling sensitivity.

### `sources/base-system/nftables/tests/py/ip/igmp.t.json`
- **Purpose:** JSON IR for IGMP tests.
- **Important symbols/config:** `payload.protocol = igmp`, fields `type`, `checksum`, `mrt`, with set/range nodes.
- **Dependencies:** Enum translation and serializer stability.
- **Integration role:** Golden semantic representation for IGMP expressions.
- **Risks/study notes:** Type-name mapping to numeric opcodes must stay aligned with payload fixture.

### `sources/base-system/nftables/tests/py/ip/igmp.t.payload`
- **Purpose:** Compiled instruction expectations for IGMP rules.
- **Important symbols/config:** Enforces `l4proto == 0x02`, proper offsets for type/mrt/checksum, set lookup forms.
- **Dependencies:** Backend protocol gating and lookup opcode generation.
- **Integration role:** Validates runtime lowering for IGMP matching.
- **Risks/study notes:** Similar pattern to ICMP makes this a good cross-check for transport-header offset logic.

### `sources/base-system/nftables/tests/py/ip/ip.t`
- **Purpose:** Core IPv4 expression test matrix across families (`ip`, `inet`, `bridge`, `netdev`) including match, set, bitwise, vmap, and negative tests.
- **Important symbols/config:** Header fields (`version`, `hdrlength`, `dscp`, `ecn`, `ttl`, `protocol`, etc.), address/prefix/range/concat forms, writes (`set`), symbolic constants, `ok/fail`.
- **Dependencies:** Broad nft parser/type system, per-family context rules, protocol constant tables.
- **Integration role:** Central regression corpus for IPv4 frontend behavior and cross-family consistency.
- **Risks/study notes:** Very high blast radius; includes known bug notes and many normalization aliases that can silently change output.

### `sources/base-system/nftables/tests/py/ip/ip.t.json`
- **Purpose:** JSON AST expectations for accepted `ip.t` rules.
- **Important symbols/config:** `match`, `mangle`, `vmap`, bitwise operators, prefixes/ranges/sets, counter forms.
- **Dependencies:** Stable JSON schema and canonical expression serialization.
- **Integration role:** Primary frontend golden file for IPv4 expressions.
- **Risks/study notes:** Symbolic vs numeric representation mixed by design; changes here often indicate parser or normalizer shifts.

### `sources/base-system/nftables/tests/py/ip/ip.t.json.output`
- **Purpose:** Canonical output for cases where parser rewrites aliases or representations.
- **Important symbols/config:** DSCP alias normalization (`0x38`→`cs7`), protocol name→number (`tcp`→`6`), mask normalization (`& 0xff` to dotted mask), counter null-form.
- **Dependencies:** Canonical printer and semantic simplifier.
- **Integration role:** Locks expected normalized form exposed to users.
- **Risks/study notes:** Canonicalization policy changes can appear as large but semantic-no-op diffs.

### `sources/base-system/nftables/tests/py/ip/ip.t.payload`
- **Purpose:** Backend instruction expectations for `ip` family subset of `ip.t`.
- **Important symbols/config:** Payload load offsets, bitwise masks/shifts, set/map lookups, checksum-aware payload writes, protocol prechecks for TCP flag operations.
- **Dependencies:** Netlink bytecode emitter, checksum-fixup flags, register allocation.
- **Integration role:** Confirms executable lowering for core IPv4 rules.
- **Risks/study notes:** Write operations (`payload write ... csum_*`) are sensitive; checksum flag regressions are high impact.

### `sources/base-system/nftables/tests/py/ip/ip.t.payload.bridge`
- **Purpose:** Same rule semantics as `ip.t`, but compiled for `bridge` family.
- **Important symbols/config:** Added guard `meta protocol == 0x0800` before IPv4 field access; otherwise similar ops to `ip` payload.
- **Dependencies:** Bridge-family protocol demux and shared IPv4 expression lowering.
- **Integration role:** Ensures family-specific wrapper checks are inserted correctly.
- **Risks/study notes:** Missing protocol guards would mis-parse non-IPv4 frames; this file is the key detector.

### `sources/base-system/nftables/tests/py/ip/ip.t.payload.inet`
- **Purpose:** Same semantics compiled for `inet` family context.
- **Important symbols/config:** `meta nfproto == 0x02` gates IPv4 path; rest mirrors ip-family payload patterns.
- **Dependencies:** Inet-family protocol dispatch and dual-stack-aware lowering.
- **Integration role:** Validates that inet rules constrain to IPv4 when using `ip` selectors.
- **Risks/study notes:** Family/context mismatches are easy to introduce; one line references `test-netdev ingress`, highlighting potential fixture cross-context quirks worth rechecking.

