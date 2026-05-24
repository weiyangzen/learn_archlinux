# Research: sources/base-system/nftables/tests/shell/testcases/optimizations/merge_stmts_concat_vmap

Source group: `group-004234-bae286c8bbe1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/bitmask`
- **Purpose:** Exercises optimizer behavior for TCP flag bitmask comparisons, including matches that should be normalizable/mergeable and two terminal jump rules.
- **Important symbols/configuration:** `RULESET` defines `table inet t`; chain `c` has many `tcp flags & (...) == ...` forms; chains `ack_chain` and `urg_chain` are jump targets.
- **Dependencies:** Shell test harness env var `$NFT`; nft supports `inet` family and TCP flags expressions; `set -e`.
- **Integration role:** Regression coverage for bitmask simplification and preserving control-flow semantics (`jump ack_chain` vs `jump urg_chain`) after optimization (`-o`).
- **Risks:** Over-aggressive normalization could collapse distinct flag predicates or reorder in a way that alters which jump executes.
- **Study notes:** Compare optimizer output ordering and whether reduced masks still encode the original acceptance sets.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/dependency_kill`
- **Purpose:** Validates protocol-dependency pruning across multiple table families (`bridge`, `ip`, `ip6`, `netdev`, `inet`).
- **Important symbols/configuration:** Repeated rules combining `meta protocol`, `ether type`, and UDP dport checks; `inet` adds `meta nfproto ipv4/ipv6`.
- **Dependencies:** `$NFT -f`; family-specific parser/semantic checks for protocol context.
- **Integration role:** Ensures optimizer or dependency analysis removes impossible/redundant protocol constraints per family without rejecting valid mixed-family rulesets.
- **Risks:** Family-aware dependency logic can become too strict and reject syntactically valid but redundant rules, or too loose and keep dead predicates.
- **Study notes:** Cross-check which predicates are meaningful per hook/family and whether dead dependencies are dropped consistently.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_counter`
- **Purpose:** Tests rule merging when terminal statements include `counter` plus differing verdicts.
- **Important symbols/configuration:** Input chain policy `drop`; rules on `ct state`, `tcp dport`, and IP src/dst with `counter accept/drop`.
- **Dependencies:** `NFT_TEST_HAVE_set_expr` requirement marker; `$NFT -o`.
- **Integration role:** Guards optimizer passes that combine selectors while preserving per-rule counter semantics and verdict differences.
- **Risks:** Merging can accidentally coalesce counters that must remain distinct or alter counter placement relative to verdict.
- **Study notes:** Inspect optimized output for retained counter granularity, especially across accept/drop branches.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_nat`
- **Purpose:** Covers NAT-rule merge opportunities for DNAT, masquerade, and redirect forms.
- **Important symbols/configuration:** Three tables (`test1`, `test2`, `test4`), common `oif lo accept` guard, various `dnat to`, `masquerade`, `redirect` rules including ported and unported forms.
- **Dependencies:** `$NFT -o`; NAT expressions in `ip` tables.
- **Integration role:** Verifies optimizer can merge structurally similar NAT statements without mixing incompatible action types.
- **Risks:** Incorrect merges across NAT action classes or target formats can change translation behavior.
- **Study notes:** Check if same-match-shape NAT actions are grouped while distinct action kinds remain separate.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_nat_concat`
- **Purpose:** Tests merging with concatenated match keys and NAT actions in one chain.
- **Important symbols/configuration:** `snat` based on `ip saddr + tcp sport range`, `oifname ... snat ip to ip saddr map`, and duplicate-shape `redirect` rules.
- **Dependencies:** `NFT_TEST_HAVE_pipapo`; `$NFT -o`.
- **Integration role:** Exercises optimizer handling of concatenation/set backends and NAT action compatibility.
- **Risks:** Concat-aware merging may fail if backend support differs; map-based SNAT may be incorrectly folded with plain SNAT rules.
- **Study notes:** Verify concat rules are only merged when key/action domains are equivalent.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_nat_inet`
- **Purpose:** Validates NAT merge behavior in `inet` family with prerouting/postrouting chains.
- **Important symbols/configuration:** `table inet nat`; DNAT rules keyed by `iifname + ip daddr + tcp dport`; postrouting SNAT by destination IP.
- **Dependencies:** `NFT_TEST_HAVE_inet_nat`; `$NFT -o`.
- **Integration role:** Ensures optimizer works with inet NAT capability gates and mixed-family NAT semantics.
- **Risks:** Inet NAT support differences across kernels/userspace may cause portability issues; merges must not cross chain/hook boundaries.
- **Study notes:** Confirm rule grouping respects hook context and address-family-specific matches.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_reject`
- **Purpose:** Checks merge behavior for reject/drop rules and reject variants in IPv4 and IPv6 tables.
- **Important symbols/configuration:** `meta l4proto tcp` + addr + dport with `counter ... drop/reject/reject with tcp reset`; separate `ip` and `ip6` rulesets.
- **Dependencies:** `$NFT -o`.
- **Integration role:** Regression coverage for verdict/action normalization where reject subtype matters.
- **Risks:** Merging reject/default reject/tcp-reset reject incorrectly would alter on-wire behavior.
- **Study notes:** Ensure optimizer preserves reject flavor and does not merge with plain drop.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_stmts`
- **Purpose:** Minimal check for merging identical statement tails (`counter accept`) across different destination IP matches.
- **Important symbols/configuration:** Three `ip daddr ... counter accept comment "testX"` rules.
- **Dependencies:** `$NFT -o`.
- **Integration role:** Tests whether optimizer can consolidate equivalent verdict/counter structure while handling per-rule comments.
- **Risks:** Comments may block merge or be lost unexpectedly depending on merge policy.
- **Study notes:** Observe whether comments are retained, dropped, or force no-merge.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_stmts_concat`
- **Purpose:** Broad concat-merging coverage across interface/IP tuples, protocol-port concatenations, and set forms.
- **Important symbols/configuration:** First ruleset mixes `iifname + ip saddr + ip daddr` with single IP, CIDR, and range; includes `ip protocol . th dport` set. Second ruleset compares chains `c1/c2/c3` with scalar vs set-valued `udp dport` and `iifname`.
- **Dependencies:** `NFT_TEST_HAVE_pipapo`; `$NFT -o`.
- **Integration role:** Stress-tests optimizer’s concat canonicalization and merge safety with heterogeneous set expressions.
- **Risks:** Subtle semantic drift if scalar/set/range forms are normalized inconsistently.
- **Study notes:** Useful for understanding which concat shapes are considered equivalent by optimizer.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_stmts_concat_vmap`
- **Purpose:** Validates conversion/merging toward vmap-like structures using concatenated keys and mixed verdicts.
- **Important symbols/configuration:** Chain `x` uses `meta pkttype + udp dport`; chain `y` uses `ip saddr + ip daddr` with accept/drop outcomes.
- **Dependencies:** `$NFT -o`.
- **Integration role:** Covers optimizer path that can represent multi-field decisions as mappings.
- **Risks:** Mixed verdict maps can be misbuilt, especially when key domains differ.
- **Study notes:** Compare output for explicit `vmap` emergence and correct verdict mapping per key.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_stmts_vmap`
- **Purpose:** Tests statement-to-vmap merging for ct state, port ranges, and countered source-IP verdicts.
- **Important symbols/configuration:** Chains `y/z/w`; includes singletons and ranges (`tcp dport 2-3 drop`) and `counter` in one chain.
- **Dependencies:** `NFT_TEST_HAVE_set_expr`; `$NFT -o`.
- **Integration role:** Ensures optimizer can fold linear rules into map/set constructs where legal.
- **Risks:** Range handling and counter-bearing rules may prevent or corrupt map conversion.
- **Study notes:** Inspect whether chains produce vmap/set-backed forms consistently per statement type.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_vmap`
- **Purpose:** Explicitly asserts optimizer output contains `vmap`.
- **Important symbols/configuration:** Two rules on `(ip saddr, ip daddr)` with different verdicts; output piped to `grep vmap`.
- **Dependencies:** `$NFT -o`; shell `grep`.
- **Integration role:** Direct smoke test for vmap rendering in optimized listing, not just semantic acceptance.
- **Risks:** Output-format changes can fail test despite correct internal optimization.
- **Study notes:** This is a presentation-sensitive regression test.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_vmap_raw`
- **Purpose:** Exercises optimizer on raw payload DNS-pattern dispatch rules that `goto` multiple NAT chains.
- **Important symbols/configuration:** `table inet x`; helper chains performing `redirect`/`dnat` + `drop`; dispatcher chain `nat_dns_acme` matches `udp length` and raw payload slices `@th,160,128 ...`.
- **Dependencies:** `NFT_TEST_HAVE_pipapo`; `$NFT -o`; raw payload matching support.
- **Integration role:** Stress case for map-like merging on low-level payload expressions with control-flow (`goto`) targets.
- **Risks:** Raw payload and length constraints are brittle; incorrect merge could redirect wrong DNS patterns.
- **Study notes:** High-value for verifying optimizer correctness under nontrivial selector encodings.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/merge_vmaps`
- **Purpose:** Tests coexistence and possible merging of multiple vmaps and stateful update statements in one chain.
- **Important symbols/configuration:** Dynamic set `s`; `update @s { ip saddr limit rate ... } accept`; two `tcp dport vmap` blocks (single ports and ranges); `goto` by `meta l4proto`.
- **Dependencies:** `$NFT -o`; dynamic set/rate-limit support.
- **Integration role:** Ensures optimizer doesn’t inappropriately merge distinct vmaps around stateful operations and goto boundaries.
- **Risks:** Reordering around `update @s` would change side effects; combining vmaps across incompatible key spaces may be unsafe.
- **Study notes:** Focus on preservation of stateful statement order and map boundaries.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/nomerge_raw_payload`
- **Purpose:** Negative test: raw payload matches should not be merged when patterns differ.
- **Important symbols/configuration:** Raw prerouting chain (`priority raw`) with two `@th` payload comparisons of different widths and comments.
- **Dependencies:** `$NFT -o`; raw table/hook support.
- **Integration role:** Prevents optimizer from over-merging packet payload signatures.
- **Risks:** Incorrect merge could broaden or narrow signature matching unexpectedly.
- **Study notes:** Comments (`"sl"`, `"pizzaseo.com"`) provide traceability for preserved separate rules.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/nomerge_vmap`
- **Purpose:** Negative test for merge-to-vmap when jump/return sequencing is semantically significant.
- **Important symbols/configuration:** Many interface-specific `jump` then `return` pairs in `VZONE_wg8`; later `jump` vs `goto` distinction for ICMP chains.
- **Dependencies:** `$NFT -c -o`; chain targets declared.
- **Integration role:** Guards control-flow-sensitive optimizer logic from collapsing rules that must remain ordered.
- **Risks:** Treating `jump` and `goto` as interchangeable or ignoring paired `return` rules would break zone dispatch behavior.
- **Study notes:** This file is primarily about control-flow correctness, not match compression.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/not_mergeable`
- **Purpose:** Confirms non-mergeability for unconditional jumps to different targets and version-specific jumps.
- **Important symbols/configuration:** `counter jump t1/t2`; `ip version 4 jump t3`; `ip version 6 jump t4`.
- **Dependencies:** `$NFT -o`.
- **Integration role:** Prevents optimizer from collapsing distinct jump destinations into ambiguous mapping.
- **Risks:** If merged, target selection logic may be lost or misrepresented.
- **Study notes:** Useful minimal case for “same prefix, different terminal target” no-merge rule.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/ruleset`
- **Purpose:** End-to-end optimization stress test with filter, forwarding, NAT, raw payload dispatch, vmaps, concatenations, redirects, masquerade, and MSS mangling.
- **Important symbols/configuration:** Large `table inet uni` with many chains/hook declarations; heavy `vmap` usage (`ct state/status`, TCP/UDP ports, ifgroup concat map), DNS raw payload selectors, NAT prerouting/output/postrouting, and mangle forward TCP option rewrite.
- **Dependencies:** `NFT_TEST_HAVE_prerouting_reject`, `NFT_TEST_HAVE_inet_nat`; `$NFT -o -c`.
- **Integration role:** Integration-level regression target for multiple optimization passes interacting in one realistic ruleset.
- **Risks:** Cross-pass interactions (merge, map conversion, dependency pruning, control-flow) can introduce subtle regressions not seen in unit-like cases.
- **Study notes:** Best reference file to study optimizer pass composition and output stability under complex policy.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/single_anon_set`
- **Purpose:** Tests simplification of anonymous single-element sets into direct comparisons, while preserving unsupported/multi-element cases.
- **Important symbols/configuration:** Writes temp nft file in `$NFT_TEST_TESTTMPDIR`; includes positive/negative examples (singletons, prefix/range, negation, multi-element sets, concatenation set, map, `ct state` multi-item).
- **Dependencies:** Writable `$NFT_TEST_TESTTMPDIR`; `$NFT -f`.
- **Integration role:** Validates parser/optimizer canonicalization of set syntax before/without changing semantics.
- **Risks:** Over-simplification could break contexts where set/map syntax is required (concat/map/stateful nuances).
- **Study notes:** Embedded comments are effectively specification notes for expected transform boundaries.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/single_anon_set_expr`
- **Purpose:** Edge test for anonymous set syntax combined with a stateful expression payload.
- **Important symbols/configuration:** Rule `meta mark { 0x0000000a counter }` in generated temp file.
- **Dependencies:** `NFT_TEST_HAVE_set_expr`; `$NFT_TEST_TESTTMPDIR`; `$NFT -f`.
- **Integration role:** Ensures anon-set simplification logic doesn’t mis-handle set expressions containing stateful statements.
- **Risks:** Treating this as plain scalar set could drop `counter` side effects.
- **Study notes:** Small but important for transform safety around expression-bearing set elements.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/skip_merge`
- **Purpose:** Verifies optimizer skips problematic merge opportunities when explicit named sets/ranges already structure policy.
- **Important symbols/configuration:** Named sets `udp_accepted`/`tcp_accepted`; chains with mixed ranges, set references (`@set`), and literals.
- **Dependencies:** `$NFT -o`; inet service type support.
- **Integration role:** Prevents optimizer from rewriting readable/intended set-based policy into less stable merged forms.
- **Risks:** Aggressive merging could alter precedence/readability or duplicate set semantics.
- **Study notes:** Good example where “possible to combine” is not equivalent to “safe/useful to combine.”

