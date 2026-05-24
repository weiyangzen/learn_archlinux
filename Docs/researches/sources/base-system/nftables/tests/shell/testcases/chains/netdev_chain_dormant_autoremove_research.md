# Research: sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_dormant_autoremove

Source group: `group-004214-8034717199f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/chains/0001jumps_0`
- **Purpose:** Positive test for a valid jump-chain depth up to `MAX_JUMPS=16`.
- **Key symbols/config:** `MAX_JUMPS`, table `t`, chains `c1..c16`, linear `jump` rules.
- **Dependencies:** `$NFT` CLI, shell `seq`, nftables jump-stack limits in kernel/userspace.
- **Integration role:** Baseline “should succeed” fixture for later overflow/loop negatives.
- **Risks/study notes:** Hard-codes depth assumption (`16`), so kernel limit changes can flip expected behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/0002jumps_1`
- **Purpose:** Negative test for exceeding allowed jump links from a base chain path.
- **Key symbols/config:** Base chain `c1` (`type filter hook input`), extra chain `c17`, failure expected on final jump.
- **Dependencies:** `$NFT`, stderr redirection, harness treating `exit 0` as pass for expected failure.
- **Integration role:** Verifies enforcement of jump-link limit (`too many links`).
- **Risks/study notes:** Error text not asserted, only command failure; could mask wrong errno.

### `sources/base-system/nftables/tests/shell/testcases/chains/0003jump_loop_1`
- **Purpose:** Negative loop-detection test (`c16 -> c1`).
- **Key symbols/config:** Base chain `c1` with `prerouting` hook; linear chain then closing jump.
- **Dependencies:** `$NFT`, kernel loop detection for chain references.
- **Integration role:** Confirms static/runtime validation rejects jump cycles.
- **Risks/study notes:** Same as above: checks failure status, not specific errno (`ELOOP` implied by comment).

### `sources/base-system/nftables/tests/shell/testcases/chains/0004busy_1`
- **Purpose:** Ensure busy chain deletion is rejected.
- **Key symbols/config:** `c1 jump c2`, then `delete chain c2` expected fail (`EBUSY` comment).
- **Dependencies:** `$NFT`, chain reference tracking.
- **Integration role:** Protects referential integrity on delete.
- **Risks/study notes:** Only command failure checked, no errno verification.

### `sources/base-system/nftables/tests/shell/testcases/chains/0005busy_map_1`
- **Purpose:** Same busy-delete check but via `vmap` verdict reference.
- **Key symbols/config:** `tcp dport vmap { 1 : jump c2 }`.
- **Dependencies:** `$NFT`, verdict maps, chain refcount/accounting.
- **Integration role:** Extends busy-chain protection to map-based jumps.
- **Risks/study notes:** Exercises one vmap form only; no multi-element coverage.

### `sources/base-system/nftables/tests/shell/testcases/chains/0006masquerade_0`
- **Purpose:** Positive NAT test: `masquerade` allowed in `postrouting` nat chain.
- **Key symbols/config:** Chain `c1 { type nat hook postrouting }`.
- **Dependencies:** `$NFT`, NAT support in kernel config.
- **Integration role:** Baseline acceptance case for masquerade placement.
- **Risks/study notes:** Minimal assertion (command success only).

### `sources/base-system/nftables/tests/shell/testcases/chains/0007masquerade_1`
- **Purpose:** Negative test for invalid hook/type context for `masquerade`.
- **Key symbols/config:** Base chain is `type filter hook output`; adding `masquerade` should fail.
- **Dependencies:** `$NFT`, rule semantic validation.
- **Integration role:** Confirms NAT statement restrictions by hook/type.
- **Risks/study notes:** Comment says “wrong hook output”; actual issue is non-NAT context.

### `sources/base-system/nftables/tests/shell/testcases/chains/0008masquerade_jump_1`
- **Purpose:** Reject indirect `masquerade` path from nat `output` base chain via jump.
- **Key symbols/config:** Base `output` nat chain jumps to regular chain `c1` containing `masquerade`.
- **Dependencies:** `$NFT`, chain binding semantic checks (`EOPNOTSUPP` comment).
- **Integration role:** Guards against bypassing hook constraints through jumps.
- **Risks/study notes:** Important regression for cross-chain capability validation.

### `sources/base-system/nftables/tests/shell/testcases/chains/0009masquerade_jump_1`
- **Purpose:** Same indirect-masquerade rejection, but jump is inside `vmap`.
- **Key symbols/config:** `output tcp dport vmap {1 : jump c1 }`, `c1` has `masquerade`.
- **Dependencies:** `$NFT`, verdict map path analysis.
- **Integration role:** Ensures vmap path gets same semantic validation as direct jump.
- **Risks/study notes:** Single-element map only.

### `sources/base-system/nftables/tests/shell/testcases/chains/0010endless_jump_loop_1`
- **Purpose:** Detect self-loop in verdict map (`jump c` from chain `c`).
- **Key symbols/config:** Base chain `c` in `input` hook; vmap to `jump c`.
- **Dependencies:** `$NFT`, loop detection in map-based verdict resolution.
- **Integration role:** Prevents endless jump recursion via vmap.
- **Risks/study notes:** Uses one rule shape; still valuable as crash/lockup guard.

### `sources/base-system/nftables/tests/shell/testcases/chains/0011endless_jump_loop_1`
- **Purpose:** Detect loop introduced by map element update after rule is installed.
- **Key symbols/config:** Map `m` of type `inet_service : verdict`; initial `{2: jump c2}` then add `{1: jump c1}` expected fail.
- **Dependencies:** `$NFT`, dynamic map element validation against existing graph.
- **Integration role:** Covers incremental-update loop detection (not just initial load).
- **Risks/study notes:** Good regression for mutable structures and late validation paths.

### `sources/base-system/nftables/tests/shell/testcases/chains/0013rename_0`
- **Purpose:** Positive chain rename test.
- **Key symbols/config:** Rename `c1 -> c2` in table `t`.
- **Dependencies:** `$NFT`, rename operation support.
- **Integration role:** Basic API behavior coverage.
- **Risks/study notes:** Does not inspect ruleset afterward.

### `sources/base-system/nftables/tests/shell/testcases/chains/0014rename_0`
- **Purpose:** Negative rename collision tests.
- **Key symbols/config:** Existing `c2`; reject `rename c1 c2`, then reject transactional double-rename to same `c3`.
- **Dependencies:** `$NFT`, parser/transaction conflict checks.
- **Integration role:** Ensures `EEXIST`-class behavior for rename conflicts.
- **Risks/study notes:** Uses `$?` checks manually; no `set -e`, so flow relies on explicit checks.

### `sources/base-system/nftables/tests/shell/testcases/chains/0015check_jump_loop_1`
- **Purpose:** Negative test for jump to non-existent chain via vmap.
- **Key symbols/config:** `c1 -> c2`, then rule in `c2` references `jump c3` expected fail (`ENOENT` comment).
- **Dependencies:** `$NFT`, destination-chain existence validation.
- **Integration role:** Integrity check for vmap verdict targets.
- **Risks/study notes:** Uses abbreviated `add t ...` syntax; readability/portability risk if CLI grammar changes.

### `sources/base-system/nftables/tests/shell/testcases/chains/0016delete_handle_0`
- **Purpose:** Positive test for deleting chains by numeric handle across families.
- **Key symbols/config:** Extract handles with `$NFT -a list ruleset | awk ...`, delete by `handle`.
- **Dependencies:** `$NFT`, stable `-a` output format, `awk`.
- **Integration role:** Verifies handle-based deletion path for `ip` and `ip6`.
- **Risks/study notes:** Parsing by occurrence index is brittle if output order changes.

### `sources/base-system/nftables/tests/shell/testcases/chains/0017masquerade_jump_1`
- **Purpose:** Reject `masquerade` in regular chain reached from non-nat base chain.
- **Key symbols/config:** Base `input` filter chain jumps to `c1`; adding `masquerade` to `c1` should fail.
- **Dependencies:** `$NFT`, chain ancestry/type compatibility checks.
- **Integration role:** Similar to 0008/0009 but with filter base chain context.
- **Risks/study notes:** Captures historical policy holes in derived chain contexts.

### `sources/base-system/nftables/tests/shell/testcases/chains/0018check_jump_loop_1`
- **Purpose:** Reject direct jump-to-self (`ap1 -> ap1`) in base chain.
- **Key symbols/config:** `ip filter` table; `ap1` hooked to input.
- **Dependencies:** `$NFT`, loop validation.
- **Integration role:** Simple self-loop sanity check.
- **Risks/study notes:** Comment says `EOPNOTSUPP`; test checks only failure.

### `sources/base-system/nftables/tests/shell/testcases/chains/0019masquerade_jump_1`
- **Purpose:** Reject `masquerade` in chain reached through vmap from non-nat basechain.
- **Key symbols/config:** `input` filter chain uses source-IP vmap to jump `c1`; `c1 masquerade` expected fail.
- **Dependencies:** `$NFT`, ancestry analysis through map verdicts.
- **Integration role:** Complements 0017 for vmap-induced reachability.
- **Risks/study notes:** Ensures semantic checks traverse indirect edges.

### `sources/base-system/nftables/tests/shell/testcases/chains/0020depth_1`
- **Purpose:** Negative test for jump stack exhaustion at deeper chain traversal.
- **Key symbols/config:** 20 chains `a0..a19`, split rule insertion, final `a10 -> a11` expected to fail.
- **Dependencies:** `$NFT`, kernel jump-stack depth limit accounting.
- **Integration role:** Boundary-condition regression for maximum nested jumps.
- **Risks/study notes:** Depends on exact depth model; comments imply “20th jump” threshold.

### `sources/base-system/nftables/tests/shell/testcases/chains/0021prio_0`
- **Purpose:** Broad positive matrix for named priorities and offsets across families/hooks.
- **Key symbols/config:** Functions `format_offset`, `chainname`, `gen_chains`; generated nft script via temp file; env gate `NFT_TEST_HAVE_netdev_egress`.
- **Dependencies:** `$NFT`, `mktemp`, shell arithmetic, priority name parsing (`raw/mangle/filter/security/dstnat/srcnat/out`).
- **Integration role:** High-coverage parser/semantic validation for chain priority syntax.
- **Risks/study notes:** Skips egress-dependent part with exit `77`; very large generated rule set may hide pinpoint failures.

### `sources/base-system/nftables/tests/shell/testcases/chains/0022prio_dummy_1`
- **Purpose:** Reject invalid priority identifier `dummy+1`.
- **Key symbols/config:** `priority dummy+1` in input hook.
- **Dependencies:** `$NFT` parser.
- **Integration role:** Negative lexical/semantic check for unknown prio names.
- **Risks/study notes:** Good targeted parser guard.

### `sources/base-system/nftables/tests/shell/testcases/chains/0023prio_inet_srcnat_1`
- **Purpose:** Reject `srcnat` priority in invalid hooks (`prerouting`, `forward`, `output`) for `ip/ip6/inet`.
- **Key symbols/config:** Triple nested family/hook loops.
- **Dependencies:** `$NFT`, hook-specific priority constraints.
- **Integration role:** Matrix negative coverage for NAT priority placement.
- **Risks/study notes:** Repeated `add table` may rely on test isolation/cleanup behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/0024prio_inet_dstnat_1`
- **Purpose:** Reject `dstnat` priority in invalid hooks (`input`, `forward`, `postrouting`) for `ip/ip6/inet`.
- **Key symbols/config:** Similar loop matrix to 0023.
- **Dependencies:** `$NFT`, priority-hook compatibility rules.
- **Integration role:** Complements 0023 for opposite NAT priority.
- **Risks/study notes:** Same table-recreation assumptions.

