# Research: sources/base-system/nftables/tests/shell/testcases/transactions/validation_recursion.sh

Source group: `group-004250-5ec7874f951d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0001table_0`
- **Purpose:** Validates transactional table lifecycle where a table is added, deleted, then re-added in one batch, plus adding a second table.
- **Important symbols/config:** `RULESET` with `add/delete/add table x` and `add table y`; `$NFT -f -` stdin batch mode.
- **Dependencies/integration:** Depends on test harness providing `$NFT`; exercises nf_tables transaction ordering and object re-creation.
- **Risks/study notes:** Catches stale-object handling bugs in commit logic; script uses `set -e` plus redundant `$?` check pattern seen across suite.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0002table_0`
- **Purpose:** Tests replacing a regular table with a dormant table definition in the same transaction after chain creation.
- **Important symbols/config:** `add chain x y { type nat hook prerouting ... }` then `add table x { flags dormant; }`.
- **Dependencies/integration:** Requires NAT chain semantics and table flag update path; uses parser+kernel transaction commit path.
- **Risks/study notes:** Validates table update semantics across mixed object ops; potential abort-path leaks around chain/table redefinition.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0003table_0`
- **Purpose:** Verifies `flush ruleset` empties kernel state and that failed multi-op batches rollback atomically.
- **Important symbols/config:** Compares `$NFT list ruleset` against expected empty and later against exact textual `RULESET`; failing batch `RULESETFAIL` intentionally references nonexistent `testtable`.
- **Dependencies/integration:** Uses `$DIFF`, `$NFT list ruleset`, and nft text-output stability.
- **Risks/study notes:** Strong atomicity regression guard; sensitive to output canonicalization differences across nft versions.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0010chain_0`
- **Purpose:** Exercises chain creation, full ruleset flush, then fresh table/chain creation in same batch.
- **Important symbols/config:** `add chain x y`, `flush ruleset`, then `add table w`, `add chain w y`.
- **Dependencies/integration:** Tests chain object lifecycle within a single transaction sequence.
- **Risks/study notes:** Guards against stale chain references after flush in same batched script.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0011chain_0`
- **Purpose:** Validates chain delete+recreate with base-chain attributes split across multiple commands.
- **Important symbols/config:** `add chain x y`, `delete chain x y`, re-add with hook/type, then policy assignment.
- **Dependencies/integration:** Depends on chain update semantics and deferred transaction resolution.
- **Risks/study notes:** Finds ordering bugs when regular/base-chain properties are applied incrementally.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0012chain_0`
- **Purpose:** Repeats chain lifecycle across two `flush ruleset` boundaries in one batch.
- **Important symbols/config:** create x/y, flush, recreate x/y as base chain, flush, create w/y output hook chain.
- **Dependencies/integration:** Exercises flush semantics interleaved with base-chain creation.
- **Risks/study notes:** Good stress for transaction graph reset between sub-sequences.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0013chain_0`
- **Purpose:** Adds explicit chain+table deletion before rebuild to test full teardown/recreate flow.
- **Important symbols/config:** `delete chain x y`, `delete table x`, then rebuild and later flush+new table/chain.
- **Dependencies/integration:** Tests dependency teardown ordering table↔chain.
- **Risks/study notes:** Targets use-after-free / dangling references during same-transaction object churn.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0014chain_1`
- **Purpose:** Negative test: double deletion of same chain must fail.
- **Important symbols/config:** second `delete chain x y`; success path is command failure (`|| exit 0`).
- **Dependencies/integration:** Kernel must return an error on duplicate delete.
- **Risks/study notes:** Prevents silent idempotent delete semantics that would hide logical bugs.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0015chain_0`
- **Purpose:** Validates chain removal with intra-table jump dependency cleanup.
- **Important symbols/config:** `add rule x z jump y`, then `delete rule ... handle 3`, delete chains, delete table.
- **Dependencies/integration:** Relies on stable handle numbering in this deterministic setup.
- **Risks/study notes:** Handle-based delete can be brittle if rule ordering changes; checks dependency enforcement before chain drop.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0020rule_0`
- **Purpose:** Ensures rule insertion then `flush ruleset` in one batch commits cleanly.
- **Important symbols/config:** simple IPv4 match rule with `counter`.
- **Dependencies/integration:** Rule parser + flush transaction path.
- **Risks/study notes:** Basic smoke for rule object creation and global flush ordering.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0021rule_0`
- **Purpose:** Verifies rule creation before and after `flush ruleset` in one transaction script.
- **Important symbols/config:** first rule `1.1.1.1`, post-flush rule `2.2.2.2`.
- **Dependencies/integration:** Transaction replay correctness across flush boundary.
- **Risks/study notes:** Detects stale state carryover between pre/post-flush operations.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0022rule_1`
- **Purpose:** Negative test: adding jump to chain deleted earlier in batch must fail (`ENOENT` expectation comment).
- **Important symbols/config:** `delete chain x y` then `add rule x y jump y`.
- **Dependencies/integration:** Dependency validation in same transaction.
- **Risks/study notes:** Prevents use of logically removed chains during commit.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0023rule_1`
- **Purpose:** Negative test for direct jump loop in a base chain (`ELOOP` expected).
- **Important symbols/config:** base chain `y` jumps to itself.
- **Dependencies/integration:** Jump graph validation.
- **Risks/study notes:** Ensures loop detection on rule graph, not only object existence.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0024rule_0`
- **Purpose:** Tests intra-transaction rule references/positions (`index`, `insert`) and replay consistency.
- **Important symbols/config:** feature gate comment `NFT_TEST_HAVE_position_id`; executes same ruleset twice and interactive mode once.
- **Dependencies/integration:** Requires positional rule-id support and consistent index handling.
- **Risks/study notes:** Good detector for index resolution regressions when multiple inserts target moving positions.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0025rule_0`
- **Purpose:** Ensures stored `replace/delete/add index` operations apply correctly after initial table load.
- **Important symbols/config:** first heredoc builds chain with `accept` and `log`; second heredoc `replace handle 2`, `delete handle 3`, `add index 0 drop`.
- **Dependencies/integration:** Handle tracking and queued transaction operation application.
- **Risks/study notes:** Validates sequencing of mixed mutating ops in one commit pass.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0030set_0`
- **Purpose:** Set lifecycle with global flush and table re-add.
- **Important symbols/config:** `add set ... { type ipv4_addr; }`, `flush ruleset`, `add table x`.
- **Dependencies/integration:** Set destruction during flush.
- **Risks/study notes:** Detects leaked set bindings after ruleset reset.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0031set_0`
- **Purpose:** Delete and recreate same set in one transaction.
- **Important symbols/config:** repeated `add/delete/add set x y`.
- **Dependencies/integration:** Set object reallocation path.
- **Risks/study notes:** Guards against stale set identity collisions.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0032set_0`
- **Purpose:** Set operations split across flush boundary and table change.
- **Important symbols/config:** set in table `x`, flush, then set in table `w`.
- **Dependencies/integration:** Cross-table set lifecycle after flush.
- **Risks/study notes:** Checks namespace cleanup and rebind behavior.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0033set_0`
- **Purpose:** Simple set add then delete in one batch.
- **Important symbols/config:** minimal `add set` + `delete set`.
- **Dependencies/integration:** Basic set CRUD transactional semantics.
- **Risks/study notes:** Smoke for delete path and refcount cleanup.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0034set_0`
- **Purpose:** Element add then delete in same set.
- **Important symbols/config:** element `1.1.1.1`.
- **Dependencies/integration:** Element transaction handling for non-interval set.
- **Risks/study notes:** Validates element tombstone/lookup behavior within one commit.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0035set_0`
- **Purpose:** Multi-element add/delete/add sequence in one transaction.
- **Important symbols/config:** add `{1.1.1.1,2.2.2.2}`, delete both, add `3.3.3.3`.
- **Dependencies/integration:** Set backend update ordering.
- **Risks/study notes:** Catches incorrect intermediate-state assumptions in batch evaluation.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0036set_1`
- **Purpose:** Negative test for double deletion of same element (`ENOENT` expected).
- **Important symbols/config:** duplicate `delete element ... 1.1.1.1`.
- **Dependencies/integration:** Element existence validation.
- **Risks/study notes:** Ensures strict semantics for repeated deletes.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0037set_0`
- **Purpose:** Interval set element add/delete roundtrip.
- **Important symbols/config:** set flags `interval`; element CIDR `1.1.1.0/24`.
- **Dependencies/integration:** Interval/rbtree-like backend behavior.
- **Risks/study notes:** Regression check for interval range normalization and delete lookup.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0038set_0`
- **Purpose:** Interval set with two CIDRs deleted then another inserted.
- **Important symbols/config:** delete `192.168.0.0/24`, `192.168.2.0/24`, then add `192.168.4.0/24`.
- **Dependencies/integration:** Multi-range interval updates.
- **Risks/study notes:** Tests fragmentation/merge handling after removals.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0039set_0`
- **Purpose:** Duplicate of `0038set_0` scenario (same content).
- **Important symbols/config:** identical rule sequence and interval set flags.
- **Dependencies/integration:** Likely historical duplicate to pin prior bug reproduction path.
- **Risks/study notes:** Worth checking whether expected dump/output differs externally despite identical source.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0040set_0`
- **Purpose:** Verifies verdict map + chain references serialize/deserialze correctly and permit safe element/chain deletion ordering.
- **Important symbols/config:** map `client_to_any` (`ipv4_addr : verdict`) with `goto CIn_1`; compares `list ruleset` exact text; then deletes element and chain.
- **Dependencies/integration:** Depends on stable textual dump and verdict-map dependency tracking.
- **Risks/study notes:** Strong integration test for map-bound chain refs and cleanup correctness.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0041nat_restore_0`
- **Purpose:** Regression around NAT base chain recreation after `flush ruleset`.
- **Important symbols/config:** table `ip t`, chain `type nat hook postrouting`.
- **Dependencies/integration:** NAT hook registration/unregistration paths.
- **Risks/study notes:** Detects failures in restoring NAT hooks after global flush.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0042_stateful_expr_0`
- **Purpose:** Checks map elements referencing stateful object (`counter`) with duplicate add/delete operations.
- **Important symbols/config:** `add counter ... c1`, map `m1` value type `counter`, duplicate add of key `1`, delete element and counter.
- **Dependencies/integration:** Stateful expression binding and dedup/replace semantics.
- **Risks/study notes:** Targets refcount and double-binding correctness for stateful objects.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0043set_1`
- **Purpose:** Negative test: operations after table deletion in same batch must fail (`ENOENT` expected).
- **Important symbols/config:** create table/set/chain/rule, `delete table`, then `add element` into removed set.
- **Dependencies/integration:** Object lifetime invalidation across later transaction statements.
- **Risks/study notes:** Prevents resurrecting deleted-object handles.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0044rule_0`
- **Purpose:** Rule add, then handle-based delete + flush in second transaction.
- **Important symbols/config:** delete `handle 2` in chain `ip test tc`.
- **Dependencies/integration:** Rule handle stability and delete-before-flush sequencing.
- **Risks/study notes:** Guards against stale handle cache and flush interaction regressions.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0045anon-unbind_0`
- **Purpose:** Parser/check-only test for anonymous set in inline UDP dport match with comment.
- **Important symbols/config:** `nft -c` only; chain `antileak` rule `udp dport {137,138} drop`.
- **Dependencies/integration:** Anonymous-set bind/unbind validation without commit.
- **Risks/study notes:** Useful for catching validation-time errors distinct from runtime apply path.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0046set_0`
- **Purpose:** Classid map used by `meta priority set ... map` rule, then explicit teardown.
- **Important symbols/config:** map `group_7933` type `ipv4_addr : classid` with `interval`; delete element, flush chain, delete chain/map.
- **Dependencies/integration:** Map lookup in rule expression and cleanup ordering.
- **Risks/study notes:** Checks unbinding from referencing rule before map deletion.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0047set_0`
- **Purpose:** Loads many classid map elements, then deletes selected entries.
- **Important symbols/config:** map `group_10060`; multiple `/32` key-value inserts.
- **Dependencies/integration:** Bulk element insertion/deletion path on interval map.
- **Risks/study notes:** Good for stress on map backend consistency with partial removals.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0048helpers_0`
- **Purpose:** Conntrack helper add/use/remove lifecycle test.
- **Important symbols/config:** `ct helper ftp` definition and rule `ct helper set "ftp"`; later flush/delete helper.
- **Dependencies/integration:** Requires conntrack helper support and helper object binding.
- **Risks/study notes:** Exposes cleanup issues when helper is referenced by rules.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0049huge_0`
- **Purpose:** Large transaction stress test for buffer limits, JSON mode, and realistic firewalld-sized payload.
- **Important symbols/config:** `RULE_COUNT` default 3000 (500 with socket-limit flag), env gates `NFT_TEST_HAS_SOCKET_LIMITS`, `NFT_TEST_HAVE_json`, `NFT_TEST_HAVE_inet_nat`; validates handle counts in plain and JSON output.
- **Dependencies/integration:** Heavy dependency on nft JSON parser/emitter, kernel netlink transaction buffering, NAT/inet features.
- **Risks/study notes:** High-value robustness test; may skip partially via exit `77`, and behavior is sensitive to system socket memory tunables.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0050rule_1`
- **Purpose:** Negative test for flowtable definition with nonexistent devices under non-ifname-based hooks.
- **Important symbols/config:** skips when `NFT_TEST_HAVE_ifname_based_hooks=y`; flowtable devices `{ eno1, eno0, x }`.
- **Dependencies/integration:** Flowtable ingress device validation path.
- **Risks/study notes:** Confirms expected failure mode in kernels lacking interface-name-based hook behavior.

## `sources/base-system/nftables/tests/shell/testcases/transactions/0051map_0`
- **Purpose:** Broad dependency-tracking test for implicit vmaps, explicit maps, map-in-anon-chain contexts, and error paths.
- **Important symbols/config:** uses temp netns (`ip netns`), multiple `RULESET` phases with `-c` check and real apply, explicit flush/delete sequences.
- **Dependencies/integration:** Requires `ip` namespace tooling, verdict map semantics, parser/check mode parity with runtime mode.
- **Risks/study notes:** Integration-heavy and order-sensitive; strong signal for map-chain dependency bugs and namespace-specific behavior mismatches.

## `sources/base-system/nftables/tests/shell/testcases/transactions/30s-stress`
- **Purpose:** Long-running randomized concurrency/fault-injection stress for transaction engine.
- **Important symbols/config:** runtime control, optional standalone mode arg, env gates (`NFT_TEST_HAS_SOCKET_LIMITS`, `NFT_TEST_HAVE_chain_binding`, `NFT_TEST_HAVE_pipapo`), randomized generators, concurrent workers (`rand*` functions), optional failslab injection via debugfs.
- **Dependencies/integration:** Requires `ip netns`, `timeout`, `taskset`, `ping`, kernel debugfs/failslab availability for deeper paths.
- **Risks/study notes:** Excellent race/abort-path finder but nondeterministic; failures need repro capture (seed not fixed), and skips on socket limit constraints.

## `sources/base-system/nftables/tests/shell/testcases/transactions/anon_chain_loop`
- **Purpose:** Negative test for recursive anonymous-chain jump cycle across two named chains.
- **Important symbols/config:** `jump { jump c2; }` and reverse jump from `c2` to `c1`.
- **Dependencies/integration:** Rule graph cycle validation with anonymous chain blocks.
- **Risks/study notes:** Ensures recursion is rejected even when cycle is formed indirectly via anon chain constructs.

## `sources/base-system/nftables/tests/shell/testcases/transactions/atomic_replace.sh`
- **Purpose:** Validates atomic chain replacement under concurrent packet load.
- **Important symbols/config:** netns setup, two flood pings, repeated `flush chain output` + redefinition loop for ~8s, verifies input counter stays `0`.
- **Dependencies/integration:** Requires `ip netns`, `ping -f`; tests commit atomicity and datapath consistency.
- **Risks/study notes:** Strong real-traffic regression test; assumes counter behavior as correctness oracle.

## `sources/base-system/nftables/tests/shell/testcases/transactions/bad_expression`
- **Purpose:** Negative test that invalid expression context (`masquerade` in filter chain path) fails quickly without hang.
- **Important symbols/config:** wraps nft load in `timeout 3`; special handling for exit `124` (timeout = failure).
- **Dependencies/integration:** Expression-context validator and nfnetlink retry behavior.
- **Risks/study notes:** Important anti-spin test for kernel/userspace retry loops on invalid rulesets.

## `sources/base-system/nftables/tests/shell/testcases/transactions/bad_rule_graphs`
- **Purpose:** Comprehensive validator regression for jump-depth exhaustion, verdict-map-induced loops, and hook-restricted expression reachability.
- **Important symbols/config:** helper functions `bad_ruleset/good_ruleset/check_loop/check_bad_expr`; constructs deep chain graph (16 levels), manipulates map `m` verdict elements, tests `tproxy` and `masquerade` reachability constraints.
- **Dependencies/integration:** Heavy use of dynamic `nft` commands and incremental transactions; depends on precise graph validation semantics.
- **Risks/study notes:** High-complexity, high-value guard against subtle graph-validation bypasses and context-propagation bugs.

## `sources/base-system/nftables/tests/shell/testcases/transactions/basechain_add_failure`
- **Purpose:** Concurrency regression for kernel fix around basechain add failure/UAF while system is busy.
- **Important symbols/config:** creates many ip6 hooked chains, runs parallel ping floods and repeated listing, repeatedly attempts expected-to-fail inet basechain add.
- **Dependencies/integration:** Requires `nproc`, `timeout`, `ping`; stresses hook limit behavior and parallel table reads.
- **Risks/study notes:** Race-sensitive test; expected failure condition is part of pass criteria.

## `sources/base-system/nftables/tests/shell/testcases/transactions/chain_update_dup`
- **Purpose:** Tests duplicate chain update with identical `devices` list on netdev chain.
- **Important symbols/config:** creates dummy interface, adds netdev chain, repeats `add chain ... { devices = { dummy0 }; }` twice.
- **Dependencies/integration:** Needs `ip link` dummy interface support.
- **Risks/study notes:** Targets duplicate-update idempotency and cleanup timing (`sleep 4`, flush).

## `sources/base-system/nftables/tests/shell/testcases/transactions/concat_range_abort`
- **Purpose:** Abort-path test for concat interval verdict map then delete of set after extra chain/element operations.
- **Important symbols/config:** pipapo-required (`NFT_TEST_HAVE_pipapo`), map key `ip saddr . meta mark` with interval ranges.
- **Dependencies/integration:** PIPAPO backend and transaction abort cleanup.
- **Risks/study notes:** Specifically probes resource cleanup when map with verdict bindings is deleted after mutation.

## `sources/base-system/nftables/tests/shell/testcases/transactions/dormant_updchain_abort`
- **Purpose:** Checks abort path memory/resource handling when updating dormant netdev chain in `--check` mode.
- **Important symbols/config:** initial dormant table load; second `--check` ruleset adds `device lo`.
- **Dependencies/integration:** Dormant table semantics + dry-run validator path.
- **Risks/study notes:** Good for catching leaks where validation aborts before commit.

## `sources/base-system/nftables/tests/shell/testcases/transactions/doubled-set`
- **Purpose:** Tests duplicate set definition in same table for concat interval set type.
- **Important symbols/config:** pipapo-required; defines `set s` twice with same body.
- **Dependencies/integration:** Duplicate object definition handling.
- **Risks/study notes:** No explicit exit checks; relies on harness/dump validation to detect wrong acceptance/output.

## `sources/base-system/nftables/tests/shell/testcases/transactions/flowtable_update_dup`
- **Purpose:** Duplicate flowtable update test similar to `chain_update_dup`.
- **Important symbols/config:** flowtable `f` in `inet t`, then two identical device updates.
- **Dependencies/integration:** Requires dummy interface and flowtable support.
- **Risks/study notes:** Exercises idempotency and duplicate-apply behavior for flowtable device bindings.

## `sources/base-system/nftables/tests/shell/testcases/transactions/handle_bad_family`
- **Purpose:** Verifies handle-based delete enforces correct family.
- **Important symbols/config:** captures handle from `add table ip x`; attempts `delete table inet handle $HANDLE` (should fail).
- **Dependencies/integration:** Depends on `-a -e` output parsing (`cut`/`awk`).
- **Risks/study notes:** Guards against cross-family handle ambiguity.

## `sources/base-system/nftables/tests/shell/testcases/transactions/large_pipapo.sh`
- **Purpose:** Large randomized concat interval set load/reload stress (PIPAPO-oriented key type).
- **Important symbols/config:** `MAXSIZE=50000`, generated elements `ip daddr . tcp dport`, repeated `flush set t s` + reload from temp file.
- **Dependencies/integration:** Requires nft support for concat interval sets; uses random sizing and temp-file pipeline.
- **Risks/study notes:** Non-deterministic but strong backend stress; cleanup trap dumps failing ruleset for debugging.

## `sources/base-system/nftables/tests/shell/testcases/transactions/large_rbtree.sh`
- **Purpose:** Large randomized interval range set load/reload stress for single-key IP ranges (rbtree-style workload).
- **Important symbols/config:** generates many `ip saddr` ranges, reloads via `flush set t s` loop.
- **Dependencies/integration:** Interval-set backend behavior and parser throughput.
- **Risks/study notes:** Similar debug-friendly trap; useful contrast to concat/PIPAPO stress profile.

## `sources/base-system/nftables/tests/shell/testcases/transactions/table_onoff`
- **Purpose:** Tests dormant flag transitions (invalid re-awaken sequence should fail; valid dormant→active and active→dormant flows).
- **Important symbols/config:** uses loopback ping to verify active filtering effect and later dormant suppression via counters.
- **Dependencies/integration:** Needs `ip link set lo up`, `ping`, table flag update semantics.
- **Risks/study notes:** Functional datapath check complements pure config validation; later counter assertion partly delegated to harness comment.

## `sources/base-system/nftables/tests/shell/testcases/transactions/validation_recursion.sh`
- **Purpose:** Regression for validation recursion/stack-overflow risk when linking long non-base chain jump lists to base chain.
- **Important symbols/config:** builds 100-chain linear jump skeleton; then links base chain `c0 -> c1` and expects failure.
- **Dependencies/integration:** Chain validation algorithm behavior during commit-time checks.
- **Risks/study notes:** Protects against kernel stack exhaustion from recursive validator traversal; explicit cleanup via table delete.

