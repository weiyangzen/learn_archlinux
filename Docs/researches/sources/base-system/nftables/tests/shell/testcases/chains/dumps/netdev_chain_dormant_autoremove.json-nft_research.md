# Research: sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_dormant_autoremove.json-nft

Source group: `group-004215-c56113368d2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0001jumps_0.json-nft`
- **Purpose/role:** Expected JSON dump for a linear jump chain graph (`c1 -> ... -> c16`) in table `ip t`.
- **Key symbols/config:** `json_schema_version: 1`; 16 regular chains; 15 `jump` verdict expressions; no base chain hook/type.
- **Dependencies/integration:** Consumed by shell test harness as canonical post-operation JSON output, paired with `0001jumps_0.nft`.
- **Risks/study notes:** Deep jump graphs are sensitive to loop-depth logic; verify dump ordering and chain/rule handle normalization.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0001jumps_0.nft`
- **Purpose/role:** Textual expected ruleset for same linear jump graph.
- **Key symbols/config:** Table `ip t`; chains `c1..c16`; each chain jumps to next, final chain empty.
- **Dependencies/integration:** Paired round-trip fixture with JSON dump file.
- **Risks/study notes:** Useful baseline for non-base-chain jump semantics without hooks/policies.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0002jumps_1.json-nft`
- **Purpose/role:** Expected JSON for jump graph rooted at a base chain (`c1` as `input` hook).
- **Key symbols/config:** `c1` has `type=filter`, `hook=input`, `prio=0`, `policy=accept`; `c17` exists unreferenced; jump path ends at `c16`.
- **Dependencies/integration:** Validates base-chain + regular-chain coexistence in dumps; paired with `.nft`.
- **Risks/study notes:** Unused chain presence (`c17`) checks retention behavior; regressions may prune/alter it.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0002jumps_1.nft`
- **Purpose/role:** Text expected ruleset for prior JSON scenario.
- **Key symbols/config:** Base chain `c1` on `input`; linear jumps `c1->...->c16`; extra empty `c17`.
- **Dependencies/integration:** Parser/pretty-printer canonical form for hook/priority syntax.
- **Risks/study notes:** Good case for testing that unused chains are still dumped.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0003jump_loop_1.json-nft`
- **Purpose/role:** Expected JSON for long jump chain under `prerouting` base chain.
- **Key symbols/config:** Base chain `c1` (`hook=prerouting`, filter/accept), jumps `c1->...->c16`.
- **Dependencies/integration:** Loop-check testcase family; paired with `.nft`.
- **Risks/study notes:** Name suggests loop validation; fixture currently shows acyclic path, so harness likely tests rejected ops separately.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0003jump_loop_1.nft`
- **Purpose/role:** Text version of the same `prerouting` jump chain.
- **Key symbols/config:** `priority filter`, `policy accept`, sequential `jump` rules.
- **Dependencies/integration:** Canonical pretty-print baseline for this scenario.
- **Risks/study notes:** Compare against `0002` to isolate hook-specific behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0004busy_1.json-nft`
- **Purpose/role:** Minimal “busy chain” dump: `c1` jumps to `c2`.
- **Key symbols/config:** Two regular chains; one jump rule.
- **Dependencies/integration:** Likely used with chain-delete/busy-reference tests.
- **Risks/study notes:** Reference tracking regressions can allow invalid deletion of `c2`.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0004busy_1.nft`
- **Purpose/role:** Text counterpart of minimal busy-reference case.
- **Key symbols/config:** `jump c2` from `c1`.
- **Dependencies/integration:** Paired expected dump.
- **Risks/study notes:** Useful for studying simplest chain dependency edge.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0005busy_map_1.json-nft`
- **Purpose/role:** Busy-reference variant through verdict map (`vmap`) rather than direct jump.
- **Key symbols/config:** `tcp dport` key; inline map element `1 -> jump c2`.
- **Dependencies/integration:** Exercises dependency tracking through map-backed verdict data.
- **Risks/study notes:** Important for non-obvious references; deletion checks must follow map edges.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0005busy_map_1.nft`
- **Purpose/role:** Textual form of verdict-map jump reference.
- **Key symbols/config:** `tcp dport vmap { 1 : jump c2 }`.
- **Dependencies/integration:** Paired fixture for parser and dump canon.
- **Risks/study notes:** Map expression formatting can drift across versions.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0006masquerade_0.json-nft`
- **Purpose/role:** Valid NAT masquerade baseline.
- **Key symbols/config:** Base chain `type=nat hook=postrouting`; rule expression `{ "masquerade": null }`.
- **Dependencies/integration:** Confirms masquerade is accepted in nat/postrouting context.
- **Risks/study notes:** NAT placement validation is core; policy/hook mismatches should fail elsewhere.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0006masquerade_0.nft`
- **Purpose/role:** Text form of valid masquerade rule.
- **Key symbols/config:** `type nat hook postrouting ...; masquerade`.
- **Dependencies/integration:** Round-trip expected output.
- **Risks/study notes:** Priority rendered as `filter` token though chain type is NAT; check parser canonical mapping.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0007masquerade_1.json-nft`
- **Purpose/role:** Expected state without masquerade rule (filter/output chain only).
- **Key symbols/config:** Base chain `type=filter hook=output`, no rules.
- **Dependencies/integration:** Negative counterpart for invalid masquerade placement attempts.
- **Risks/study notes:** Harness likely attempted forbidden rule then confirms no persisted rule.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0007masquerade_1.nft`
- **Purpose/role:** Text dump for empty filter/output chain.
- **Key symbols/config:** Chain definition only.
- **Dependencies/integration:** Paired negative-case dump.
- **Risks/study notes:** Ensures rejection paths leave clean state.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0008masquerade_jump_1.json-nft`
- **Purpose/role:** Output for case with nat/output base chain plus regular chain containing masquerade.
- **Key symbols/config:** Chain `output` is nat base; chain `c1` contains `masquerade`; no explicit jump rule shown.
- **Dependencies/integration:** Tests contextual validity of masquerade in non-base chain.
- **Risks/study notes:** Potential semantic ambiguity: rule legality may depend on call path, not chain declaration alone.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0008masquerade_jump_1.nft`
- **Purpose/role:** Text counterpart for previous setup.
- **Key symbols/config:** nat `output` chain empty; regular `c1` has `masquerade`.
- **Dependencies/integration:** Parser/dumper equivalence check.
- **Risks/study notes:** Compare with `0009` (identical fixture) for duplicate coverage.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0009masquerade_jump_1.json-nft`
- **Purpose/role:** Duplicate JSON fixture of `0008`.
- **Key symbols/config:** Same table/chains/rule shape.
- **Dependencies/integration:** Likely separate test path in harness sharing same expected dump.
- **Risks/study notes:** Duplicate fixtures can diverge accidentally during edits.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0009masquerade_jump_1.nft`
- **Purpose/role:** Duplicate textual fixture of `0008`.
- **Key symbols/config:** Same nat output + `c1` masquerade.
- **Dependencies/integration:** Supports independent testcase ID with shared expected state.
- **Risks/study notes:** Keep synchronized with `0008`.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0010endless_jump_loop_1.json-nft`
- **Purpose/role:** Expected minimal state for endless-loop negative testcase.
- **Key symbols/config:** Only base chain `c` (`input`, filter, accept), no rules.
- **Dependencies/integration:** Indicates attempted loop-inducing rules were not retained.
- **Risks/study notes:** Good sentinel for “operation rejected, state unchanged.”

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0010endless_jump_loop_1.nft`
- **Purpose/role:** Text form of empty base chain after negative loop scenario.
- **Key symbols/config:** `chain c` base config only.
- **Dependencies/integration:** Paired output.
- **Risks/study notes:** Confirms cleanup after failed updates.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0011endless_jump_loop_1.json-nft`
- **Purpose/role:** Tests verdict map referencing jump target.
- **Key symbols/config:** Map `m` (`inet_service -> verdict`) element `2 -> jump c2`; `c1` uses `tcp dport vmap @m`.
- **Dependencies/integration:** Validates map object serialization and rule reference by symbolic map handle.
- **Risks/study notes:** Map/chain dependency graph must prevent unsafe deletes and loops.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0011endless_jump_loop_1.nft`
- **Purpose/role:** Text counterpart of map-driven jump case.
- **Key symbols/config:** Named `map m`; rule `tcp dport vmap @m`.
- **Dependencies/integration:** Ensures pretty-printer preserves map syntax.
- **Risks/study notes:** Key fixture for indirection-based verdict flow.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0013rename_0.json-nft`
- **Purpose/role:** Post-rename expected state with only chain `c2`.
- **Key symbols/config:** Table `ip t`; single regular chain.
- **Dependencies/integration:** Likely validates rename from old chain name to `c2`.
- **Risks/study notes:** Rename operations must update references/handles consistently.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0013rename_0.nft`
- **Purpose/role:** Text representation of single-chain post-rename state.
- **Key symbols/config:** `chain c2 {}`.
- **Dependencies/integration:** Paired expected dump.
- **Risks/study notes:** Minimal rename outcome baseline.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0014rename_0.json-nft`
- **Purpose/role:** Expected state with both `c1` and `c2` present.
- **Key symbols/config:** Two regular chains, no rules.
- **Dependencies/integration:** Likely rename/add path where both names coexist.
- **Risks/study notes:** Helps detect accidental deletion during rename-like operations.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0014rename_0.nft`
- **Purpose/role:** Text counterpart with two empty chains.
- **Key symbols/config:** `chain c1`, `chain c2`.
- **Dependencies/integration:** Pair for dump comparison.
- **Risks/study notes:** Order stability can matter in expected output diffs.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0015check_jump_loop_1.json-nft`
- **Purpose/role:** Simple jump-reference state for loop-check suite.
- **Key symbols/config:** `c1 -> c2` jump.
- **Dependencies/integration:** Used to verify safe non-loop baseline or post-check state.
- **Risks/study notes:** Distinguish from truly cyclic cases in harness scripts.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0015check_jump_loop_1.nft`
- **Purpose/role:** Text form of `c1 jump c2`.
- **Key symbols/config:** Two chains, one jump rule.
- **Dependencies/integration:** Paired expected output.
- **Risks/study notes:** Minimal dependency chain.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0016delete_handle_0.json-nft`
- **Purpose/role:** Multi-family state for delete-by-handle behavior.
- **Key symbols/config:** `ip test-ip` chains `x,z`; `ip6 test-ip6` chains `x,y`.
- **Dependencies/integration:** Verifies family/table scoping for handle-based deletion and persistence.
- **Risks/study notes:** Cross-family name collisions (`x`) should not cross-affect operations.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0016delete_handle_0.nft`
- **Purpose/role:** Text counterpart of multi-family chain set.
- **Key symbols/config:** Separate `table ip` and `table ip6`.
- **Dependencies/integration:** Dump baseline for handle-scoped tests.
- **Risks/study notes:** Good for namespace isolation checks.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0017masquerade_jump_1.json-nft`
- **Purpose/role:** Filter/input chain jumps to regular chain; no masquerade rule present.
- **Key symbols/config:** Priority `4` (`filter + 4` in text); chain `input` -> jump `c1`.
- **Dependencies/integration:** Likely negative masquerade-through-jump test ensuring only jump remains.
- **Risks/study notes:** Priority expression normalization (symbolic vs numeric) is under test.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0017masquerade_jump_1.nft`
- **Purpose/role:** Text variant of priority-offset jump case.
- **Key symbols/config:** `priority filter + 4; jump c1`.
- **Dependencies/integration:** Paired pretty-print output.
- **Risks/study notes:** Verify arithmetic priority rendering.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0018check_jump_loop_1.json-nft`
- **Purpose/role:** Input base chain `ap1` jumps to `ap2` in table `filter`.
- **Key symbols/config:** Standard filter/input base chain config plus single jump.
- **Dependencies/integration:** Another loop-check/control fixture with different names.
- **Risks/study notes:** Helps isolate name-independent behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0018check_jump_loop_1.nft`
- **Purpose/role:** Text counterpart of `ap1 -> ap2`.
- **Key symbols/config:** `policy accept; jump ap2`.
- **Dependencies/integration:** Paired expected state.
- **Risks/study notes:** Baseline for reference graph checks.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0019masquerade_jump_1.json-nft`
- **Purpose/role:** Jump indirection via inline `vmap` in filter/input chain.
- **Key symbols/config:** Key `ip saddr`; mapping `1.1.1.1 -> jump c1`; priority numeric `4`.
- **Dependencies/integration:** Tests chain reference detection through inline vmap verdict sets.
- **Risks/study notes:** IP literal formatting and map serialization can be brittle.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0019masquerade_jump_1.nft`
- **Purpose/role:** Text form of `ip saddr vmap` jump.
- **Key symbols/config:** `priority filter + 4`; inline verdict map.
- **Dependencies/integration:** Parser/dump round-trip case for vmap with verdict data.
- **Risks/study notes:** Ensures inline map syntax remains canonical.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0020depth_1.json-nft`
- **Purpose/role:** Jump-depth stress fixture.
- **Key symbols/config:** Base chain `input`; many regular chains `a0..a19`; two separate jump ladders (`a0->a10`, `a11->a19`), some chains intentionally empty.
- **Dependencies/integration:** Used to validate max-depth enforcement and non-linear graph handling.
- **Risks/study notes:** Large graph/order-sensitive fixture; easy to regress by pruning or reordering chains.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0020depth_1.nft`
- **Purpose/role:** Text representation of depth stress graph.
- **Key symbols/config:** `input` jumps to `a1`; chain series split into connected and disconnected segments.
- **Dependencies/integration:** Pretty-print baseline for deep-chain graph.
- **Risks/study notes:** Useful to inspect reachable vs unreachable chain subsets.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0021prio_0.json-nft`
- **Purpose/role:** Exhaustive numeric priority expansion matrix across families/hook types.
- **Key symbols/config:** Massive chain set over `ip`, `ip6`, `inet`, `arp`, `netdev`, `bridge`; priorities around `raw/mangle/filter/security/dstnat/srcnat/out` anchors with `-11/-10/base/+10/+11` patterns.
- **Dependencies/integration:** Validates parser normalization from symbolic priorities to numeric JSON `prio`.
- **Risks/study notes:** High-maintenance golden file; kernel/grammar priority constant changes can cause broad diffs.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0021prio_0.nft`
- **Purpose/role:** Symbolic-priority source fixture matching the giant JSON matrix.
- **Key symbols/config:** Uses expressions like `priority raw - 10`, `priority srcnat + 10`, `device "lo"` for netdev hooks.
- **Dependencies/integration:** Canonical source for priority expression parsing across families and hooks.
- **Risks/study notes:** Critical for coverage breadth; duplication across families can hide copy/paste mistakes.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0022prio_dummy_1.json-nft`
- **Purpose/role:** Minimal table-only expected output for priority-dummy negative/neutral case.
- **Key symbols/config:** Single `table ip x`, no chains.
- **Dependencies/integration:** Verifies no chain creation side effects.
- **Risks/study notes:** Sentinel for “no-op outcome.”

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0022prio_dummy_1.nft`
- **Purpose/role:** Empty table text counterpart.
- **Key symbols/config:** `table ip x {}`.
- **Dependencies/integration:** Paired no-op fixture.
- **Risks/study notes:** Keeps parser behavior stable for empty blocks.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0023prio_inet_srcnat_1.json-nft`
- **Purpose/role:** Multi-family table-only state for inet/srcnat priority case.
- **Key symbols/config:** `ip x`, `ip6 x`, `inet x`; no chains.
- **Dependencies/integration:** Likely negative test where chain creation with specific priority was rejected.
- **Risks/study notes:** Ensures failure paths do not leak partial chain objects.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0023prio_inet_srcnat_1.nft`
- **Purpose/role:** Text counterpart with only empty tables.
- **Key symbols/config:** Three table declarations.
- **Dependencies/integration:** Paired expected output.
- **Risks/study notes:** Useful for family-scoped no-op validation.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0024prio_inet_dstnat_1.json-nft`
- **Purpose/role:** Same pattern as `0023`, likely for dstnat anchor.
- **Key symbols/config:** Empty `ip/ip6/inet` tables.
- **Dependencies/integration:** Confirms rejection/no-op for this priority scenario.
- **Risks/study notes:** Similar fixture; ensure scenario distinction remains in driver script.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0024prio_inet_dstnat_1.nft`
- **Purpose/role:** Text no-op tables for dstnat variant.
- **Key symbols/config:** Three empty tables.
- **Dependencies/integration:** Paired fixture.
- **Risks/study notes:** Duplicate structure may mask accidental cross-file swaps.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0025prio_arp_1.json-nft`
- **Purpose/role:** ARP family table-only expected state.
- **Key symbols/config:** `table arp x`.
- **Dependencies/integration:** Priority-related negative/control case for ARP.
- **Risks/study notes:** Confirms unsupported/invalid setup leaves only table.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0025prio_arp_1.nft`
- **Purpose/role:** Text counterpart for empty ARP table.
- **Key symbols/config:** `table arp x {}`.
- **Dependencies/integration:** Paired no-chain dump.
- **Risks/study notes:** Baseline for ARP family handling.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0026prio_netdev_1.json-nft`
- **Purpose/role:** netdev table-only expected result.
- **Key symbols/config:** `table netdev x`.
- **Dependencies/integration:** Control/negative case for netdev priority/hook constraints.
- **Risks/study notes:** Netdev chain creation needs device; absence here is meaningful.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0026prio_netdev_1.nft`
- **Purpose/role:** Text empty netdev table.
- **Key symbols/config:** No chains.
- **Dependencies/integration:** Paired fixture.
- **Risks/study notes:** Confirms no implicit device-bound chains.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0027prio_bridge_dstnat_1.json-nft`
- **Purpose/role:** Bridge table-only no-op for dstnat priority test.
- **Key symbols/config:** `table bridge x`.
- **Dependencies/integration:** Negative/control in bridge priority family.
- **Risks/study notes:** Bridge priority domains differ from inet/ip; this checks safe rejection/no-op.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0027prio_bridge_dstnat_1.nft`
- **Purpose/role:** Text empty bridge table.
- **Key symbols/config:** No chains.
- **Dependencies/integration:** Paired output.
- **Risks/study notes:** Keep aligned with driver testcase intent.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0028prio_bridge_out_1.json-nft`
- **Purpose/role:** Bridge table-only output for `out` priority scenario.
- **Key symbols/config:** `table bridge x`.
- **Dependencies/integration:** No-op/negative expected state.
- **Risks/study notes:** Distinct from dstnat/srcnat anchors but same resulting state.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0028prio_bridge_out_1.nft`
- **Purpose/role:** Text counterpart: empty bridge table.
- **Key symbols/config:** None beyond table declaration.
- **Dependencies/integration:** Paired fixture.
- **Risks/study notes:** Structural duplicates rely on filename semantics.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0029prio_bridge_srcnat_1.json-nft`
- **Purpose/role:** Bridge table-only output for srcnat priority scenario.
- **Key symbols/config:** `table bridge x`.
- **Dependencies/integration:** Another no-op outcome fixture.
- **Risks/study notes:** Confirms invalid/unsupported chain specs do not persist.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0029prio_bridge_srcnat_1.nft`
- **Purpose/role:** Text empty bridge table for srcnat variant.
- **Key symbols/config:** No chains.
- **Dependencies/integration:** Paired state.
- **Risks/study notes:** Easy to overlook because content matches nearby files.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0030create_0.json-nft`
- **Purpose/role:** Simple create-chain success state.
- **Key symbols/config:** `table ip x`, `chain y`.
- **Dependencies/integration:** Baseline for chain creation path and dump stability.
- **Risks/study notes:** Minimal fixture for create/destroy lifecycle comparisons.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0030create_0.nft`
- **Purpose/role:** Text counterpart of created chain.
- **Key symbols/config:** Empty chain body.
- **Dependencies/integration:** Paired create-case output.
- **Risks/study notes:** Useful control for later mutation tests.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0031priority_variable_0.json-nft`
- **Purpose/role:** Variable/keyword priority baseline resolved to numeric `0`.
- **Key symbols/config:** `inet global`, chain `prerouting` with `prio=0`, `policy=accept`.
- **Dependencies/integration:** Tests symbolic `priority filter` mapping.
- **Risks/study notes:** Confirms deterministic numeric conversion in JSON dump.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0031priority_variable_0.nft`
- **Purpose/role:** Text source using symbolic priority token.
- **Key symbols/config:** `priority filter`.
- **Dependencies/integration:** Paired with JSON numeric expansion.
- **Risks/study notes:** Reference example for priority variable semantics.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0032priority_variable_0.json-nft`
- **Purpose/role:** Multi-chain priority variable/arithmetic conversion case.
- **Key symbols/config:** `prerouting prio=10` (`filter+10`), `forward` on `prerouting` hook with `prio=-100` (`dstnat`), `postrouting prio=-10` (`filter-10`).
- **Dependencies/integration:** Validates multiple symbolic anchors and offsets in one table.
- **Risks/study notes:** Hook/priority anchor pairing can be subtle; this fixture checks parser normalization rigor.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0032priority_variable_0.nft`
- **Purpose/role:** Text counterpart using `filter + 10`, `dstnat`, `filter - 10`.
- **Key symbols/config:** Three base chains in one table with different hooks.
- **Dependencies/integration:** Input for numeric-priority JSON expectations.
- **Risks/study notes:** `forward` chain name with `prerouting` hook is intentional test data; avoid “fixing” by assumption.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0033priority_variable_1.json-nft`
- **Purpose/role:** Metainfo-only expected output (no tables/chains).
- **Key symbols/config:** Only schema/version block.
- **Dependencies/integration:** Negative test or no-op for priority variable processing.
- **Risks/study notes:** Confirms complete rollback/empty ruleset after rejected input.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0033priority_variable_1.nft`
- **Purpose/role:** Empty textual dump.
- **Key symbols/config:** No content.
- **Dependencies/integration:** Matches metainfo-only JSON state.
- **Risks/study notes:** Empty fixtures can hide accidental whitespace-sensitive harness issues.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0034priority_variable_1.json-nft`
- **Purpose/role:** Same metainfo-only pattern as `0033`.
- **Key symbols/config:** No state objects.
- **Dependencies/integration:** Separate negative path sharing expected empty state.
- **Risks/study notes:** Duplicated empties rely on testcase ID for semantics.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0034priority_variable_1.nft`
- **Purpose/role:** Empty text dump for `0034`.
- **Key symbols/config:** None.
- **Dependencies/integration:** Paired no-state file.
- **Risks/study notes:** Keep consistent with harness handling of blank outputs.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0035policy_variable_0.json-nft`
- **Purpose/role:** Policy-variable baseline with `accept`.
- **Key symbols/config:** `inet global` + `prerouting` base chain, `policy=accept`.
- **Dependencies/integration:** Tests policy keyword parsing and serialization.
- **Risks/study notes:** Companion to `0036` (`drop`) for policy toggle coverage.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0035policy_variable_0.nft`
- **Purpose/role:** Text using `policy accept`.
- **Key symbols/config:** `priority filter`.
- **Dependencies/integration:** Paired expected source/dump.
- **Risks/study notes:** Baseline policy case.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0036policy_variable_0.json-nft`
- **Purpose/role:** Policy-variable case with `drop`.
- **Key symbols/config:** Same as `0035` except `policy=drop`.
- **Dependencies/integration:** Validates non-default policy serialization.
- **Risks/study notes:** Important for behavior-impactful defaults.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0036policy_variable_0.nft`
- **Purpose/role:** Text counterpart with `policy drop`.
- **Key symbols/config:** Base chain unchanged otherwise.
- **Dependencies/integration:** Paired output for policy parsing.
- **Risks/study notes:** Diff against `0035` should be single-token policy change.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0037policy_variable_1.json-nft`
- **Purpose/role:** Metainfo-only no-state output for policy variable negative/no-op path.
- **Key symbols/config:** Schema block only.
- **Dependencies/integration:** Checks failure/no-op leaves empty ruleset.
- **Risks/study notes:** Distinguish from valid policy cases (`0035/0036`).

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0037policy_variable_1.nft`
- **Purpose/role:** Empty textual expected dump.
- **Key symbols/config:** No ruleset.
- **Dependencies/integration:** Pairs with metainfo-only JSON.
- **Risks/study notes:** Harness must treat blank as valid expected output.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0038policy_variable_1.json-nft`
- **Purpose/role:** Another metainfo-only empty-state policy-variable case.
- **Key symbols/config:** No table/chain objects.
- **Dependencies/integration:** Separate test scenario with same terminal state.
- **Risks/study notes:** Duplicate empty outputs can reduce debuggability unless testcase names are clear.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0038policy_variable_1.nft`
- **Purpose/role:** Empty text dump for `0038`.
- **Key symbols/config:** None.
- **Dependencies/integration:** Paired with JSON empty state.
- **Risks/study notes:** Same blank-output caveats as `0037`.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0039negative_priority_0.json-nft`
- **Purpose/role:** Explicit negative numeric priority test.
- **Key symbols/config:** `input` base chain with `prio=-30`, `policy=accept`.
- **Dependencies/integration:** Verifies direct numeric priority parsing (not symbolic).
- **Risks/study notes:** Guards against sign parsing/regression.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0039negative_priority_0.nft`
- **Purpose/role:** Text counterpart with literal `priority -30`.
- **Key symbols/config:** Minimal `ip t` base chain.
- **Dependencies/integration:** Paired round-trip fixture.
- **Risks/study notes:** Good targeted case for numeric tokenization.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0041chain_binding_0.nft`
- **Purpose/role:** Complex chain-binding syntax fixture with anonymous jump blocks.
- **Key symbols/config:** Base chain `y`; rule blocks `jump { ... accept }`; protocol matches (`tcp/udp`, `ipv6-icmp`), mixed `ip`/`ip6` selectors, counters.
- **Dependencies/integration:** Exercises parser/AST for inline bound chain-like verdict blocks.
- **Risks/study notes:** High syntax complexity; subtle parser regressions likely around scoped statements and mixed-family expressions.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0042chain_variable_0.json-nft`
- **Purpose/role:** Netdev chain variable/device-binding coverage across multiple tables.
- **Key symbols/config:** `dev` as scalar (`"lo"`) and array (`["d23456789012345","lo"]`); ingress and egress hooks; `prio=-500`.
- **Dependencies/integration:** Validates single-device vs multi-device serialization in netdev base chains.
- **Risks/study notes:** Device-list ordering and representation (scalar vs list) are compatibility-sensitive.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0042chain_variable_0.nft`
- **Purpose/role:** Text counterpart using `device` and `devices = { ... }`.
- **Key symbols/config:** Three netdev tables; two ingress chains plus one egress chain.
- **Dependencies/integration:** Parser/dumper test for variable-style device selectors.
- **Risks/study notes:** Long device name tests identifier length/quoting behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0043chain_ingress_0.json-nft`
- **Purpose/role:** inet family ingress-chain support fixture.
- **Key symbols/config:** Table `inet filter`; base chains `ingress` (with `dev=lo`), `input`, `forward`, all `prio=0`.
- **Dependencies/integration:** Confirms ingress hook serialization in inet family alongside classic hooks.
- **Risks/study notes:** Ingress support is newer/feature-gated on some platforms.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0043chain_ingress_0.nft`
- **Purpose/role:** Text counterpart with symbolic `priority filter`.
- **Key symbols/config:** `device "lo"` only on ingress chain.
- **Dependencies/integration:** Paired ruleset for hook-specific syntax.
- **Risks/study notes:** Device field should not appear on non-ingress hooks.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0044chain_destroy_0.json-nft`
- **Purpose/role:** Post-destroy state containing only table `ip t`.
- **Key symbols/config:** No chains remain.
- **Dependencies/integration:** Validates chain deletion lifecycle.
- **Risks/study notes:** Ensures destroy operation doesn’t remove table unexpectedly.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/0044chain_destroy_0.nft`
- **Purpose/role:** Text empty table after chain removal.
- **Key symbols/config:** `table ip t {}`.
- **Dependencies/integration:** Paired expected dump.
- **Risks/study notes:** Simple endpoint state for create/destroy flows.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/jump_to_base_chain.nodump`
- **Purpose/role:** Marker file indicating no dump comparison for this testcase.
- **Key symbols/config:** Empty file, `.nodump` convention.
- **Dependencies/integration:** Test harness dependency: likely skip expected-state dump check.
- **Risks/study notes:** Semantics are harness-defined; ensure `.nodump` handling is explicit/documented.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_0.json-nft`
- **Purpose/role:** netdev table-only baseline.
- **Key symbols/config:** `table netdev x`.
- **Dependencies/integration:** Control case for netdev chain tests.
- **Risks/study notes:** Confirms no implicit chains when only table exists.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_0.nft`
- **Purpose/role:** Text empty netdev table.
- **Key symbols/config:** No chain blocks.
- **Dependencies/integration:** Paired no-op baseline.
- **Risks/study notes:** Useful start/end state in netdev lifecycle tests.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_autoremove.json-nft`
- **Purpose/role:** Fully empty expected state (metainfo only) for autoremove scenario.
- **Key symbols/config:** No tables/chains.
- **Dependencies/integration:** Suggests table/chain should disappear automatically after trigger condition.
- **Risks/study notes:** Autoremove behavior can be timing/environment sensitive.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_autoremove.nft`
- **Purpose/role:** Empty textual dump counterpart.
- **Key symbols/config:** No content.
- **Dependencies/integration:** Paired with metainfo-only JSON.
- **Risks/study notes:** Distinguish from `.nodump` cases: this still has a concrete expected empty state.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_dev_addremove.nodump`
- **Purpose/role:** No-dump marker for device add/remove scenario.
- **Key symbols/config:** Empty `.nodump` file.
- **Dependencies/integration:** Harness likely validates command exit/events rather than final dump.
- **Risks/study notes:** Device hotplug tests are non-deterministic across environments.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_dev_gone.nodump`
- **Purpose/role:** No-dump marker for device disappearance case.
- **Key symbols/config:** Empty marker.
- **Dependencies/integration:** Indicates state may be dynamic or checked differently.
- **Risks/study notes:** Netdevice lifecycle race conditions likely central risk.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_dormant_autoremove.json-nft`
- **Purpose/role:** Expected state with dormant netdev table and ingress chain.
- **Key symbols/config:** Table flag `dormant`; chain `ingress` on `dummy1`, `policy=drop`.
- **Dependencies/integration:** Covers interaction between dormant flag and autoremove-related logic.
- **Risks/study notes:** Behavior may depend on dummy interface existence/setup in test env.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_dormant_autoremove.nft`
- **Purpose/role:** Text counterpart including `flags dormant`.
- **Key symbols/config:** `type filter hook ingress device "dummy1" priority filter; policy drop`.
- **Dependencies/integration:** Paired fixture for dormant-table serialization.
- **Risks/study notes:** Table flags are easy to miss in dump diffs.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_multidev_gone.nodump`
- **Purpose/role:** No-dump marker for multi-device disappearance scenario.
- **Key symbols/config:** Empty `.nodump`.
- **Dependencies/integration:** Harness must execute scenario-specific assertions outside dump compare.
- **Risks/study notes:** Multi-device state transitions can be highly environment-specific.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_name_based_hook_0.json-nft`
- **Purpose/role:** Name-pattern-based netdev hook binding expected state.
- **Key symbols/config:** `dev` array includes wildcard-like `"foo*"` plus `"lo"`; ingress base chain.
- **Dependencies/integration:** Tests serialization of name-based device selectors.
- **Risks/study notes:** Pattern semantics may vary; dump should preserve literal selector strings.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_chain_name_based_hook_0.nft`
- **Purpose/role:** Text counterpart using `devices = { "foo*", "lo" }`.
- **Key symbols/config:** netdev table `t`, chain `c`, ingress/filter/accept.
- **Dependencies/integration:** Parser/dumper check for multi-device selector syntax.
- **Risks/study notes:** Order of device set elements should stay deterministic in expected output.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_move_device.nodump`
- **Purpose/role:** No-dump marker for device move scenario.
- **Key symbols/config:** Empty marker file.
- **Dependencies/integration:** Suggests behavioral checks are event-driven rather than static dump-based.
- **Risks/study notes:** Namespace/device move tests often have race timing issues.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_multidev_netns_gone.nodump`
- **Purpose/role:** No-dump marker for multi-device + netns disappearance case.
- **Key symbols/config:** Empty `.nodump`.
- **Dependencies/integration:** Harness special-case handling required.
- **Risks/study notes:** Netns teardown effects can differ across kernels/test runners.

### `sources/base-system/nftables/tests/shell/testcases/chains/dumps/netdev_netns_gone.nodump`
- **Purpose/role:** No-dump marker for netns-gone scenario.
- **Key symbols/config:** Empty marker.
- **Dependencies/integration:** Indicates non-deterministic or externally validated outcome.
- **Risks/study notes:** Strong dependency on environment/network namespace lifecycle behavior.