### `sources/base-system/nftables/tests/shell/testcases/chains/0025prio_arp_1`
- **Purpose:** Ensure ARP family accepts only valid priority names (rejects `raw/mangle/dstnat/security/srcnat`).
- **Key symbols/config:** Hooks `input/output`; family `arp`.
- **Dependencies:** `$NFT`, family-specific priority namespace.
- **Integration role:** Family-specific negative matrix.
- **Risks/study notes:** Loop indentation odd but functional.

### `sources/base-system/nftables/tests/shell/testcases/chains/0026prio_netdev_1`
- **Purpose:** Reject unsupported named priorities for `netdev` ingress/egress chains.
- **Key symbols/config:** Requires `device lo`; tests names `raw/mangle/dstnat/security/srcnat`.
- **Dependencies:** `$NFT`, netdev chain semantics.
- **Integration role:** Netdev-specific priority validation.
- **Risks/study notes:** Assumes egress availability; no explicit skip gate here.

### `sources/base-system/nftables/tests/shell/testcases/chains/0027prio_bridge_dstnat_1`
- **Purpose:** Reject `dstnat` priority for invalid `bridge` hooks (`input/forward/output/postrouting`).
- **Key symbols/config:** Family `bridge`, prioname fixed.
- **Dependencies:** `$NFT`, bridge hook priority constraints.
- **Integration role:** Bridge negative matrix subset.
- **Risks/study notes:** Minimal diagnostics on which hook failed unexpectedly.

