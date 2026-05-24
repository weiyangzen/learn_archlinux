# Research: sources/base-system/nftables/tests/py/inet/ether-ip.t.payload.netdev

Source group: `group-004195-5a25931431fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/py/inet/ah.t`
- Purpose: Functional parser/semantic tests for AH (`ipproto 51`) expressions in `inet`-family test tables/chains.
- Key symbols/config: `ah nexthdr`, `hdrlength`, `reserved`, `spi`, `sequence`; scalar/range/set and negated forms.
- Dependencies/integration: Exercises context creation for `ip`, `ip6`, `inet`, `netdev` base declarations and hook variations.
- Risks/study notes: Good coverage for relational operators; no explicit malformed-value bounds tests for AH field widths.

### FILE: `sources/base-system/nftables/tests/py/inet/ah.t.json`
- Purpose: Canonical AST expectations for AH rules from `ah.t`.
- Key symbols/config: `payload.protocol="ah"` with `field` mapping and `op` normalization (`==`, `!=`, `range`, `set`).
- Dependencies/integration: Validates parser-to-JSON frontend representation before backend lowering.
- Risks/study notes: Numeric protocol aliases are not shown here except in `.t` canonicalization comments; backend mapping must stay consistent.

### FILE: `sources/base-system/nftables/tests/py/inet/ah.t.payload`
- Purpose: Backend netlink/pseudo-bytecode expectations for AH matches.
- Key symbols/config: `meta load l4proto` + compare `0x33`, then AH header offsets (`+1`, `+2`, `+4`, `+8`) and lookup/range ops.
- Dependencies/integration: Confirms frontend expressions lower to payload loads and anonymous set objects.
- Risks/study notes: Strong offset documentation for AH layout; any struct/header change will break many fixed-offset assertions.

### FILE: `sources/base-system/nftables/tests/py/inet/comp.t`
- Purpose: Tests IPComp (`protocol 108`) matching semantics.
- Key symbols/config: `comp nexthdr`, `flags`, `cpi`; includes known bug comments/assert history.
- Dependencies/integration: Uses same multi-family declaration style, with focus on parser acceptance and dependency behavior.
- Risks/study notes: Presence of bug comments indicates historically fragile code paths (notably context/update assertions).

### FILE: `sources/base-system/nftables/tests/py/inet/comp.t.json`
- Purpose: AST expectations for IPComp rules.
- Key symbols/config: `payload.protocol="comp"` fields `nexthdr`, `flags`, `cpi`; hex literals as strings in input form.
- Dependencies/integration: Bridges human syntax and normalized internal JSON before output normalization.
- Risks/study notes: Mixed literal types (string hex vs int) require stable conversion logic later.

### FILE: `sources/base-system/nftables/tests/py/inet/comp.t.json.output`
- Purpose: Canonicalized JSON output checks after normalization.
- Key symbols/config: Service/protocol constants converted to decimal ints (e.g., `esp`->50, `0x33`->51), flags arrays normalized.
- Dependencies/integration: Verifies pretty-printer/serializer canonical form, not just parser acceptance.
- Risks/study notes: Includes extra range-set examples not present in input JSON block, suggesting coverage for output canonicalizer edge behavior.

### FILE: `sources/base-system/nftables/tests/py/inet/comp.t.payload`
- Purpose: Backend lowering checks for IPComp fields.
- Key symbols/config: `l4proto 0x6c`, payload offsets (`nexthdr +0`, `flags +1`, `cpi +2`), range/set lookup ops.
- Dependencies/integration: Confirms comp header field extraction and anonymous set handling.
- Risks/study notes: Accurate byte offsets are critical; false positives likely if protocol context guard is weakened.

### FILE: `sources/base-system/nftables/tests/py/inet/ct.t`
- Purpose: Tests conntrack (`ct`) field dependency elimination/retention in `inet`.
- Key symbols/config: `ct original saddr/daddr`, explicit `meta nfproto`, success/fail cases for missing/wrong protocol context.
- Dependencies/integration: Validates optimizer logic that removes redundant nfproto guards only when safe.
- Risks/study notes: Regression-prone area: over-aggressive dependency dropping causes cross-family miscompiles.

### FILE: `sources/base-system/nftables/tests/py/inet/ct.t.json`
- Purpose: AST reference for conntrack dependency scenarios.
- Key symbols/config: `ct.key` variants (`saddr`, `ip6 saddr`, `ip daddr`, `mark`, `protocol`) and `dir`.
- Dependencies/integration: Establishes expected pre-optimization expression structure.
- Risks/study notes: Mixed generic/specific keys are intentional and should remain semantically distinct.

### FILE: `sources/base-system/nftables/tests/py/inet/ct.t.json.output`
- Purpose: Canonical-output proof that redundant `meta nfproto ipv4` can be removed.
- Key symbols/config: Reduced form keeps only `ct original saddr == 1.2.3.4`.
- Dependencies/integration: Confirms normalization/optimizer pass behavior.
- Risks/study notes: This optimization must be context-aware; wrong application could alter evaluation order with side-effect expressions.

### FILE: `sources/base-system/nftables/tests/py/inet/ct.t.payload`
- Purpose: Backend IR expectations for conntrack rules.
- Key symbols/config: `ct load src/dst/mark/protocol`, `dir original`, and explicit `nfproto` compares where required.
- Dependencies/integration: Maps family-specific ct fields (`src_ip6`, `dst_ip`) to backend opcodes.
- Risks/study notes: First rule target chain/table (`ip test-ip4 output`) differs from `ct.t` declarations, worth verifying harness mapping logic.

### FILE: `sources/base-system/nftables/tests/py/inet/dccp.t`
- Purpose: Tests DCCP field parsing/matching and named packet-type enums.
- Key symbols/config: `sport`, `dport`, `type` sets, inequality variants.
- Dependencies/integration: Exercises service-range resolution and type-name to value mapping.
- Risks/study notes: Some dport range tests are commented out, hinting incomplete/unstable coverage.

