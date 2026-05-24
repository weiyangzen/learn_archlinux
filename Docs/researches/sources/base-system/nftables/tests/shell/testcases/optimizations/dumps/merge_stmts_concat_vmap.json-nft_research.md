# Research: sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_concat_vmap.json-nft

Source group: `group-004235-16079d337643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/bitmask.json-nft`
- **Purpose:** JSON golden dump for bitmask optimization cases on `tcp flags`.
- **Important symbols/config:** `table inet t`; chains `ack_chain`, `urg_chain`, `c`; masked flag matches (`&`, `|`), set-based RHS, and `vmap` jump dispatch.
- **Dependencies/integration:** Companion to `bitmask.nft`; exercises JSON AST encoding of mask/set/vmap lowering.
- **Risks/study notes:** Flag-set equivalence is subtle (`ack|urg` vs masked superset); easy source of optimizer regressions.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/bitmask.nft`
- **Purpose:** Canonical nft syntax output for the same bitmask scenarios.
- **Important symbols/config:** `tcp flags & (...) == ...`; mixed scalar/set comparisons; `vmap` to `jump ack_chain|urg_chain`.
- **Dependencies/integration:** Text-form oracle paired with `bitmask.json-nft`.
- **Risks/study notes:** Parser/printer precedence around `&`, `|`, and set literals must remain stable.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/dependency_kill.json-nft`
- **Purpose:** JSON test matrix for dead/irrelevant dependency elimination across families.
- **Important symbols/config:** Families `bridge`, `ip`, `ip6`, `netdev`, `inet`; `meta protocol`, `meta nfproto`, `ether type`, `udp dport 67`.
- **Dependencies/integration:** Validates optimizer awareness of family-specific protocol dependencies.
- **Risks/study notes:** Wrong dependency assumptions can keep useless predicates or remove needed guards.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/dependency_kill.nft`
- **Purpose:** Printed ruleset for dependency-kill coverage.
- **Important symbols/config:** Repeated `udp dport 67` with varying protocol qualifiers in each family.
- **Dependencies/integration:** Human-readable oracle for the JSON case above.
- **Risks/study notes:** Good file to compare family semantics (`ip`/`ip6` vs `inet` dual-stack behavior).

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_counter.json-nft`
- **Purpose:** JSON oracle for merging statements while preserving counters.
- **Important symbols/config:** Chain policy `drop`; `ct state vmap` with per-element counters; port-set match + counter + verdict; concat-key `vmap` with counters.
- **Dependencies/integration:** Ensures optimizer does not drop/move counter semantics during merge.
- **Risks/study notes:** Counter attachment location (element vs rule stmt) is easy to mis-handle.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_counter.nft`
- **Purpose:** Canonical nft rendering of merged-with-counter forms.
- **Important symbols/config:** Inline `counter packets 0 bytes 0` in both rule body and vmap elements.
- **Dependencies/integration:** Text oracle paired with `merge_counter.json-nft`.
- **Risks/study notes:** Formatting differences can hide semantic drift; counters must stay bound to the intended path.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat.json-nft`
- **Purpose:** JSON NAT merge coverage for `dnat`, `snat`, `redirect`, `masquerade`.
- **Important symbols/config:** Tables `test1/test2/test4`; `map` and concat-map NAT targets; `oif lo accept` bypass.
- **Dependencies/integration:** Exercises optimizer/printer handling of NAT maps and mixed NAT statements.
- **Risks/study notes:** NAT family qualifiers and addr/port concat encoding are high-risk for regressions.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat.nft`
- **Purpose:** nft-format oracle for NAT merge cases.
- **Important symbols/config:** `dnat to ... map`, `dnat ip to ...`, `redirect to :tcp dport map`, plain `redirect`.
- **Dependencies/integration:** Companion output for NAT JSON AST test.
- **Risks/study notes:** Syntax variants (`dnat to` vs `dnat ip to`) encode different metadata; must round-trip correctly.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat_concat.json-nft`
- **Purpose:** JSON cases where NAT keys include concatenations/ranges.
- **Important symbols/config:** `snat` keyed by `ip saddr . tcp sport` with sport ranges; interface-guarded prefix-to-range map; redirect after set match.
- **Dependencies/integration:** Extends NAT merge tests to concat keys and interval-like values.
- **Risks/study notes:** Concat + range typing must remain unambiguous in AST.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat_concat.nft`
- **Purpose:** nft syntax for NAT concat merge scenarios.
- **Important symbols/config:** `snat to ip saddr . tcp sport map`; `oifname ... snat ip to ...`; multi-port redirect set.
- **Dependencies/integration:** Paired with JSON variant above.
- **Risks/study notes:** Useful for verifying printer emits ranges/prefixes in canonical compact form.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat_inet.json-nft`
- **Purpose:** JSON NAT merge tests in `inet` family with explicit IPv4 NAT family.
- **Important symbols/config:** Chains `prerouting`/`postrouting`; `dnat family ip` with 3-field concat key (`iifname`,`daddr`,`dport`); `snat family ip` map.
- **Dependencies/integration:** Checks dual-stack table with per-rule NAT family scoping.
- **Risks/study notes:** `inet` + `family ip` interactions are easy to break in optimizer transformations.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_nat_inet.nft`
- **Purpose:** Canonical text for `inet` NAT mapping.
- **Important symbols/config:** `dnat ip to iifname . ip daddr . tcp dport map`; `snat ip to ip daddr map`.
- **Dependencies/integration:** Output oracle for previous JSON.
- **Risks/study notes:** Confirms serializer keeps explicit `ip` qualifier inside `inet` table.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_reject.json-nft`
- **Purpose:** JSON tests for merged reject/drop rules across `ip` and `ip6`.
- **Important symbols/config:** Single host drop rule; concat set on `l4proto . daddr . dport`; reject variants (`icmp`/`icmpv6`/`tcp reset`) plus counters.
- **Dependencies/integration:** Verifies reject semantics survive match merging.
- **Risks/study notes:** Reject type differences by family are semantically important; must not normalize incorrectly.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_reject.nft`
- **Purpose:** nft-form reject merge oracle.
- **Important symbols/config:** Mixed `drop`, plain `reject`, and `reject with tcp reset`.
- **Dependencies/integration:** Companion printer output for `merge_reject.json-nft`.
- **Risks/study notes:** `meta l4proto` concat set readability helps validate merged multi-field matching.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts.json-nft`
- **Purpose:** Minimal JSON case for statement merging (`match + counter + verdict`).
- **Important symbols/config:** `ip daddr` set of 3 addresses, then `counter`, then `accept`.
- **Dependencies/integration:** Baseline regression test for standard merge pipeline.
- **Risks/study notes:** Simple case; good sentinel for accidental merge disablement.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts.nft`
- **Purpose:** Text oracle of the merged statement baseline.
- **Important symbols/config:** One compact rule with set, counter, accept.
- **Dependencies/integration:** Paired with previous JSON file.
- **Risks/study notes:** If output expands into multiple rules, merge logic likely regressed.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_concat.json-nft`
- **Purpose:** Broad JSON coverage of set merging on concatenated keys.
- **Important symbols/config:** Concat keys with interfaces, IPv4 addr/prefix/range, protocol+port, `udp dport . ct state`; chains `c1/c2/c3` with progressively denser pairs.
- **Dependencies/integration:** Stress-tests tuple typing, canonicalization, and set ordering with concat expressions.
- **Risks/study notes:** Mixed element kinds (scalar/prefix/range) in same concat set are a common edge case.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_concat.nft`
- **Purpose:** Canonical nft syntax for concat statement merge tests.
- **Important symbols/config:** Dot-concat notation and tuple sets across multiple chains.
- **Dependencies/integration:** Text oracle for complex concat-set JSON above.
- **Risks/study notes:** Chain-to-chain variation (`c1`→`c3`) appears designed to catch dedup/coalescing mistakes.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_concat_vmap.json-nft`
- **Purpose:** JSON tests for `vmap` keyed by concatenations.
- **Important symbols/config:** `pkttype . udp dport` and `ip saddr . ip daddr` keys mapping to accept/drop verdicts.
- **Dependencies/integration:** Covers vmap merge path when key type is tuple, not scalar.
- **Risks/study notes:** Tuple-key ordering must stay deterministic or dumps become unstable.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_concat_vmap.nft`
- **Purpose:** nft rendering for concat-key `vmap` cases.
- **Important symbols/config:** Compact `vmap` literals with tuple keys.
- **Dependencies/integration:** Companion oracle for previous JSON.
- **Risks/study notes:** Good reference for expected printer syntax of tuple vmaps.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_vmap.json-nft`
- **Purpose:** JSON coverage of scalar `vmap` merges including ranges and counters.
- **Important symbols/config:** `ct state vmap`; `tcp dport vmap` with range key `2-3`; `ip saddr vmap` elements with counters.
- **Dependencies/integration:** Ensures vmap element metadata survives merge.
- **Risks/study notes:** Counter-in-element semantics again critical.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_stmts_vmap.nft`
- **Purpose:** Text oracle for scalar/range/counter vmap cases.
- **Important symbols/config:** Three chains (`y/z/w`) demonstrating different key spaces.
- **Dependencies/integration:** Paired output for JSON vmap merge tests.
- **Risks/study notes:** Range key printing (`2-3`) is a sensitive normalization point.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmap.json-nft`
- **Purpose:** Minimal JSON vmap merge case with concat IPv4 addresses.
- **Important symbols/config:** Key `ip saddr . ip daddr`; 2 verdict mappings.
- **Dependencies/integration:** Baseline for concat vmap path.
- **Risks/study notes:** Simple sanity check for tuple-vmap serialization.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmap.nft`
- **Purpose:** nft syntax equivalent of minimal concat vmap case.
- **Important symbols/config:** One `vmap` line in chain `y`.
- **Dependencies/integration:** Companion to `merge_vmap.json-nft`.
- **Risks/study notes:** Useful golden for concise expected formatting.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmap_raw.json-nft`
- **Purpose:** Complex JSON raw-payload/tuple `vmap` case for DNS-like dispatch chains.
- **Important symbols/config:** Multiple helper chains; `udp length . payload(@th,160,128)` key; hex payload constants; `goto` targets; redirect/dnat/drop actions.
- **Dependencies/integration:** Exercises optimizer/printer on raw payload extraction plus vmap-to-chain control flow.
- **Risks/study notes:** Raw offsets/bit lengths are fragile; any endian/offset change breaks matching semantics.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmap_raw.nft`
- **Purpose:** nft representation of raw tuple-vmap DNS dispatch.
- **Important symbols/config:** `@th,160,128` raw payload syntax; length-range + hex tuple keys; chain-local fallback `drop`.
- **Dependencies/integration:** Text oracle for prior JSON.
- **Risks/study notes:** High complexity; best candidate for regression diffing when payload parser changes.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmaps.json-nft`
- **Purpose:** JSON tests for multiple independent vmaps plus dynamic set update.
- **Important symbols/config:** Dynamic set `s` (`ipv4_addr`, `size 65535`, `flags dynamic`); `update @s` with rate limit stmt; dport-vmap; l4proto-vmap to `goto` chains; trailing `log`.
- **Dependencies/integration:** Integrates set update statements with vmap optimizations in one chain.
- **Risks/study notes:** Mixing side-effecting `set update` and control-flow vmaps can expose ordering bugs.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/merge_vmaps.nft`
- **Purpose:** Canonical nft output for multi-vmap + dynamic set case.
- **Important symbols/config:** `update @s { ip saddr limit rate 12/minute burst 30 packets }`; two vmaps; final `log`.
- **Dependencies/integration:** Companion oracle for previous JSON.
- **Risks/study notes:** Rate-limit substatement formatting should remain stable.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/nomerge_raw_payload.json-nft`
- **Purpose:** JSON negative test: raw payload rules should not be merged.
- **Important symbols/config:** Raw `th` payload matches at same offset but different lengths (`32` vs `112`), both dropping; rule comments preserved.
- **Dependencies/integration:** Validates optimizer skip behavior for unsafe raw-payload merges.
- **Risks/study notes:** Merging here could silently change match domain and break signatures.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/nomerge_raw_payload.nft`
- **Purpose:** nft text oracle for non-merge raw payload rules.
- **Important symbols/config:** `@th,160,32` and `@th,160,112` kept as separate rules with comments.
- **Dependencies/integration:** Paired negative-output file.
- **Risks/study notes:** Comment retention is also part of behavioral expectation.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/nomerge_vmap.nodump`
- **Purpose:** Marker file indicating no dump output expected for this testcase.
- **Important symbols/config:** Empty content.
- **Dependencies/integration:** Likely consumed by test harness as “skip/none” oracle.
- **Risks/study notes:** Harness must treat empty marker distinctly from missing file.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/not_mergeable.json-nft`
- **Purpose:** JSON negative test for rules that look similar but are not mergeable.
- **Important symbols/config:** Two `counter + jump` rules to different targets (`t1`,`t2`), plus independent `vmap` jump by `ip version`.
- **Dependencies/integration:** Ensures optimizer respects differing jump targets/control-flow.
- **Risks/study notes:** Over-aggressive merge could collapse distinct jumps and change chain routing.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/not_mergeable.nft`
- **Purpose:** Text oracle confirming non-merged jump rules stay separate.
- **Important symbols/config:** Empty target chains `t1..t4`; chain `y` retains 3 distinct entries.
- **Dependencies/integration:** Companion to JSON negative case.
- **Risks/study notes:** Good regression target for “merge only when verdict-equivalent” logic.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/ruleset.json-nft`
- **Purpose:** Minimal/empty JSON ruleset baseline.
- **Important symbols/config:** Only `metainfo`.
- **Dependencies/integration:** Smoke test for empty dump generation path.
- **Risks/study notes:** Distinguishes valid empty ruleset from parse failure.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/ruleset.nft`
- **Purpose:** Empty nft text baseline for empty ruleset.
- **Important symbols/config:** No statements.
- **Dependencies/integration:** Paired with `ruleset.json-nft`.
- **Risks/study notes:** Serializer should emit truly empty output, not stray whitespace/tokens.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/single_anon_set.json-nft`
- **Purpose:** JSON coverage for single anonymous set expressions across many types.
- **Important symbols/config:** Scalar/prefix/range/set/concat matches; interface match; inequality (`!=`); `meta mark set ... map`; `ct state` set.
- **Dependencies/integration:** Broad parser/printer regression suite for anonymous-set lowering.
- **Risks/study notes:** Mixed expression kinds in one chain make this a key canonicalization test.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/single_anon_set.nft`
- **Purpose:** Canonical nft output for anonymous-set examples.
- **Important symbols/config:** Uses compact forms for prefixes/ranges/tuple sets and mark-map assignment.
- **Dependencies/integration:** Text oracle for previous JSON.
- **Risks/study notes:** Hex normalization of mark values (`0x...`) should be stable.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/single_anon_set_expr.json-nft`
- **Purpose:** JSON test for anonymous set element carrying extra expression metadata (counter).
- **Important symbols/config:** `meta mark == { elem(val=10,counter...) }`.
- **Dependencies/integration:** Validates expression-valued set element serialization.
- **Risks/study notes:** Easy to lose per-element counter when simplifying singleton sets.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/single_anon_set_expr.nft`
- **Purpose:** nft rendering of singleton anon-set-with-counter.
- **Important symbols/config:** `meta mark { 0x0000000a counter ... }`.
- **Dependencies/integration:** Companion oracle for prior JSON.
- **Risks/study notes:** Demonstrates counter placement inside set literal, not separate rule stmt.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_merge.json-nft`
- **Purpose:** JSON negative/partial-merge test where some candidates should stay separate.
- **Important symbols/config:** Named sets `udp_accepted`/`tcp_accepted`; range/set/scalar dport accepts in separate chains.
- **Dependencies/integration:** Ensures optimizer avoids unsafe merges across named-set references and mixed forms.
- **Risks/study notes:** Preserving intent around explicit named sets is important for maintainability and semantics.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_merge.nft`
- **Purpose:** nft oracle for skip-merge behavior.
- **Important symbols/config:** UDP chain keeps three rules; TCP chain has merged literal set + named set + range rule.
- **Dependencies/integration:** Paired with JSON skip case.
- **Risks/study notes:** Shows selective merge: some compaction allowed, but not full collapse.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_non_eq.json-nft`
- **Purpose:** JSON test ensuring non-`==` operators block merge.
- **Important symbols/config:** First rule includes `oifname != eth0`; second uses `oifname == eth0`; both with counter+accept.
- **Dependencies/integration:** Guards merge heuristics against mixing comparator semantics.
- **Risks/study notes:** Combining `!=` with `==` paths would invert or widen match space.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_non_eq.nft`
- **Purpose:** Text oracle for non-equality skip case.
- **Important symbols/config:** Two distinct rules preserved.
- **Dependencies/integration:** Companion to JSON above.
- **Risks/study notes:** Quick check that optimizer does not normalize away `!=`.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_unsupported.json-nft`
- **Purpose:** JSON test for patterns intentionally unsupported by merge optimization.
- **Important symbols/config:** Large interval set definition; two similar rules differing in `tcp dport` and `meta mark set`; separate concat-set accept rule.
- **Dependencies/integration:** Ensures unsupported stmt types (e.g., specific `mangle` variants/complex side effects) prevent unsafe merging.
- **Risks/study notes:** Important safety valve: optimizer should prefer no-merge over semantic risk.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/skip_unsupported.nft`
- **Purpose:** nft oracle showing unsupported cases remain explicit.
- **Important symbols/config:** Interval GEOIP-like set; two separate mark-setting rules; concat set accept.
- **Dependencies/integration:** Paired with JSON skip-unsupported case.
- **Risks/study notes:** Large interval literals also exercise formatting stability.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/variables.json-nft`
- **Purpose:** Minimal JSON baseline likely for variable-expansion edge path resulting in empty ruleset.
- **Important symbols/config:** `metainfo` only.
- **Dependencies/integration:** Acts like an empty-oracle testcase (similar to `ruleset`).
- **Risks/study notes:** Confirms variable preprocessing path can produce valid empty dump.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dumps/variables.nft`
- **Purpose:** Empty nft text companion for `variables.json-nft`.
- **Important symbols/config:** No content.
- **Dependencies/integration:** Final text oracle in this group for empty output handling.
- **Risks/study notes:** Keep strict emptiness expectations in snapshot comparisons.

