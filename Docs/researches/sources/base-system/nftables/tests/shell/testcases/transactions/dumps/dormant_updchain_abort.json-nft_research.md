# Research: sources/base-system/nftables/tests/shell/testcases/transactions/dumps/dormant_updchain_abort.json-nft

Source group: `group-004251-d1f9a28bc34f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0001table_0.json-nft`
- Purpose: Expected JSON dump after creating two empty IPv4 tables.
- Symbols/config: `table ip x`, `table ip y`, `json_schema_version: 1`.
- Dependencies/integration/risk: Validates transaction export ordering and multi-table persistence; risk is mostly schema/order regressions.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0001table_0.nft`
- Purpose: Textual dump equivalent of the same state.
- Symbols/config: Empty `table ip x {}` and `table ip y {}` blocks.
- Dependencies/integration/risk: Cross-checks parser/printer parity vs JSON path.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0002table_0.json-nft`
- Purpose: Snapshot with dormant table plus base chain.
- Symbols/config: `table ip x` with `flags: ["dormant"]`; `chain y` type `nat`, hook `prerouting`, policy `accept`.
- Dependencies/integration/risk: Exercises table flags + base-chain metadata serialization; risk around dormant-flag handling.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0002table_0.nft`
- Purpose: Text form of dormant-table/base-chain state.
- Symbols/config: `flags dormant`; chain declaration with `type nat hook prerouting`.
- Dependencies/integration/risk: Verifies pretty-printer preserves hook/priority keywords.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0003table_0.json-nft`
- Purpose: Re-check of dual empty table state (same logical result as 0001).
- Symbols/config: `table ip x`, `table ip y`.
- Dependencies/integration/risk: Useful for rollback/replace scenario verification; main risk is stale object leakage.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0003table_0.nft`
- Purpose: Text counterpart of 0003 JSON.
- Symbols/config: Two empty `table ip` blocks.
- Dependencies/integration/risk: Confirms normalized textual output after transaction sequence.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0010chain_0.json-nft`
- Purpose: Dump with one regular chain inside one table.
- Symbols/config: `table ip w`; `chain y` (no base-chain attrs).
- Dependencies/integration/risk: Tests plain chain object creation and containment.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0010chain_0.nft`
- Purpose: Text dump for simple table+chain.
- Symbols/config: `table ip w { chain y {} }`.
- Dependencies/integration/risk: Checks empty chain rendering.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0011chain_0.json-nft`
- Purpose: Base filter chain snapshot.
- Symbols/config: `chain y` with `type filter`, `hook input`, `policy drop`.
- Dependencies/integration/risk: Validates base-chain hook/policy serialization semantics.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0011chain_0.nft`
- Purpose: Text version of 0011.
- Symbols/config: `type filter hook input priority filter; policy drop;`
- Dependencies/integration/risk: Ensures symbolic priority name printing (`filter`).

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0012chain_0.json-nft`
- Purpose: Base output filter chain state.
- Symbols/config: `hook output`, `policy accept`.
- Dependencies/integration/risk: Complements input-hook coverage.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0012chain_0.nft`
- Purpose: Text counterpart of 0012.
- Symbols/config: `chain y` base-chain line for output hook.
- Dependencies/integration/risk: Confirms output-hook canonical formatting.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0013chain_0.json-nft`
- Purpose: Duplicate-state checkpoint (same as 0012).
- Symbols/config: `table ip w`, `chain y` output filter accept.
- Dependencies/integration/risk: Likely used to verify idempotence across updates.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0013chain_0.nft`
- Purpose: Text duplicate of 0012/0013 state.
- Symbols/config: Same output base-chain stanza.
- Dependencies/integration/risk: Detects unintended textual delta between equivalent states.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0014chain_1.json-nft`
- Purpose: Expected empty ruleset after chain-related transaction.
- Symbols/config: Only `metainfo`.
- Dependencies/integration/risk: Negative/abort path baseline; risk if cleanup fails and leaves residual objects.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0014chain_1.nft`
- Purpose: Empty text dump for same negative state.
- Symbols/config: No nft statements.
- Dependencies/integration/risk: Confirms no surviving configuration.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0015chain_0.json-nft`
- Purpose: Another empty-post-transaction expectation.
- Symbols/config: `metainfo` only.
- Dependencies/integration/risk: Guards deletion/rollback behavior.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0015chain_0.nft`
- Purpose: Empty text output for 0015 case.
- Symbols/config: empty file.
- Dependencies/integration/risk: Detects ghost chain/table artifacts.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0020rule_0.json-nft`
- Purpose: Empty state for rule testcase.
- Symbols/config: `metainfo` only.
- Dependencies/integration/risk: Verifies failed/rolled-back rule ops leave no objects.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0020rule_0.nft`
- Purpose: Empty text counterpart.
- Symbols/config: none.
- Dependencies/integration/risk: Same rollback integrity check.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0021rule_0.json-nft`
- Purpose: Snapshot with one match+counter rule.
- Symbols/config: `ip saddr == 2.2.2.2`, `counter packets 0 bytes 0`.
- Dependencies/integration/risk: Exercises payload match expression tree and stateful counter serialization.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0021rule_0.nft`
- Purpose: Text rule form for 0021.
- Symbols/config: `ip saddr 2.2.2.2 counter packets 0 bytes 0`.
- Dependencies/integration/risk: Checks expression ordering in printer.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0022rule_1.json-nft`
- Purpose: Empty expected dump for rule testcase variant.
- Symbols/config: only `metainfo`.
- Dependencies/integration/risk: Negative path / remove path coverage.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0022rule_1.nft`
- Purpose: Empty text state.
- Symbols/config: none.
- Dependencies/integration/risk: Ensures transaction leaves clean ruleset.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0023rule_1.json-nft`
- Purpose: Another empty rule-result baseline.
- Symbols/config: only metadata.
- Dependencies/integration/risk: Duplicate guard for alternative failure/update flow.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0023rule_1.nft`
- Purpose: Empty text counterpart.
- Symbols/config: none.
- Dependencies/integration/risk: Same no-residue assertion.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0024rule_0.json-nft`
- Purpose: Multi-rule snapshot with comments.
- Symbols/config: four `accept` rules with comments `rule1..rule4`.
- Dependencies/integration/risk: Tests comment preservation and deterministic rule list output.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0024rule_0.nft`
- Purpose: Text form of commented rules.
- Symbols/config: `accept comment "ruleN"` lines.
- Dependencies/integration/risk: Confirms comment round-trip formatting.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0025rule_0.json-nft`
- Purpose: Two-action chain snapshot (`log`, then `drop`).
- Symbols/config: two rule expr nodes: `log`, `drop`.
- Dependencies/integration/risk: Validates non-terminal logging rule followed by terminal verdict.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0025rule_0.nft`
- Purpose: Text counterpart of log/drop sequence.
- Symbols/config: `log` then `drop`.
- Dependencies/integration/risk: Verifies rule order significance is maintained.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0030set_0.json-nft`
- Purpose: Table-only baseline for set tests.
- Symbols/config: single `table ip x`.
- Dependencies/integration/risk: Precondition snapshot before set creation.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0030set_0.nft`
- Purpose: Text baseline of empty table.
- Symbols/config: `table ip x {}`.
- Dependencies/integration/risk: Confirms no implicit set objects.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0031set_0.json-nft`
- Purpose: Simple set creation snapshot.
- Symbols/config: `set y`, type `ipv4_addr`.
- Dependencies/integration/risk: Core set object schema coverage.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0031set_0.nft`
- Purpose: Text set declaration.
- Symbols/config: `set y { type ipv4_addr }`.
- Dependencies/integration/risk: Checks minimal set pretty-print.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0032set_0.json-nft`
- Purpose: Same simple set pattern in table `w`.
- Symbols/config: `table w`, `set y type ipv4_addr`.
- Dependencies/integration/risk: Ensures table-name changes don’t affect serialization logic.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0032set_0.nft`
- Purpose: Text counterpart of 0032.
- Symbols/config: set block under `table ip w`.
- Dependencies/integration/risk: Normalized output consistency across table identifiers.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0033set_0.json-nft`
- Purpose: Table-only result (set absent).
- Symbols/config: `table ip x` only.
- Dependencies/integration/risk: Likely set deletion/abort verification.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0033set_0.nft`
- Purpose: Text of set-absent state.
- Symbols/config: empty table block.
- Dependencies/integration/risk: Detects undeleted set remnants.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0034set_0.json-nft`
- Purpose: Recreated simple set snapshot (same shape as 0031).
- Symbols/config: set `y` type `ipv4_addr`.
- Dependencies/integration/risk: Idempotence/update-cycle check.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0034set_0.nft`
- Purpose: Text equivalent of 0034.
- Symbols/config: basic set block.
- Dependencies/integration/risk: Ensures stable formatting after recreation.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0035set_0.json-nft`
- Purpose: Set with one literal element.
- Symbols/config: `elem: ["3.3.3.3"]`.
- Dependencies/integration/risk: Covers element serialization for scalar address members.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0035set_0.nft`
- Purpose: Text set element rendering.
- Symbols/config: `elements = { 3.3.3.3 }`.
- Dependencies/integration/risk: Checks element-list syntax output.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0036set_1.json-nft`
- Purpose: Empty-state expected output for set testcase variant.
- Symbols/config: metadata only.
- Dependencies/integration/risk: Rollback/no-op correctness.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0036set_1.nft`
- Purpose: Empty text counterpart.
- Symbols/config: none.
- Dependencies/integration/risk: Guards against leftover set/table objects.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0037set_0.json-nft`
- Purpose: Interval set without explicit elements.
- Symbols/config: `flags: ["interval"]`, type `ipv4_addr`.
- Dependencies/integration/risk: Validates interval capability declaration serialization.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0037set_0.nft`
- Purpose: Text form of interval set.
- Symbols/config: `flags interval`.
- Dependencies/integration/risk: Ensures flag emission in set blocks.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0038set_0.json-nft`
- Purpose: Interval set with CIDR element.
- Symbols/config: `elem` contains `prefix addr 192.168.4.0 len 24`.
- Dependencies/integration/risk: Exercises prefix encoding inside interval sets.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0038set_0.nft`
- Purpose: Text counterpart of 0038.
- Symbols/config: `elements = { 192.168.4.0/24 }`.
- Dependencies/integration/risk: Checks CIDR pretty-print path.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0039set_0.json-nft`
- Purpose: Duplicate of 0038 logical state.
- Symbols/config: interval set with same `/24` element.
- Dependencies/integration/risk: Regression guard for repeated updates.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0039set_0.nft`
- Purpose: Text duplicate of 0038/0039 state.
- Symbols/config: same set block.
- Dependencies/integration/risk: Ensures deterministic output across equivalent runs.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0040set_0.json-nft`
- Purpose: Integration snapshot for verdict map + vmap dispatch.
- Symbols/config: table `filter`; base chain `FORWARD`; user chain `client_to_any`; map `client_to_any` type `ipv4_addr -> verdict`; rules `goto client_to_any` and `ip saddr vmap`.
- Dependencies/integration/risk: Validates map object + control-flow integration; risk in chain/map name coupling and verdict map binding.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0040set_0.nft`
- Purpose: Text rendering of verdict-map workflow.
- Symbols/config: `map ... type ipv4_addr : verdict`; `goto`; `vmap @client_to_any`.
- Dependencies/integration/risk: Tests grammar for verdict maps in chain context.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0041nat_restore_0.json-nft`
- Purpose: Minimal NAT base-chain restore snapshot.
- Symbols/config: table `t`; chain `c` with `type nat hook postrouting policy accept`.
- Dependencies/integration/risk: Verifies NAT hook/state survives transactional restore.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0041nat_restore_0.nft`
- Purpose: Text form of minimal NAT config.
- Symbols/config: `type nat hook postrouting`.
- Dependencies/integration/risk: Confirms symbolic priority output for NAT chain.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0042_stateful_expr_0.json-nft`
- Purpose: Map with stateful expression payload type.
- Symbols/config: `map m1` with `type ipv4_addr`, `map: counter`.
- Dependencies/integration/risk: Exercises stateful map datatype serialization (`counter` as value type).

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0042_stateful_expr_0.nft`
- Purpose: Text counterpart of stateful map.
- Symbols/config: `type ipv4_addr : counter`.
- Dependencies/integration/risk: Verifies printer can emit stateful value types.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0043set_1.json-nft`
- Purpose: Empty expected state for set testcase.
- Symbols/config: metadata only.
- Dependencies/integration/risk: no-residue assertion.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0043set_1.nft`
- Purpose: Empty text dump.
- Symbols/config: none.
- Dependencies/integration/risk: ensures cleanup.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0044rule_0.json-nft`
- Purpose: Empty expected dump for rule testcase.
- Symbols/config: metadata only.
- Dependencies/integration/risk: failed-op rollback check.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0044rule_0.nft`
- Purpose: Empty text counterpart.
- Symbols/config: none.
- Dependencies/integration/risk: same rollback guarantee.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0045anon-unbind_0.json-nft`
- Purpose: Empty expected output after anonymous set/chain unbind scenario.
- Symbols/config: metadata only.
- Dependencies/integration/risk: targets refcount/unbind correctness; risk is leaked anonymous objects.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0045anon-unbind_0.nft`
- Purpose: Empty text state for anon-unbind testcase.
- Symbols/config: none.
- Dependencies/integration/risk: verifies complete teardown.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0046set_0.json-nft`
- Purpose: Table-only baseline for filter namespace.
- Symbols/config: `table ip filter`.
- Dependencies/integration/risk: precondition for subsequent map/set stress cases.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0046set_0.nft`
- Purpose: Text baseline for 0046.
- Symbols/config: empty `table ip filter`.
- Dependencies/integration/risk: ensures no implicit objects are emitted.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0047set_0.json-nft`
- Purpose: Large interval map with classid values.
- Symbols/config: `map group_10060`, `type ipv4_addr -> classid`, interval flag, multiple `10.1.26.x : 1:xxxx` elements.
- Dependencies/integration/risk: Tests bulk element serialization and traffic-control classid type handling; risk in ordering/format truncation.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0047set_0.nft`
- Purpose: Text dump of large classid map.
- Symbols/config: multiline `elements = { ip : classid, ... }`.
- Dependencies/integration/risk: Exercises formatter stability on long element blocks.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0048helpers_0.json-nft`
- Purpose: Table-only result for helper-related transaction case.
- Symbols/config: `table ip filter`.
- Dependencies/integration/risk: likely ensures helper object ops do not leave residual config.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0048helpers_0.nft`
- Purpose: Text baseline for helper testcase.
- Symbols/config: empty filter table.
- Dependencies/integration/risk: no-helper/no-rule postcondition.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0049huge_0.json-nft`
- Purpose: Very large real-world-style firewalld snapshot across `inet`, `ip`, `ip6` families.
- Symbols/config: hundreds of zone chains (`public/trusted/work`), base hooks (`raw/mangle/filter/nat`), jump/goto graph, ct-state rules, reject/drop policies, NAT zone routing.
- Dependencies/integration/risk: Stress test for parser, graph validation, transaction scaling, and JSON dump completeness; key risks are chain graph cycles/orphans, ordering nondeterminism, and performance/memory regressions.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0049huge_0.nft`
- Purpose: Textual equivalent of the huge firewalld ruleset.
- Symbols/config: dense chain hierarchy, `priority raw + 10`/`mangle + 10`/`dstnat + 10` etc., repeated zone fan-out pattern.
- Dependencies/integration/risk: Heavy printer/parser round-trip fixture; good study target for understanding firewalld-generated nft topology and jump/goto semantics.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0050rule_1.json-nft`
- Purpose: Empty expected state for rule testcase.
- Symbols/config: metadata only.
- Dependencies/integration/risk: confirms failed or removed rules leave no artifacts.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0050rule_1.nft`
- Purpose: Empty text output.
- Symbols/config: none.
- Dependencies/integration/risk: cleanup verification.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/0051map_0.nodump`
- Purpose: Marker file indicating no dump fixture is expected/used.
- Symbols/config: empty `.nodump`.
- Dependencies/integration/risk: harness-level control; risk if runner misinterprets `.nodump` and expects output files.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/30s-stress.json-nft`
- Purpose: Empty baseline after timed stress run.
- Symbols/config: metadata only.
- Dependencies/integration/risk: implies stress case should end with clean state.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/30s-stress.nft`
- Purpose: Empty text counterpart for stress case.
- Symbols/config: none.
- Dependencies/integration/risk: detects leaked objects after prolonged transaction churn.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/anon_chain_loop.json-nft`
- Purpose: Expected empty result for anonymous-chain loop scenario.
- Symbols/config: metadata only.
- Dependencies/integration/risk: validates abort/cleanup around problematic control-flow constructs.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/anon_chain_loop.nft`
- Purpose: Empty text result for anon loop case.
- Symbols/config: none.
- Dependencies/integration/risk: no-residual-chain assertion.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/atomic_replace.sh.nodump`
- Purpose: No-dump marker for shell-driven atomic replace test.
- Symbols/config: empty marker file.
- Dependencies/integration/risk: indicates verification likely via script exit/status rather than fixture diff.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/bad_expression.json-nft`
- Purpose: Empty expected dump after invalid-expression testcase.
- Symbols/config: metadata only.
- Dependencies/integration/risk: confirms parse/validation failure does not commit partial state.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/bad_expression.nft`
- Purpose: Empty text counterpart.
- Symbols/config: none.
- Dependencies/integration/risk: rollback integrity on expression errors.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/bad_rule_graphs.json-nft`
- Purpose: Fixture for intentionally complex/possibly invalid rule graph.
- Symbols/config: mixed base/non-base chains (`c*`, `n*`), verdict map `m`, jumps/gotos across filter and nat paths, tproxy/mark/masquerade expressions.
- Dependencies/integration/risk: tests graph validation and chain reference handling under nontrivial control flow; risk in accepting unsafe/unreachable or cross-context graph edges.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/bad_rule_graphs.nft`
- Purpose: Text form of bad-rule-graphs topology.
- Symbols/config: `jump c10`, `goto n2`, `tproxy`, `meta mark set`, nat postrouting chain.
- Dependencies/integration/risk: useful study sample for jump vs goto behavior and potential graph-analysis corner cases.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/basechain_add_failure.nodump`
- Purpose: Marker for base-chain add failure scenario with no fixture dump.
- Symbols/config: empty `.nodump`.
- Dependencies/integration/risk: test likely validates error path only.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/chain_update_dup.nodump`
- Purpose: Marker for duplicate chain update scenario.
- Symbols/config: empty.
- Dependencies/integration/risk: indicates assertion likely not dump-based.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/concat_range_abort.json-nft`
- Purpose: Partial-state fixture after concat/range abort path.
- Symbols/config: table `x`, chains `foo`/`bar`, one `accept` rule in `foo`.
- Dependencies/integration/risk: verifies transaction abort leaves consistent surviving subset; risk is partial corruption in set/range internals.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/concat_range_abort.nft`
- Purpose: Text counterpart of abort-survivor state.
- Symbols/config: `foo` has `accept`; `bar` empty.
- Dependencies/integration/risk: checks deterministic residual graph after failed update.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/dormant_updchain_abort.json-nft`
- Purpose: Netdev dormant-table scenario with ingress base chain.
- Symbols/config: `table netdev t` + `flags dormant`; chain `c` with `hook ingress`.
- Dependencies/integration/risk: validates interplay of dormant state and chain update/abort semantics in netdev family.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/dormant_updchain_abort.nft`
- Purpose: Text form of dormant netdev config.
- Symbols/config: `type filter hook ingress priority filter`.
- Dependencies/integration/risk: ensures dormant flag persists correctly in printed state.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/doubled-set.json-nft`
- Purpose: Concatenated-key interval set fixture.
- Symbols/config: `set s` type `ipv4_addr . ifname`; element `1.2.3.4 . "foo"`.
- Dependencies/integration/risk: stresses concat datatype encoding + interval flag handling.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/doubled-set.nft`
- Purpose: Text rendering of concatenated set.
- Symbols/config: `type ipv4_addr . ifname`; concatenated element syntax.
- Dependencies/integration/risk: good study point for composite-key grammar.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/flowtable_update_dup.nodump`
- Purpose: No-dump marker for duplicate flowtable update testcase.
- Symbols/config: empty.
- Dependencies/integration/risk: behavior likely asserted by command failure/success, not dump diff.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/handle_bad_family.json-nft`
- Purpose: Baseline table state for bad-handle-family case.
- Symbols/config: `table ip x` only.
- Dependencies/integration/risk: tests family/handle mismatch handling while preserving valid existing state.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/handle_bad_family.nft`
- Purpose: Text counterpart for handle-family testcase.
- Symbols/config: empty `table ip x`.
- Dependencies/integration/risk: ensures no accidental mutation from invalid-handle operation.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/large_pipapo.sh.nodump`
- Purpose: Marker for large pipapo-structure stress script.
- Symbols/config: empty `.nodump`.
- Dependencies/integration/risk: script-driven validation, likely performance/memory focus.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/large_rbtree.sh.nodump`
- Purpose: Marker for large rbtree-backed set/map stress script.
- Symbols/config: empty.
- Dependencies/integration/risk: indicates non-dump performance/scalability assertions.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/table_onoff.json-nft`
- Purpose: Dormant table with active base chain and rule.
- Symbols/config: `table ip t` with `flags dormant`; `chain c` input hook; rule matching `ip daddr 127.0.0.42` + counter.
- Dependencies/integration/risk: validates enable/disable-style table flag transitions while retaining rule content.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/table_onoff.nft`
- Purpose: Text form of table on/off fixture.
- Symbols/config: dormant table, input base chain, single counter rule.
- Dependencies/integration/risk: checks dormant flag + rule rendering coherence.

### `sources/base-system/nftables/tests/shell/testcases/transactions/dumps/validation_recursion.sh.nodump`
- Purpose: No-dump marker for recursion validation shell testcase.
- Symbols/config: empty marker.
- Dependencies/integration/risk: likely checks rejection of recursive references via runtime result, not snapshot diff.