### FILE: `sources/base-system/nftables/tests/py/inet/dccp.t.json`
- Purpose: AST expectations for DCCP expressions.
- Key symbols/config: `payload.protocol="dccp"`, `type` as symbolic strings and sets.
- Dependencies/integration: Ensures parser preserves semantic forms for later normalization.
- Risks/study notes: Type enum coverage is broad; future enum additions require synchronized tests.

### FILE: `sources/base-system/nftables/tests/py/inet/dccp.t.json.output`
- Purpose: Canonicalization check for service-name range rendering.
- Key symbols/config: Shows aliasing `ftp-data - re-mail-ck` to numeric range `[20,50]`.
- Dependencies/integration: Verifies name database integration and serializer output.
- Risks/study notes: Service-db differences across environments could create nondeterminism if not pinned.

### FILE: `sources/base-system/nftables/tests/py/inet/dccp.t.payload`
- Purpose: Backend lowering for DCCP comparisons and type masking.
- Key symbols/config: `l4proto 0x21`, field offsets, and `bitwise & 0x1e` for DCCP type extraction.
- Dependencies/integration: Confirms enum/set logic compiles into mask+lookup or cmp patterns.
- Risks/study notes: One set object is named with `test-ip4` while chain is `inet`; may expose table selection quirks.

### FILE: `sources/base-system/nftables/tests/py/inet/dnat.t`
- Purpose: NAT prerouting tests for `redirect`/`dnat` across IPv4/IPv6 and map expressions.
- Key symbols/config: Explicit family forms, inferred proto forms, concat-map keys, positive and negative context tests.
- Dependencies/integration: Validates nat-family constraints and l4proto ambiguity handling in `inet`.
- Risks/study notes: Fail cases are essential to prevent cross-family address misuse.

### FILE: `sources/base-system/nftables/tests/py/inet/dnat.t.json`
- Purpose: AST reference for DNAT/redirect expressions.
- Key symbols/config: `dnat` objects with `family`, optional `port`, map keys from `ct mark` and concatenations.
- Dependencies/integration: Verifies high-level NAT grammar transforms cleanly into structured JSON.
- Risks/study notes: Concat-map key typing is strict; minor type drift can silently break lookups.

### FILE: `sources/base-system/nftables/tests/py/inet/dnat.t.payload`
- Purpose: Backend opcode expectations for DNAT/redirect.
- Key symbols/config: `nat dnat` ops, `redir`, map objects (`__map%d`), and family-specific guards (`nfproto`, `protocol`).
- Dependencies/integration: Demonstrates when guard is on `meta l4proto` vs `ip protocol`.
- Risks/study notes: Two examples use bare `inet` headers without chain name in payload dump; parser/harness formatting nuance to remember.

### FILE: `sources/base-system/nftables/tests/py/inet/esp.t`
- Purpose: ESP (`protocol 50`) match tests for SPI and sequence fields.
- Key symbols/config: scalar/range/set and negation for `spi` and `sequence`.
- Dependencies/integration: Cross-family declaration ensures behavior in `ip`, `ip6`, `inet`, `netdev` contexts.
- Risks/study notes: No fail-path tests for out-of-range 32-bit values.

### FILE: `sources/base-system/nftables/tests/py/inet/esp.t.json`
- Purpose: AST expectations for ESP selectors.
- Key symbols/config: `payload.protocol="esp"`, fields `spi`, `sequence`, standard set/range forms.
- Dependencies/integration: Frontend parse normalization checkpoint.
- Risks/study notes: Straightforward; useful as baseline for AH/SCTP/TCP numeric-field parity.

### FILE: `sources/base-system/nftables/tests/py/inet/esp.t.payload`
- Purpose: Backend lowering for ESP matches.
- Key symbols/config: `l4proto 0x32`, payload offsets `+0` (SPI), `+4` (sequence), set lookups.
- Dependencies/integration: Confirms 32-bit field extraction and comparisons.
- Risks/study notes: Consistent structure makes it good regression sentinel for payload engine changes.

### FILE: `sources/base-system/nftables/tests/py/inet/ether-ip.t`
- Purpose: Tests combined Ether+IP matches inside `inet`/`netdev` context.
- Key symbols/config: `iiftype ether`, `ip daddr`, `ether saddr`, and action ordering normalization.
- Dependencies/integration: Ensures link-layer dependency insertion when Ether payload is referenced.
- Risks/study notes: Canonicalization reorders expressions; rule equivalence must preserve semantics.

### FILE: `sources/base-system/nftables/tests/py/inet/ether-ip.t.json`
- Purpose: AST expectations for mixed Ether/IP/TCP expressions.
- Key symbols/config: Sequential matches on tcp dport, iiftype, ip daddr, ether saddr.
- Dependencies/integration: Validates that cross-layer payload references coexist in one rule.
- Risks/study notes: MAC normalization (`...:4` -> `...:04`) is implicit and must remain stable.

### FILE: `sources/base-system/nftables/tests/py/inet/ether-ip.t.json.output`
- Purpose: Canonical output form for mixed Ether/IP rule.
- Key symbols/config: Reordered to `tcp dport`, `ether saddr`, then `ip daddr`.
- Dependencies/integration: Tests optimizer/printer reordering logic.
- Risks/study notes: Dropped explicit `iiftype` in output indicates inferred/dependency optimization.

### FILE: `sources/base-system/nftables/tests/py/inet/ether-ip.t.payload`
- Purpose: Backend lowering for mixed Ether/IP in `inet` chain.
- Key symbols/config: Loads `iiftype`, link header bytes, `nfproto` guard in one variant, and action.
- Dependencies/integration: Shows when `nfproto` guard is inserted before network-header access.
- Risks/study notes: First rule uses 8-byte link load (`+6`) to include EtherType; second uses 6-byte load.