### `sources/base-system/nftables/tests/shell/testcases/chains/0028prio_bridge_out_1`
- **Purpose:** Reject `out` priority outside valid bridge hook.
- **Key symbols/config:** Tests hooks `prerouting/input/forward/postrouting`.
- **Dependencies:** `$NFT`, named-priority hook mapping.
- **Integration role:** Prevents misuse of bridge `out` priority.
- **Risks/study notes:** Similar looped negative pattern.

### `sources/base-system/nftables/tests/shell/testcases/chains/0029prio_bridge_srcnat_1`
- **Purpose:** Reject `srcnat` priority for invalid bridge hooks (`prerouting/input/forward/output`).
- **Key symbols/config:** Family `bridge`, prioname `srcnat`.
- **Dependencies:** `$NFT`.
- **Integration role:** Completes bridge NAT-priority negative checks.
- **Risks/study notes:** No explicit validation of expected valid hook counterpart.

### `sources/base-system/nftables/tests/shell/testcases/chains/0030create_0`
- **Purpose:** Positive `create chain` command coverage.
- **Key symbols/config:** `add table ip x`, `create chain ip x y`.
- **Dependencies:** `$NFT`.
- **Integration role:** Distinguishes `create` path from `add`.
- **Risks/study notes:** Does not test duplicate-create failure behavior.