### `sources/base-system/nftables/tests/shell/testcases/optimizations/skip_non_eq`
- **Purpose:** Negative test ensuring non-equality predicates (`!=`) are not merged with equality forms.
- **Important symbols/configuration:** Two similar rules differ only by `oifname != "eth0"` vs `oifname "eth0"`.
- **Dependencies:** `$NFT -o`.
- **Integration role:** Guards compare-operator-sensitive merge logic.
- **Risks:** If merged as equivalent key classes, one branch becomes unreachable or semantics invert.
- **Study notes:** Minimal operator-sensitivity regression fixture.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/skip_unsupported`
- **Purpose:** Ensures optimizer skips unsupported merges in presence of side-effect statements and comments.
- **Important symbols/configuration:** Interval GEOIP set (unused in chain) plus rules with `meta mark set ... accept`, comment-bearing rule, and nearby similar matches.
- **Dependencies:** `$NFT -o`; interval set support.
- **Integration role:** Checks that unsupported action types (`meta mark set`) and metadata (comments) inhibit unsafe coalescing.
- **Risks:** Merging side-effectful mark-setting rules with plain accept rules changes packet marks.
- **Study notes:** Distinguish selector similarity from statement compatibility.

### `sources/base-system/nftables/tests/shell/testcases/optimizations/variables`
- **Purpose:** Tests optimization/check path with `define` variables substituted across filter and NAT tables.
- **Important symbols/configuration:** Defines for interfaces/IPs (`$wan/$lan/$vpn/$server/$addrv4_vpnnet`); forward-path ct-state rules, NAT DNAT and masquerade rules; uses `-c -o`.
- **Dependencies:** Variable expansion in nft parser; `$NFT`.
- **Integration role:** Verifies optimizer operates correctly after macro-like variable substitution and across multi-table policy.
- **Risks:** Expansion or canonicalization could hide equality opportunities or accidentally alter string/IP literal interpretation.
- **Study notes:** Useful for studying pre-optimization normalization stage (defines -> concrete values).