### FILE: `sources/base-system/nftables/tests/py/inet/ether-ip.t.payload.netdev`
- Purpose: Netdev-specific backend expectations for same mixed rule set.
- Key symbols/config: Uses `meta protocol` (`0x0800`) instead of `nfproto` for L3 selection.
- Dependencies/integration: Captures hook-family dependent metadata path differences.
- Risks/study notes: Useful reference when debugging inet-vs-netdev semantic divergence.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t`
- Purpose: Ether/VLAN matching tests across `ip/ip6/inet/bridge/netdev`.
- Key symbols/config: `ether saddr`, `vlan id`, `ether type vlan`; includes invalid dependency case.
- Dependencies/integration: Checks auto-dependency handling for link-layer usage.
- Risks/study notes: Explicit fail (`ether type ip vlan id`) validates dependency graph correctness.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t.json`
- Purpose: AST expectations for Ether and VLAN expressions.
- Key symbols/config: `payload.protocol="ether"` / `"vlan"` fields, plus action forms.
- Dependencies/integration: Ensures parser canonicalizes equivalent syntax (`ether type vlan vlan id 2` -> `vlan id 2`).
- Risks/study notes: Dependency simplification is encoded in expected JSON, not only runtime.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t.json.output`
- Purpose: Canonical output normalization checks for Ether rules.
- Key symbols/config: Removal of explicit `iiftype ether` when redundant.
- Dependencies/integration: Confirms optimizer simplification for link-layer contexts.
- Risks/study notes: Over-simplification risk if environment lacks Ethernet ingress type guarantees.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t.payload`
- Purpose: Backend lowering in `inet`/`netdev` for Ether/VLAN tests.
- Key symbols/config: `iiftype` and EtherType checks, VLAN tag masking (`& 0x0fff`), accept action.
- Dependencies/integration: Demonstrates how VLAN expressions compile to raw link header loads.
- Risks/study notes: VLAN offset assumptions are fixed; stacked VLAN/QinQ not covered.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t.payload.bridge`
- Purpose: Bridge-family backend expectations for Ether/VLAN.
- Key symbols/config: Similar loads without some `meta iiftype`/`protocol` guards due bridge context.
- Dependencies/integration: Reference for bridge-specific simplification paths.
- Risks/study notes: Behavior differs from inet/netdev; cross-family rule portability is limited.

### FILE: `sources/base-system/nftables/tests/py/inet/ether.t.payload.ip`
- Purpose: IPv4-family backend expectations when Ether fields are used.
- Key symbols/config: Retains `iiftype` guard and link-header loads within `ip` table.
- Dependencies/integration: Confirms link-layer access is still possible in L3 family under certain hooks.
- Risks/study notes: Can surprise users assuming `ip` family is pure L3.

### FILE: `sources/base-system/nftables/tests/py/inet/fib.t`
- Purpose: Tests `fib` expression semantics, result types, and `check exists/missing`.
- Key symbols/config: `fib ... oif/oifname/type/check`, vmaps, and concat with `ct mark`.
- Dependencies/integration: Exercises route lookup integration and type-vmap actions.
- Risks/study notes: Multiple explicit fail cases protect against illegal key/result combinations.

### FILE: `sources/base-system/nftables/tests/py/inet/fib.t.json`
- Purpose: AST expectations for FIB lookups and vmap/mangle compositions.
- Key symbols/config: `fib.flags` arrays/scalars, `result`, boolean `exists/missing` mapping.
- Dependencies/integration: Validates composition with `meta mark set` and concatenated map keys.
- Risks/study notes: Scalar-vs-array flag normalization handled later; tests both shapes.

### FILE: `sources/base-system/nftables/tests/py/inet/fib.t.json.output`
- Purpose: Canonicalized JSON output for FIB expressions.
- Key symbols/config: Normalized `flags` arrays and reordered vmap elements.
- Dependencies/integration: Confirms deterministic serialization independent of input order.
- Risks/study notes: Output set reordering can affect textual diffs; semantic equality remains unchanged.

### FILE: `sources/base-system/nftables/tests/py/inet/fib.t.payload`
- Purpose: Backend instruction expectations for FIB queries.
- Key symbols/config: `fib ... => reg`, `present` checks, maps, and meta-mark assignment.
- Dependencies/integration: Shows low-level route result codes (`type local` etc.) mapped to integers.
- Risks/study notes: Some map declarations are abbreviated in dump; parser of payload expectations must tolerate that formatting.

### FILE: `sources/base-system/nftables/tests/py/inet/geneve.t`
- Purpose: Tests tunneled-payload matching via Geneve encapsulation.
- Key symbols/config: Requires `udp dport 6081` dependency; inner fields across `geneve`/`ip`/`udp`/`icmp`/`ether`/`vlan`, concat inner addresses.
- Dependencies/integration: Validates tunnel context gating and read-only constraints (`set` on tunnel fields fails).
- Risks/study notes: Strong dependency on encapsulation port; nonstandard Geneve ports are not covered.

### FILE: `sources/base-system/nftables/tests/py/inet/geneve.t.json`
- Purpose: AST for Geneve tunnel expressions.
- Key symbols/config: `payload` entries include `tunnel: "geneve"` and nested protocol fields.
- Dependencies/integration: Ensures parser marks tunneled context explicitly for backend.
- Risks/study notes: Tunnel-tag correctness is central; wrong tag could incorrectly read outer headers.

### FILE: `sources/base-system/nftables/tests/py/inet/geneve.t.payload`
- Purpose: Backend lowering for Geneve inner-packet matching.
- Key symbols/config: `inner type 2 hdrsize 8 flags f` wrappers around `meta/payload` operations.
- Dependencies/integration: Confirms sequence of outer UDP guard, then inner protocol/family guards.
- Risks/study notes: Hardcoded `hdrsize 8` assumes base Geneve header without options variability in this test set.

### FILE: `sources/base-system/nftables/tests/py/inet/gre.t`
- Purpose: GRE tunnel matching tests (non-eth payload focus).
- Key symbols/config: `gre version`, inner `ip/udp/icmp` fields, dscp and concat; explicit fail for `ether`/`vlan`.
- Dependencies/integration: Validates that plain GRE path does not expose Ethernet/VLAN inner fields here.
- Risks/study notes: Clear contrast with `gretap` suite; mixing expectations between them is a common pitfall.

### FILE: `sources/base-system/nftables/tests/py/inet/gre.t.json`
- Purpose: AST expectations for GRE tunnel matches.
- Key symbols/config: `tunnel: "gre"` tags on inner payload expressions.
- Dependencies/integration: Confirms syntax and family-aware inner field references.
- Risks/study notes: No JSON entries for known-fail cases; failures are only represented in `.t`.

### FILE: `sources/base-system/nftables/tests/py/inet/gre.t.payload`
- Purpose: Backend expectations for GRE tunnel reads.
- Key symbols/config: `inner type 3 hdrsize 4 flags c`, protocol checks and field loads.
- Dependencies/integration: Demonstrates inner parsing path distinct from Geneve/Gretap.
- Risks/study notes: GRE flag/option variants beyond tested path may need extra coverage.

### FILE: `sources/base-system/nftables/tests/py/inet/gretap.t`
- Purpose: GRE TAP tunnel tests including Ethernet/VLAN inner access.
- Key symbols/config: Inner `ether saddr`, `vlan id`, plus IP/L4 fields and concat matching.
- Dependencies/integration: Complements `gre.t` to prove ethernet-capable tunnel context.
- Risks/study notes: Same read-only constraint (`set` on inner field fails) remains.

### FILE: `sources/base-system/nftables/tests/py/inet/gretap.t.json`
- Purpose: AST for Gretap tunnel payload expressions.
- Key symbols/config: `tunnel: "gretap"` on inner payload lookups across L2/L3/L4.
- Dependencies/integration: Ensures parser differentiates gretap vs gre semantic field space.
- Risks/study notes: Useful for verifying tunnel-kind dispatch logic.

### FILE: `sources/base-system/nftables/tests/py/inet/gretap.t.payload`
- Purpose: Backend lowering for Gretap rules.
- Key symbols/config: `inner type 4 hdrsize 4 flags e` and inner header loads for L2/L3/L4.
- Dependencies/integration: Confirms expected opcode variant for gretap inner parsing.
- Risks/study notes: Like GRE/Geneve, fixed header-size assumptions are encoded.

### FILE: `sources/base-system/nftables/tests/py/inet/icmp.t`
- Purpose: Tests implicit nfproto dependencies for `icmp` vs `icmpv6` in `inet` output chain.
- Key symbols/config: Bare `icmp type`/`icmpv6 type`, plus explicit `meta nfproto` combinations.
- Dependencies/integration: Validates dependency elimination only when redundant and safe.
- Risks/study notes: Cross-proto combos (`ipv4` + `icmpv6`) are accepted in syntax and intentionally tested.

### FILE: `sources/base-system/nftables/tests/py/inet/icmp.t.json`
- Purpose: AST expectations for ICMP/ICMPv6 type matches and explicit nfproto conditions.
- Key symbols/config: `payload.protocol="icmp"` or `"icmpv6"` with `type` enum.
- Dependencies/integration: Baseline before optimizer removes redundant nfproto.
- Risks/study notes: Shows parser accepts semantically odd combos; backend constraints decide behavior.

### FILE: `sources/base-system/nftables/tests/py/inet/icmp.t.json.output`
- Purpose: Canonical-output checks for dropped redundant nfproto guards.
- Key symbols/config: Keeps only `icmp type` or `icmpv6 type` in certain contexts.
- Dependencies/integration: Confirms dependency optimizer understands implied L3 family.
- Risks/study notes: Must not remove explicit guard when it changes matching domain.

### FILE: `sources/base-system/nftables/tests/py/inet/icmp.t.payload`
- Purpose: Backend rule dumps for ICMP dependency behavior.
- Key symbols/config: Explicit `nfproto` + `l4proto` guards and type-byte compares (`0x08`, `0x80`).
- Dependencies/integration: Demonstrates final opcode-level safety irrespective of JSON simplification.
- Risks/study notes: Even odd nfproto/proto combinations compile; semantic usefulness left to author.

### FILE: `sources/base-system/nftables/tests/py/inet/icmpX.t`
- Purpose: Tests mixed `ip protocol`/`meta l4proto` dependencies for ICMP and ICMPv6.
- Key symbols/config: Explicit IPv4 protocol checks, `ip6 nexthdr`, and anti-optimization case for icmpv6-in-ipv4.
- Dependencies/integration: Guards against dropping required dependency when user intentionally matches encapsulated odd cases.
- Risks/study notes: Critical regression test for optimizer overreach.

### FILE: `sources/base-system/nftables/tests/py/inet/icmpX.t.json`
- Purpose: AST expectations for mixed protocol dependency expressions.
- Key symbols/config: Separate `ip protocol`, `ip6 nexthdr`, `meta l4proto`, and `icmpv6 type`.
- Dependencies/integration: Preserves explicit user dependencies in pre-output form.
- Risks/study notes: Last case intentionally redundant in appearance but semantically required.

### FILE: `sources/base-system/nftables/tests/py/inet/icmpX.t.json.output`
- Purpose: Canonicalized output checks for protocol-name to numeric/type enum conversion.
- Key symbols/config: `icmp`->1, `icmpv6`->58, type `1`->`destination-unreachable`.
- Dependencies/integration: Confirms both numeric and symbolic normalization in output.
- Risks/study notes: Semantic transforms of numeric ICMP type to name must remain protocol-aware.

### FILE: `sources/base-system/nftables/tests/py/inet/icmpX.t.payload`
- Purpose: Backend lowering for mixed ICMP dependency cases.
- Key symbols/config: `nfproto` guards, network-header protocol byte checks, and l4 type compares.
- Dependencies/integration: Shows explicit retention of both `ip protocol` and `meta l4proto` in anti-optimization case.
- Risks/study notes: Final rule uses `inet filter input` naming unlike others; likely harness artifact but worth verifying.

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t`
- Purpose: Tests concatenated key matching involving IP and Ether fields; plus invalid overlapping vmap intervals.
- Key symbols/config: `ip saddr . ip daddr . ether saddr` set-concat, vmap range failure cases.
- Dependencies/integration: Exercises concat set typing and interval conflict validation.
- Risks/study notes: Fail cases target interval-map consistency checks (overlap/ordering constraints).

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t.json`
- Purpose: AST expectation for triple-concat IP+IP+Ether set match.
- Key symbols/config: `concat` of two IPv4 addresses and one MAC against single-element set.
- Dependencies/integration: Baseline for multi-register payload assembly in backend.
- Risks/study notes: No JSON for fail cases; validation logic coverage remains in `.t` only.

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t.payload`
- Purpose: Generic payload dump for concat match rule.
- Key symbols/config: iiftype guard then loads to `reg1/reg9/reg10` and set lookup.
- Dependencies/integration: Confirms multi-field concat lowers into consecutive register loads.
- Risks/study notes: Chain header says `inet test-ip input` while declarations use `test-inet`; check fixture naming consistency.

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t.payload.bridge`
- Purpose: Bridge-specific lowering for same concat match.
- Key symbols/config: Uses `meta protocol 0x0800` instead of `nfproto`.
- Dependencies/integration: Demonstrates bridge family protocol gating style.
- Risks/study notes: Useful comparator for inet/netdev family-specific guards.

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t.payload.inet`
- Purpose: Inet-family lowering for concat match.
- Key symbols/config: Explicit `nfproto ipv4` + `iiftype ether` before multi-field loads.
- Dependencies/integration: Canonical reference for `inet` dependency insertion.
- Risks/study notes: Good template for debugging concat set failures in mixed-layer rules.