### `sources/base-system/nftables/tests/shell/testcases/chains/0031priority_variable_0`
- **Purpose:** Positive variable substitution in chain priority (`define pri = filter`).
- **Key symbols/config:** Inline ruleset heredoc with escaped `\$pri`.
- **Dependencies:** `$NFT -f -` parser, symbol resolution.
- **Integration role:** Verifies named priority via variables.
- **Risks/study notes:** Single variable type only.

### `sources/base-system/nftables/tests/shell/testcases/chains/0032priority_variable_0`
- **Purpose:** Positive variable usage for numeric, negative, and string expression priorities.
- **Key symbols/config:** `pri=10`, `post=-10`, `for="filter - 100"`.
- **Dependencies:** `$NFT` expression parser and define substitution.
- **Integration role:** Broader variable-evaluation coverage.
- **Risks/study notes:** Uses `forward` chain with `prerouting` hook textually; syntactically valid for test intent but semantically unusual naming.

### `sources/base-system/nftables/tests/shell/testcases/chains/0033priority_variable_1`
- **Purpose:** Negative variable type test (`define pri = *` invalid for priority).
- **Key symbols/config:** Fails if ruleset loads successfully.
- **Dependencies:** `$NFT` type checking.
- **Integration role:** Guards parser/type system against wildcard misuse.
- **Risks/study notes:** Binary pass/fail only.

### `sources/base-system/nftables/tests/shell/testcases/chains/0034priority_variable_1`
- **Purpose:** Negative priority variable with set literal (`{ 127.0.0.1 }`).
- **Key symbols/config:** Invalid type for priority.
- **Dependencies:** `$NFT`.
- **Integration role:** Additional type-safety regression.
- **Risks/study notes:** Similar structure to 0033.

### `sources/base-system/nftables/tests/shell/testcases/chains/0035policy_variable_0`
- **Purpose:** Positive variable substitution for chain policy (`accept`).
- **Key symbols/config:** `define default_policy = "accept"`.
- **Dependencies:** `$NFT` variable expansion and policy parser.
- **Integration role:** Policy-field variable support coverage.
- **Risks/study notes:** Only one policy value tested.

### `sources/base-system/nftables/tests/shell/testcases/chains/0036policy_variable_0`
- **Purpose:** Positive variable substitution for `drop` policy.
- **Key symbols/config:** `define default_policy = "drop"`.
- **Dependencies:** `$NFT`.
- **Integration role:** Complements 0035 to cover second valid policy.
- **Risks/study notes:** No runtime traffic validation; parse/apply only.

### `sources/base-system/nftables/tests/shell/testcases/chains/0037policy_variable_1`
- **Purpose:** Negative policy variable with invalid set literal.
- **Key symbols/config:** `define default_policy = { 127.0.0.1 }`.
- **Dependencies:** `$NFT` type validation.
- **Integration role:** Ensures policy field rejects wrong value types.
- **Risks/study notes:** Mirrors priority negative patterns.

### `sources/base-system/nftables/tests/shell/testcases/chains/0038policy_variable_1`
- **Purpose:** Negative policy variable with wildcard `*`.
- **Key symbols/config:** `define default_policy = *`.
- **Dependencies:** `$NFT`.
- **Integration role:** Further policy-variable type guard.
- **Risks/study notes:** Comment mentions priority but file tests policy (minor comment drift).