### FILE: `sources/base-system/nftables/tests/py/inet/ip.t.payload.netdev`
- Purpose: Netdev-family lowering for concat match.
- Key symbols/config: `meta protocol 0x0800` + `iiftype` + payload loads and lookup.
- Dependencies/integration: Mirrors inet behavior but with netdev metadata path.
- Risks/study notes: Confirms netdev can handle complex concat keys without nfproto.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t`
- Purpose: Tests dependency retention around `ip protocol tcp` with additional predicates/counter.
- Key symbols/config: Cases where dependency could be removed vs must be retained; `ether type ip tcp dport`.
- Dependencies/integration: Targets optimizer ordering with side-effect statements (`counter`).
- Risks/study notes: Counter-position cases are important to prevent semantic shifts during rule simplification.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t.json`
- Purpose: AST references for dependency-optimization scenarios.
- Key symbols/config: `ip protocol`, `ip saddr`, `tcp dport`, `counter`, `ether type`.
- Dependencies/integration: Establishes pre-normalization structure across semantically similar rules.
- Risks/study notes: Explicitly keeping protocol match even when seemingly implied is intentional in several cases.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t.json.output`
- Purpose: Canonical output for IP protocol alias normalization (`tcp`->6).
- Key symbols/config: Numeric protocol in output; action/order preserved (including counters).
- Dependencies/integration: Confirms serializer normalizes names but does not drop intended dependencies.
- Risks/study notes: Only subset has output checks; additional canonicalization behaviors rely on other suites.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t.payload`
- Purpose: Backend lowering for inet-family dependency scenarios.
- Key symbols/config: `nfproto 0x02`, protocol byte at `network+9`, optional counter opcode.
- Dependencies/integration: Validates preservation of explicit `ip protocol` checks in final IR.
- Risks/study notes: `ether type ip` path uses link-header checks plus l4proto, showing alternate dependency chain.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t.payload.bridge`
- Purpose: Bridge-family lowering for same IP/TCP dependency cases.
- Key symbols/config: `meta protocol 0x0800` in place of `nfproto`.
- Dependencies/integration: Ensures optimizer behavior is consistent across family backends.
- Risks/study notes: Bridge path lacks some meta guards seen in inet; context assumptions differ.

### FILE: `sources/base-system/nftables/tests/py/inet/ip_tcp.t.payload.netdev`
- Purpose: Netdev-family lowering for IP/TCP dependency cases.
- Key symbols/config: `meta protocol` checks, payload protocol byte checks, counter placement.
- Dependencies/integration: Demonstrates side-effect-safe ordering in netdev pipeline.
- Risks/study notes: Good regression suite for merge/reorder passes involving counter and payload ops.

### FILE: `sources/base-system/nftables/tests/py/inet/ipsec.t`
- Purpose: Tests nft `ipsec`/xfrm match expressions for reqid/spnum/spi and addr keys.
- Key symbols/config: `ipsec in/out`, `spnum` bounds, family-specific addr keys, expected fail constraints.
- Dependencies/integration: Validates xfrm metadata access grammar and value range checking.
- Risks/study notes: Includes out-of-range checks (`0x100000000`, `spnum 256`) to guard integer-bound regressions.

### FILE: `sources/base-system/nftables/tests/py/inet/ipsec.t.json`
- Purpose: AST expectations for ipsec/xfrm expressions.
- Key symbols/config: `ipsec` object fields: `dir`, `key`, `spnum`, optional `family`; set/prefix mix for addr.
- Dependencies/integration: Defines structured representation consumed by backend xfrm loader.
- Risks/study notes: Family + key combinations are strict; invalid combos are only asserted in `.t` fail cases.

### FILE: `sources/base-system/nftables/tests/py/inet/ipsec.t.payload`
- Purpose: Backend lowering for xfrm-based matches.
- Key symbols/config: `xfrm load in/out <spnum> <field>`, range cmp, set lookups for prefixes.
- Dependencies/integration: Confirms translation from `ipsec` high-level syntax to xfrm opcodes.
- Risks/study notes: Chain names in payload (`ipsec-input`, `ipsec-post`) differ from `.t` alias names, suggesting fixture indirection.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t`
- Purpose: Tests map-based assignment to `meta mark` from IP fields.
- Key symbols/config: `mark set ip saddr map {...}`, `mark set ip hdrlength map {...}`.
- Dependencies/integration: Validates map lookup used as RHS of mangle expression.
- Risks/study notes: Canonical output sorts map entries; order-sensitive assumptions should be avoided.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t.json`
- Purpose: AST references for mangle-with-map expressions.
- Key symbols/config: `mangle.key=meta mark`, `value.map.key=payload`, `data.set` pairs.
- Dependencies/integration: Frontend representation for map object construction.
- Risks/study notes: Hex strings in input map values convert later; type normalization must be deterministic.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t.json.output`
- Purpose: Canonicalized map JSON output.
- Key symbols/config: Values converted to ints and entries sorted by key.
- Dependencies/integration: Ensures stable serializer output for reproducible diffs.
- Risks/study notes: Sorting behavior may hide input order; debugging should inspect canonical form.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t.payload`
- Purpose: Backend lowering for inet map-to-mark rules.
- Key symbols/config: `__map%d` objects, `nfproto` guard, payload extraction (including hdrlength mask), `meta set mark`.
- Dependencies/integration: Confirms map lookup into destination register feeding mangle op.
- Risks/study notes: Header-length extraction depends on bit masking; endian/bitwise bugs are likely failure points.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t.payload.ip`
- Purpose: IPv4-family lowering for same map rules.
- Key symbols/config: No `nfproto` guard needed; direct payload + map lookup + mark set.
- Dependencies/integration: Shows simplification when family is fixed.
- Risks/study notes: Contrasts inet behavior, useful when comparing unwanted extra guards.

### FILE: `sources/base-system/nftables/tests/py/inet/map.t.payload.netdev`
- Purpose: Netdev lowering for map rules.
- Key symbols/config: Uses `meta protocol 0x0800` guard then same map flow.
- Dependencies/integration: Confirms map mangle path works in ingress netdev context.
- Risks/study notes: Protocol guard is necessary to avoid interpreting non-IPv4 frames.

### FILE: `sources/base-system/nftables/tests/py/inet/meta.t`
- Purpose: Broad meta-expression test suite (nfproto, protocol, secpath/ipsec, mark arithmetic, concat sets).
- Key symbols/config: `meta nfproto`, `meta protocol`, `meta ipsec/secpath`, `meta mark set ...`, concat sets with payload/meta fields.
- Dependencies/integration: Central coverage for dependency optimization and expression evaluator typing.
- Risks/study notes: Several fail cases plus complex bitwise/mixed-width ops; high regression surface.

### FILE: `sources/base-system/nftables/tests/py/inet/meta.t.json`
- Purpose: AST expectations for varied meta expressions and mangles.
- Key symbols/config: bitwise trees (`&`, `|`, `>>`), concat sets/ranges, protocol name literals, meta keys.
- Dependencies/integration: Defines normalized frontend structure for complex evaluator paths.
- Risks/study notes: Mixed scalar/list encoding for flags and literal names requires careful canonicalization.