### `sources/base-system/nftables/tests/shell/testcases/chains/0039negative_priority_0`
- **Purpose:** Positive parsing test for explicit negative integer priority.
- **Key symbols/config:** `priority -30`.
- **Dependencies:** `$NFT` parser.
- **Integration role:** Regression for signed numeric priority handling.
- **Risks/study notes:** Minimal but focused.

### `sources/base-system/nftables/tests/shell/testcases/chains/0041chain_binding_0`
- **Purpose:** Regression for prior crash path and chain-binding functionality.
- **Key symbols/config:** First command intentionally targets non-existent table/chain (should fail cleanly); feature gate `NFT_TEST_HAVE_chain_binding`; compound jump blocks and handle deletion.
- **Dependencies:** `$NFT`, optional chain-binding support flag.
- **Integration role:** Mixes stability check (no segfault) and advanced jump-block operations.
- **Risks/study notes:** Uses hard-coded handle `13`; can be fragile if internal handle assignment changes.

### `sources/base-system/nftables/tests/shell/testcases/chains/0042chain_variable_0`
- **Purpose:** Validate interface-name variables in netdev chain device selectors, including multi-device and invalid device handling.
- **Key symbols/config:** Creates dummy `d23456789012345`; `define if_main`; `devices = { ... }`; `NFT_TEST_HAVE_netdev_egress` gate; `DIFF` against rendered ruleset.
- **Dependencies:** `$NFT`, `ip link`, `$DIFF`, netdev multidevice support.
- **Integration role:** Parser + canonicalization + feature-gated behavior coverage for device variables.
- **Risks/study notes:** Requires local networking privileges and clean interface state; one case intentionally expects parse failure (`rc=1`).

### `sources/base-system/nftables/tests/shell/testcases/chains/0043chain_ingress_0`
- **Purpose:** Positive test for `inet` family ingress chain support.
- **Key symbols/config:** Rule set with ingress/input/forward base chains in same table.
- **Dependencies:** `$NFT`, feature `NFT_TEST_HAVE_inet_ingress`.
- **Integration role:** Capability probe for inet ingress hook acceptance.
- **Risks/study notes:** Returns `1` on failure explicitly; good for clear harness semantics.

### `sources/base-system/nftables/tests/shell/testcases/chains/0044chain_destroy_0`
- **Purpose:** Validate `destroy chain` semantics (idempotent on missing chain, success on existing).
- **Key symbols/config:** `destroy chain t c` before and after creation.
- **Dependencies:** `$NFT`, feature `NFT_TEST_HAVE_destroy`.
- **Integration role:** Covers newer command behavior distinct from `delete`.
- **Risks/study notes:** No post-state listing, relies on command exit only.