### FILE: `sources/base-system/nftables/tests/py/inet/meta.t.json.output`
- Purpose: Canonical output checks for dependency/alias simplifications.
- Key symbols/config: Dropped redundant `meta nfproto` in one case, `tcp`->`6`, `secpath` rewritten as `ipsec`.
- Dependencies/integration: Verifies optimizer and synonym normalization behavior.
- Risks/study notes: Semantic synonyms (`secpath` vs `ipsec`) can confuse users when reading round-tripped output.

### FILE: `sources/base-system/nftables/tests/py/inet/meta.t.payload`
- Purpose: Backend IR for extensive meta-expression cases.
- Key symbols/config: nfproto/l4proto/protocol loads, secpath boolean tests, bitwise mark computations, concat lookups, dscp extraction for IPv4/IPv6.
- Dependencies/integration: Provides end-to-end evidence of evaluator lowering across many expression classes.
- Risks/study notes: Includes byteorder conversions (`hton`/`ntoh`) in concat/dscp paths; endian bugs likely to appear here first.

### FILE: `sources/base-system/nftables/tests/py/inet/payloadmerge.t`
- Purpose: Tests payload-merging optimizer behavior for adjacent TCP field comparisons.
- Key symbols/config: sport+dport combinations with different operators, explicit `meta l4proto` cases.
- Dependencies/integration: Ensures merge occurs only when safe (`==` + `==` case) and not for mixed/negated/relational cases.
- Risks/study notes: Incorrect merge can change semantics for `!=`, `>`, or mixed comparisons.

### FILE: `sources/base-system/nftables/tests/py/inet/payloadmerge.t.json`
- Purpose: AST expectations for merge/non-merge scenarios.
- Key symbols/config: Separate payload match nodes with varying operators.
- Dependencies/integration: Input to optimizer pass deciding merge eligibility.
- Risks/study notes: `meta l4proto 6 tcp dport 22` already reduced to single tcp match in JSON, showing prior dependency simplification.

### FILE: `sources/base-system/nftables/tests/py/inet/payloadmerge.t.payload`
- Purpose: Backend proof of merge decisions.
- Key symbols/config: First case merged into one 4-byte load/compare (`0x00010002`); other cases remain split loads.
- Dependencies/integration: Directly validates low-level optimization correctness.
- Risks/study notes: Excellent micro-benchmark target for payload engine changes.

### FILE: `sources/base-system/nftables/tests/py/inet/reject.t`
- Purpose: Comprehensive reject-action tests for `icmp`, `icmpv6`, `icmpx`, and `tcp reset`.
- Key symbols/config: Default `reject`, family-specific defaults, explicit code/type variants, fail cases for invalid combinations.
- Dependencies/integration: Validates action selection by nfproto/l4proto context and canonical action rewriting.
- Risks/study notes: Cross-family misuse tests are critical safety checks.