### `sources/base-system/nftables/tests/shell/testcases/chains/jump_to_base_chain`
- **Purpose:** Negative test disallowing jump to a base chain.
- **Key symbols/config:** Base chains `i` and `o`; regular chain `c` jumps to `i`; full ruleset expected to fail.
- **Dependencies:** `$NFT -f -`.
- **Integration role:** Enforces chain graph rules (base chains cannot be jump targets).
- **Risks/study notes:** Uses whole-ruleset transaction, so any unrelated parse issue also fails test.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_0`
- **Purpose:** Test netdev chain management without fixed device, then dynamic device set updates.
- **Key symbols/config:** Creates dummy `d0/d1/d2`; chain with ingress hook and no device in initial ruleset; subsequent `add/delete chain ... { devices = ... }`.
- **Dependencies:** `$NFT`, `ip link`, feature `NFT_TEST_HAVE_netdev_chain_without_device`.
- **Integration role:** Validates device attachment mutation API for netdev base chains.
- **Risks/study notes:** Relies on cleanup trap to avoid leaked dummy interfaces.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_autoremove`
- **Purpose:** Verify auto-removal/unregistration behavior when a netns is destroyed.
- **Key symbols/config:** `unshare -n` runs isolated setup with bridge `br0`, netdev ingress hook chain.
- **Dependencies:** `unshare`, `ip link`, `$NFT`, kernel namespace + netdev hook cleanup.
- **Integration role:** Regression for namespace teardown cleanup path.
- **Risks/study notes:** Very short test; no explicit post-check beyond command success.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_dev_addremove`
- **Purpose:** Stress test race between ruleset flush and device removal, checking kernel taint stays zero.
- **Key symbols/config:** 500-loop create `dummy0`, load rules (ingress and optional egress), concurrent `$NFT flush ruleset` and `ip link del`, `/proc/sys/kernel/tainted` checks.
- **Dependencies:** `$NFT`, `ip`, kernel taint interface, `NFT_TEST_HAVE_netdev_egress`.
- **Integration role:** High-value stability/race regression for hook unregister paths.
- **Risks/study notes:** Heavy/slow; environment noise can cause flaky failures unrelated to nftables.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_dev_gone`
- **Purpose:** Ensure ruleset validation/loading works for ingress-hook chains and complex jump/vmap when device exists.
- **Key symbols/config:** Dummy `d0`; same ruleset loaded for `inet` and `netdev`; uses `-c` check then apply.
- **Dependencies:** `$NFT`, `ip`, feature `NFT_TEST_HAVE_inet_ingress`.
- **Integration role:** Coverage for parser + runtime install with device-bound hooks across families.
- **Risks/study notes:** Comment mentions auto-removal on device removal, but this script does not remove `d0` itself.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_dormant_autoremove`
- **Purpose:** Test dormant netdev table behavior when one device disappears.
- **Key symbols/config:** Table flag `dormant`; ingress chain bound to `{dummy0,dummy1}`; conditional delete for name-based hooks via `NFT_TEST_HAVE_ifname_based_hooks`.
- **Dependencies:** `$NFT`, `ip link`, multidevice support.
- **Integration role:** Exercises dormant + hook lifecycle corner case.
- **Risks/study notes:** Limited assertions; mostly checks commands do not error unexpectedly.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_multidev_gone`
- **Purpose:** Validate multidevice ingress hooks with nested jump/vmap blocks for both `inet` and `netdev`.
- **Key symbols/config:** Dummy `d0/d1/d2`; chain `y` with `devices = { d0,d1,d2 }`; `-c` then apply.
- **Dependencies:** `$NFT`, `ip`, features `NFT_TEST_HAVE_chain_binding` and `NFT_TEST_HAVE_netdev_chain_multidevice`.
- **Integration role:** Regression for multi-device hook installation path with chain-binding complexity.
- **Risks/study notes:** As with `dev_gone`, no explicit device deletion despite comment wording.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_chain_name_based_hook_0`
- **Purpose:** Verify wildcard/name-based hook attachment updates as devices appear/disappear.
- **Key symbols/config:** Devices pattern `{ lo, foo* }`; checks via `$NFT list hooks`; creates/removes `foo1`; bulk adds `foo0..foo99`.
- **Dependencies:** `$NFT`, `ip link`, `grep`, feature `NFT_TEST_HAVE_ifname_based_hooks`.
- **Integration role:** Strong functional test for dynamic ifname-pattern hook binding.
- **Risks/study notes:** Leaves many dummy devices unless test harness cleans globally; this file itself does not cleanup bulk-created `foo*`.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_move_device`
- **Purpose:** Ensure moving hooked device into netns (UNREGISTER event) does not break cleanup/deletion.
- **Key symbols/config:** Netns `nft1-*`; ruleset bound to device `d0`; move `d0` to namespace; later delete table; second scenario creates/runs inside netns.
- **Dependencies:** `$NFT`, `ip netns`, `ip link`.
- **Integration role:** Regression for device migration/unregister handling.
- **Risks/study notes:** Manual `cleanup` call plus trap means cleanup runs twice; commands are tolerant (`|| :` in part).

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_multidev_netns_gone`
- **Purpose:** Validate multidevice hook behavior when whole netns is deleted.
- **Key symbols/config:** Creates namespace-scoped `d0/d1/d2`; loads complex ruleset for `inet` and `netdev`; deletes netns.
- **Dependencies:** `$NFT`, `ip netns`, features for chain binding and multidevice.
- **Integration role:** Namespace teardown regression for multi-device hooks.
- **Risks/study notes:** Good cleanup via trap; failures may stem from namespace tool availability.

### `sources/base-system/nftables/tests/shell/testcases/chains/netdev_netns_gone`
- **Purpose:** Single-device version of netns teardown hook cleanup test.
- **Key symbols/config:** Namespace-scoped `d0`; ruleset with ingress device hook and vmap jumps; run for `inet` and `netdev`.
- **Dependencies:** `$NFT`, `ip netns`, feature `NFT_TEST_HAVE_inet_ingress`.
- **Integration role:** Core namespace-removal regression without multidevice complexity.
- **Risks/study notes:** Similar environmental sensitivity as other netns tests.