### FILE: `sources/base-system/nftables/tests/py/inet/reject.t.json`
- Purpose: AST references for reject actions and combinations.
- Key symbols/config: `reject` object with `type`/`expr`, numeric alias handling (`icmpx 3`), contextual match prefixes.
- Dependencies/integration: Frontend representation of rejection semantics prior normalization.
- Risks/study notes: `reject` null vs explicit expression has context-dependent meaning; easy source of misunderstandings.

### FILE: `sources/base-system/nftables/tests/py/inet/reject.t.json.output`
- Purpose: Canonical output checks for default reject resolution and dependency stripping.
- Key symbols/config: Bare `reject` becomes `icmpx port-unreachable`; family-guarded rejects become explicit `icmp`/`icmpv6`.
- Dependencies/integration: Confirms serializer emits explicit terminal semantics.
- Risks/study notes: Round-trip output can look more specific than input; users may misread as behavior change.

### FILE: `sources/base-system/nftables/tests/py/inet/reject.t.payload.inet`
- Purpose: Backend action code mapping for reject variants.
- Key symbols/config: `reject type/code` mappings, optional nfproto and l4proto guards, plus preconditions in mixed Ether/IP example.
- Dependencies/integration: Shows final kernel-side action encoding decisions.
- Risks/study notes: Numeric type/code tables are implicit; tests are key documentation for expected mapping.

### FILE: `sources/base-system/nftables/tests/py/inet/rt.t`
- Purpose: Route metadata expression tests (`rt nexthop`, `rt mtu`) in inet output context.
- Key symbols/config: Requires family context for ambiguous `rt nexthop`; mss rewrite from `rt mtu`.
- Dependencies/integration: Validates context inference and write-expression support to TCP options.
- Risks/study notes: Missing/wrong context fail cases prevent ambiguous address-family interpretation.

### FILE: `sources/base-system/nftables/tests/py/inet/rt.t.json`
- Purpose: AST expectations for route-key reads and TCP option mangle from route MTU.
- Key symbols/config: `rt.key` with optional `family`, and `tcp option maxseg size set`.
- Dependencies/integration: Connects route subsystem metadata with packet mangling expressions.
- Risks/study notes: TCP option writer paths are specialized and often under-tested elsewhere.

### FILE: `sources/base-system/nftables/tests/py/inet/rt.t.json.output`
- Purpose: Canonical output for rt family inference.
- Key symbols/config: `rt nexthop` gains explicit `"family":"ip"` in output.
- Dependencies/integration: Confirms normalization from context-implied family to explicit representation.
- Risks/study notes: Family inference rules must remain deterministic to avoid noisy diffs.

### FILE: `sources/base-system/nftables/tests/py/inet/rt.t.payload`
- Purpose: Backend lowering for route lookups and tcpopt rewrite.
- Key symbols/config: `rt load nexthop4/6`, `rt load tcpmss`, byteorder conversion, `exthdr write tcpopt`.
- Dependencies/integration: Demonstrates interaction between routing metadata and transport header modification.
- Risks/study notes: MSS rewrite correctness depends on endian conversion; easy place for subtle bugs.

### FILE: `sources/base-system/nftables/tests/py/inet/sctp.t`
- Purpose: Large SCTP suite: basic header fields plus chunk presence/field extraction.
- Key symbols/config: sport/dport/checksum/vtag, all chunk names, chunk-specific fields (`stream`, `initial-tsn`, etc.).
- Dependencies/integration: Validates both normal payload matching and SCTP chunk extension header access.
- Risks/study notes: Very high coverage; chunk parser regressions should surface quickly here.

### FILE: `sources/base-system/nftables/tests/py/inet/sctp.t.json`
- Purpose: AST expectations for SCTP scalar/range/set and chunk expressions.
- Key symbols/config: `payload.protocol="sctp"` fields and `sctp chunk` object (`name`, optional `field`, `exists` boolean).
- Dependencies/integration: Defines frontend model for chunk addressing by chunk type.
- Risks/study notes: Chunk-name enum set is extensive; additions/removals need synchronized test updates.

### FILE: `sources/base-system/nftables/tests/py/inet/sctp.t.payload`
- Purpose: Backend expectations for SCTP header and chunk operations.
- Key symbols/config: `l4proto 0x84`, fixed offsets for base header fields, `exthdr load ... present` and per-chunk offsets.
- Dependencies/integration: Confirms translation of chunk selectors to extension-header machinery.
- Risks/study notes: Uses many literal chunk IDs (`128`, `192`, `193`); mapping accuracy is crucial.

### FILE: `sources/base-system/nftables/tests/py/inet/sets.t`
- Purpose: Named set declaration/use tests, including timeouts and concatenated interval sets.
- Key symbols/config: `!set` declarations, `?set` element inserts, membership and negated membership tests.
- Dependencies/integration: Exercises runtime set typing across ipv4/ipv6 and concat tuple domains.
- Risks/study notes: Includes intentional fail cases for cross-family set misuse.

### FILE: `sources/base-system/nftables/tests/py/inet/sets.t.json`
- Purpose: AST expectations for set membership and inline concat-set literals.
- Key symbols/config: right-hand `@setN`, concat LHS, and inline set with prefix/range components.
- Dependencies/integration: Validates parser binding of named sets vs anonymous inline sets.
- Risks/study notes: Declarations/inserts are in `.t` only; JSON focuses on rule references.

### FILE: `sources/base-system/nftables/tests/py/inet/sets.t.payload.bridge`
- Purpose: Bridge-family lowering for set membership rules.
- Key symbols/config: `meta protocol` guards, named set lookups (`set1/set2/set3`), concat register loads.
- Dependencies/integration: Confirms named-set resolution in bridge context.
- Risks/study notes: Mixed named and anonymous set objects in same file highlight two code paths.

### FILE: `sources/base-system/nftables/tests/py/inet/sets.t.payload.inet`
- Purpose: Inet-family lowering for same set rules.
- Key symbols/config: `nfproto` + `l4proto` guards, named set lookups, concat tuple lookups.
- Dependencies/integration: Canonical inet reference for typed set membership.
- Risks/study notes: Header shows bare `inet` for some chains; formatting artifact but can confuse quick scans.

### FILE: `sources/base-system/nftables/tests/py/inet/sets.t.payload.netdev`
- Purpose: Netdev-family lowering for set-based matches.
- Key symbols/config: `meta protocol` guard, tuple loads, named and anonymous set lookups.
- Dependencies/integration: Ensures ingress netdev path supports same set semantics.
- Risks/study notes: Similarity across bridge/netdev payloads helps isolate family-specific metadata bugs.

### FILE: `sources/base-system/nftables/tests/py/inet/snat.t`
- Purpose: SNAT/masquerade tests for inet postrouting with family inference rules.
- Key symbols/config: explicit `snat ip/ip6`, inferred family from `ip saddr`, `masquerade random`, invalid cross-family targets.
- Dependencies/integration: Validates nat-family constraints and inference logic.
- Risks/study notes: Multiple fail cases guard against unsafe implicit family guesses.

### FILE: `sources/base-system/nftables/tests/py/inet/snat.t.json`
- Purpose: AST expectations for SNAT and masquerade forms.
- Key symbols/config: `snat` object with family+addr, `masquerade.flags`.
- Dependencies/integration: Frontend structured NAT action representation.
- Risks/study notes: Inference result is already reflected (e.g., family set in inferred-case output expectation in `.t`).

### FILE: `sources/base-system/nftables/tests/py/inet/snat.t.json.output`
- Purpose: Canonical output normalization for masquerade flags.
- Key symbols/config: Scalar `"random"` normalized to array `["random"]`.
- Dependencies/integration: Serializer consistency check for flag-valued actions.
- Risks/study notes: Flag shape differences are frequent source of brittle snapshot tests.

### FILE: `sources/base-system/nftables/tests/py/inet/snat.t.payload`
- Purpose: Backend lowering for SNAT and masquerade.
- Key symbols/config: `nat snat ip/ip6`, immediate addr regs, and `masq flags 0x4`.
- Dependencies/integration: Confirms postrouting NAT opcode generation with preceding matches.
- Risks/study notes: Family inference case includes explicit `nfproto` guard before matching `ip saddr`.

### FILE: `sources/base-system/nftables/tests/py/inet/socket.t`
- Purpose: Tests `socket` expression keys in prerouting (`transparent`, `mark`, `wildcard`).
- Key symbols/config: boolean-like fields constrained to 0/1; invalid value `2` fails.
- Dependencies/integration: Validates socket-lookup expression syntax in multiple families.
- Risks/study notes: Range validation is narrow and explicit; likely stable.

### FILE: `sources/base-system/nftables/tests/py/inet/socket.t.json`
- Purpose: AST expectations for socket key comparisons.
- Key symbols/config: `socket.key` values and integer RHS.
- Dependencies/integration: Structured representation of socket match expressions.
- Risks/study notes: Only equality operator covered; other comparators not exercised here.

### FILE: `sources/base-system/nftables/tests/py/inet/socket.t.payload`
- Purpose: Backend lowering for socket expressions.
- Key symbols/config: `socket load <key> => reg`, compare against scalar values.
- Dependencies/integration: Confirms kernel expression backend wiring for socket metadata.
- Risks/study notes: No family-guard ops shown; relies on hook/table context.

### FILE: `sources/base-system/nftables/tests/py/inet/synproxy.t`
- Purpose: Tests `synproxy` action syntax variants.
- Key symbols/config: bare synproxy, `mss`, `wscale`, flags `timestamp`, `sack-perm`.
- Dependencies/integration: Validates action parser for optional parameter combinations.
- Risks/study notes: No explicit fail cases; semantic validation likely elsewhere.

### FILE: `sources/base-system/nftables/tests/py/inet/synproxy.t.json`
- Purpose: AST expectations for synproxy action forms.
- Key symbols/config: `synproxy` object with optional `mss`, `wscale`, `flags` (scalar/list).
- Dependencies/integration: Frontend representation for action-only rules.
- Risks/study notes: Mixed scalar/list flag encoding normalized in `.json.output`.

### FILE: `sources/base-system/nftables/tests/py/inet/synproxy.t.json.output`
- Purpose: Canonical output for synproxy flags.
- Key symbols/config: single flags normalized to one-element arrays.
- Dependencies/integration: Serializer consistency checks for action flag shapes.
- Risks/study notes: Payload output does not show flags, so JSON canonicalization is key for flag coverage.

### FILE: `sources/base-system/nftables/tests/py/inet/synproxy.t.payload`
- Purpose: Backend lowering checks for synproxy actions.
- Key symbols/config: `synproxy mss <n> wscale <n>` opcode only; flag-only cases map to defaults (`mss 0 wscale 0`).
- Dependencies/integration: Confirms backend currently encodes only MSS/WSCALE in payload dump path.
- Risks/study notes: Potential observability gap: timestamp/sack-perm flags are not visible in this payload representation.

### FILE: `sources/base-system/nftables/tests/py/inet/tcp.t`
- Purpose: Extensive TCP expression coverage (ports, seq/ack/window/checksum/urgptr/doff, flags algebra, vmap/set/range).
- Key symbols/config: complex flag operations (`&`, `|`, membership, negation), service-name sets, and parser bug-history comments.
- Dependencies/integration: Core regression suite for payload parser, evaluator, simplifier, and pretty-printer.
- Risks/study notes: Contains known bug notes and one explicit fail case (`tcp flags & (...) ! syn`), making it a critical safety net.

### FILE: `sources/base-system/nftables/tests/py/inet/tcp.t.json`
- Purpose: AST expectations for the large TCP rule corpus.
- Key symbols/config: diverse expression forms including vmaps, bitwise trees, set-of-bitwise-values, and shorthand flag syntaxes.
- Dependencies/integration: Defines canonical frontend structures that downstream optimizer/backend must preserve semantically.
- Risks/study notes: This file is a de facto spec for TCP flag-expression normalization; changes here can signal user-visible syntax/round-trip shifts.

