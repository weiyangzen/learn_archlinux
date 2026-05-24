# Research: sources/base-system/nftables/tests/shell/testcases/nft-f/0007action_object_set_segfault_1

Source group: `group-004230-2043d6cb70f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0001define_slash_0`
- **Purpose:** Regression test for parser behavior from commit `85d6803`; ensures a `define` containing CIDR (`1.1.1.1/24`) parses in `nft -f`.
- **Important symbols/config:** `RULESET` with `define net = 1.1.1.1/24`; `set -e` enforces fail-fast.
- **Dependencies:** Relies on `$NFT` CLI and stdin batch mode (`-f -`).
- **Integration role:** Guards parser expression handling in file-driven input path.
- **Risks & study notes:** Very narrow coverage (parse/accept only); no post-load semantic assertion.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0002rollback_rule_0`
- **Purpose:** Verifies kernel/userspace rollback on invalid rule in second batch.
- **Important symbols/config:** `GOOD_RULESET` (valid table/set/chains), `BAD_RULESET` with `this is an invalid rule`.
- **Dependencies:** `$NFT`, shell exit-code checks; stderr of bad load suppressed.
- **Integration role:** Confirms transactional safety: failed batch should not be accepted.
- **Risks & study notes:** Does not explicitly re-list ruleset to prove previous state preservation; assumes failure code is sufficient.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0003rollback_jump_0`
- **Purpose:** Rollback test focused on invalid jump target.
- **Important symbols/config:** `BAD_RULESET` chain `c2` has `jump other` without defining `other` in same table.
- **Dependencies:** `$NFT` batch loading; exit-code assertions.
- **Integration role:** Exercises verifier/linking of jump targets during commit.
- **Risks & study notes:** Same limitation as other rollback tests: no explicit post-failure state diff.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0004rollback_set_0`
- **Purpose:** Rollback test for invalid set type declaration.
- **Important symbols/config:** `type invalid` in `set s2`.
- **Dependencies:** `$NFT`; bad stderr discarded.
- **Integration role:** Ensures bad set metadata aborts batch atomically.
- **Risks & study notes:** Verifies reject behavior only, not exact error diagnostics.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0005rollback_map_0`
- **Purpose:** Rollback test for invalid verdict map element.
- **Important symbols/config:** `tcp dport map { ... 11111: jump invalid }`.
- **Dependencies:** `$NFT` map/verdict parsing support.
- **Integration role:** Validates commit-time resolution for map-contained verdict actions.
- **Risks & study notes:** Depends on parser/verifier classification of invalid jump label; no state dump validation.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0006action_object_0`
- **Purpose:** Tests “action object” usage patterns across families and lifecycle (create/use/delete).
- **Important symbols/config:** `FAMILIES="ip ip6 inet arp bridge"`, generated commands include sets/maps, `vmap`, element add/delete, chain flush/delete.
- **Dependencies:** `$NFT`; compatible family support in kernel/userspace.
- **Integration role:** Broad integration sweep for batch command grammar and object references across protocols.
- **Risks & study notes:** Large dynamic script can hide which command failed; no list/diff assertions after teardown.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0007action_object_set_segfault_1`
- **Purpose:** Negative test for historical segfault on malformed set declaration when referenced in same batch.
- **Important symbols/config:** Escaped `type ipv4_addr\;` plus later `ip saddr @s`.
- **Dependencies:** `$NFT` robust error handling path.
- **Integration role:** Ensures parser failure is graceful (non-zero) instead of crash.
- **Risks & study notes:** Tests only process return path, not crash signatures/logs.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0008split_tables_0`
- **Purpose:** Validates split declarations of same table across repeated `table inet filter { ... }` blocks.
- **Important symbols/config:** First block defines `chain ssh`; second defines `chain input` with different priority.
- **Dependencies:** `$NFT` support for incremental table augmentation in one file.
- **Integration role:** Ensures parser/engine merges split table definitions correctly.
- **Risks & study notes:** No semantic traffic test; only load success.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0009variable_0`
- **Purpose:** Tests define substitution for concatenation set elements.
- **Important symbols/config:** `define concat-set-variable = { ip . service, ... }`, used as `elements = $concat-set-variable`.
- **Dependencies:** `$NFT` variable expansion and concatenation datatype support.
- **Integration role:** Covers macro expansion into set element list in table context.
- **Risks & study notes:** Doesn’t verify rendered ruleset output after expansion.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0010variable_0`
- **Purpose:** Checks variable expansion used in subsequent imperative command (`add element`).
- **Important symbols/config:** `define whitelist_v4`, then separate `add element ... $whitelist_v4`.
- **Dependencies:** `$NFT` define scope persistence across statements in one input.
- **Integration role:** Ensures defines work across declarative and command-style statements.
- **Risks & study notes:** Minimal success-only check; no duplicate/merge behavior testing.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0011manydefines_0`
- **Purpose:** Stress test for very large number of defines in a single `-f` run.
- **Important symbols/config:** `HOWMANY=20000` (reduced to `2000` under `NFT_TEST_HAS_SOCKET_LIMITS=y`), generated `define data_i = i`, used in chain statements.
- **Dependencies:** `$NFT`, `mktemp`, kernel socket buffer limits (`/proc/sys/net/core/wmem_max`), env flag.
- **Integration role:** Capacity/regression test for parser input size and netlink buffering.
- **Risks & study notes:** On constrained systems marks skip (`77`); partial coverage by design.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0012different_defines_0`
- **Purpose:** Comprehensive matrix for define datatypes/usages (interfaces, marks, states, IPs, ranges, queue params, vmaps, concatenations).
- **Important symbols/config:** Many `define d_*`; uses in set literals, comparisons, vmaps, queue `num`/`flags`/hash forms.
- **Dependencies:** `$NFT` feature-rich parser/evaluator; protocol families `inet` and expression subsystems.
- **Integration role:** High-value regression net for macro substitution across many grammar contexts.
- **Risks & study notes:** Dense script may make root-cause localization harder when failing.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0013defines_1`
- **Purpose:** Negative test: variable used before definition.
- **Important symbols/config:** `define var2 = $var1` before `define var1 = lo`; expects failure.
- **Dependencies:** `$NFT` define resolution/order enforcement.
- **Integration role:** Guards symbol table semantics (no forward references).
- **Risks & study notes:** Binary pass/fail only; no check for precise error text.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0014defines_1`
- **Purpose:** Negative test for duplicate variable definition.
- **Important symbols/config:** `define var1 = lo` repeated.
- **Dependencies:** `$NFT` parser/symbol redefinition checks.
- **Integration role:** Prevents silent rebind behavior for `define`.
- **Risks & study notes:** Complements `redefine` test (`0016`), clarifying explicit policy distinction.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0015defines_1`
- **Purpose:** Negative test for recursive self-reference in `define`.
- **Important symbols/config:** `define var1 = $var1`; expects parse/eval reject.
- **Dependencies:** `$NFT` recursion detection in define expansion.
- **Integration role:** Prevents infinite expansion/crash bugs.
- **Risks & study notes:** No depth/indirect recursion case (`a->b->a`) coverage.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0016redefines_1`
- **Purpose:** Validates in-chain `define`/`redefine`/`undefine` behavior and final materialized ruleset.
- **Important symbols/config:** `define address`, `redefine address`, `EXPECTED` vs `GET="$($NFT list ruleset)"`, `$DIFF -u`.
- **Dependencies:** `$NFT`, `$DIFF`, deterministic `list ruleset` formatting.
- **Integration role:** Tests scoped variable mutation and that compiled rules contain substituted literals.
- **Risks & study notes:** String equality on full ruleset can be brittle if output format changes.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0017ct_timeout_obj_0`
- **Purpose:** Tests loading of connection-tracking timeout object and assignment rule.
- **Important symbols/config:** `ct timeout cttime` with `policy = { established:123, close:12 }`; `ct timeout set "cttime"`.
- **Dependencies:** Feature gate comment `NFT_TEST_HAVE_cttimeout`; `$NFT` with ct object support.
- **Integration role:** Ensures object declaration + reference wiring in rules.
- **Risks & study notes:** No runtime packet-path validation of timeout behavior.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0018ct_expectation_obj_0`
- **Purpose:** Tests `ct expectation` object creation and rule attachment.
- **Important symbols/config:** `ct expectation ctexpect` fields (`protocol`, `dport`, `timeout`, `size`, `l3proto`), then `ct expectation set`.
- **Dependencies:** Feature gate `NFT_TEST_HAVE_ctexpect`; kernel/userspace ct expectation support.
- **Integration role:** Validates object grammar and lookup by name in chain rule.
- **Risks & study notes:** Load-time only; no conntrack expectation functional exercise.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0018jump_variable_0`
- **Purpose:** Positive test for variable expansion in `jump` target.
- **Important symbols/config:** `define dest = ber`; `jump $dest`; chain `ber` exists.
- **Dependencies:** `$NFT` symbol substitution in verdict context.
- **Integration role:** Confirms variable can represent chain identifier where grammar expects jump target.
- **Risks & study notes:** Simple happy-path; no cross-table/cross-family target cases.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0019jump_variable_1`
- **Purpose:** Negative test: invalid variable type for jump target.
- **Important symbols/config:** `define dest = { 1024 }`; used in `jump $dest`; expects failure.
- **Dependencies:** `$NFT` type checking for jump operand.
- **Integration role:** Prevents non-identifier token expansion in jump statements.
- **Risks & study notes:** Useful pair with `0018jump_variable_0` to define accepted shape.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0020jump_variable_1`
- **Purpose:** Negative test: wildcard-style value cannot be jump target.
- **Important symbols/config:** `define dest = *`; `jump $dest`; expects failure.
- **Dependencies:** `$NFT` grammar/type enforcement.
- **Integration role:** Hardens parser against permissive expansion in verdict positions.
- **Risks & study notes:** Error path only; does not assert message quality.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0021list_ruleset_0`
- **Purpose:** Verifies `list ruleset` command inside file/batch flow (and JSON mode when available).
- **Important symbols/config:** Minimal `table filter` with `prerouting`; executes `list ruleset`; conditional JSON block via `NFT_TEST_HAVE_json`.
- **Dependencies:** `$NFT`, optional JSON support, `flush ruleset`.
- **Integration role:** Ensures listing command is accepted during `-f` script execution in both text/JSON paths.
- **Risks & study notes:** Side-effectful flush in JSON branch; output content not asserted.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0022variables_0`
- **Purpose:** Tests variable expansion for dynamic set references in `add`/`update` statements.
- **Important symbols/config:** `define test1 = @y`; set `y` with `flags dynamic,timeout`; chain uses `add $test1`, `update $test1`, membership check.
- **Dependencies:** `$NFT` dynamic set support and reference token expansion.
- **Integration role:** Covers advanced define usage where value is a set reference token.
- **Risks & study notes:** Semantics of timeout update not functionally verified.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0023check_1`
- **Purpose:** Negative check-mode test (`-c`) for invalid expression insertion.
- **Important symbols/config:** Loads base table/chain, then `nft -c add rule ... fib saddr . oif type local` expected to fail.
- **Dependencies:** `$NFT` check mode support.
- **Integration role:** Validates dry-run validation rejects bad syntax/semantics without applying rule.
- **Risks & study notes:** Does not prove no state mutation after failed check, but `-c` implies it.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0024priority_0`
- **Purpose:** Regression for priority parsing around NAT-like stateless mapping example.
- **Important symbols/config:** `prerouting priority -100`, `postrouting priority 100` (without trailing semicolon there), `numgen inc mod 16 map`.
- **Dependencies:** `$NFT` parser for priority and map interval syntax (`8- 15` spacing variant included).
- **Integration role:** Exercises parser tolerance/compat for mixed formatting.
- **Risks & study notes:** Uses `exec` directly; no post-load listing to confirm normalized parse.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0025empty_dynset_0`
- **Purpose:** Tests dynamic sets including empty dynamic set and complex element expressions.
- **Important symbols/config:** `inflows`/`inflows6`/`inflows_ratelimit` with tuple key types; includes `counter` and `limit rate` expressions in elements.
- **Dependencies:** `$NFT`, kernel support for sets with two expressions (`NFT_TEST_HAVE_set_with_two_expressions`).
- **Integration role:** Validates parser/loader for rich dynamic set element syntax and empty dynamic declaration.
- **Risks & study notes:** Marks partial skip on older kernels; compatibility-dependent output differences acknowledged.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0026listing_0`
- **Purpose:** Ensures script-local create/delete/recreate flow plus `list ruleset` works without global `flush ruleset`.
- **Important symbols/config:** `add table A`, `delete table A`, then `table A { chain B { ... } }`, followed by `list ruleset`.
- **Dependencies:** `$NFT` command sequencing in one batch.
- **Integration role:** Checks that local teardown/redefinition can emulate targeted reset behavior.
- **Risks & study notes:** No output assertion; intended as smoke test for command ordering semantics.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0027split_chains_0`
- **Purpose:** Validates split chain definitions across repeated table blocks with jump linkage.
- **Important symbols/config:** First block defines `chain x`; second block defines hooked `chain input` with `jump x`.
- **Dependencies:** `$NFT` merging of split table sections.
- **Integration role:** Similar to split-table tests but focuses on inter-chain reference across blocks.
- **Risks & study notes:** Only success/failure gating; no chain listing verification.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0028variable_cmdline_0`
- **Purpose:** Tests `--define` command-line variable injection, including intentional error paths.
- **Important symbols/config:** Two expected-failure invocations (bad tokens/undefined nested var), then valid invocations including nested `--define x=...`.
- **Dependencies:** `$NFT` CLI variable substitution and robust error handling.
- **Integration role:** Covers non-file define source and precedence/resolution behavior.
- **Risks & study notes:** First two failures are unguarded by `set -e` intentionally; later success paths enforce strictness.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0029split_file_0`
- **Purpose:** Tests multi-step loading where second batch references objects from first batch.
- **Important symbols/config:** First batch creates table/set/chain; second batch reopens table and uses `ip daddr @whitelist_v4`.
- **Dependencies:** `$NFT` persistent kernel state across separate invocations.
- **Integration role:** Guards incremental configuration workflows common in staged deployments.
- **Risks & study notes:** Does not cleanup ruleset afterward; assumes isolated test harness environment.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0030variable_reuse_0`
- **Purpose:** Verifies single define reused in multiple set element contexts.
- **Important symbols/config:** `define test = { 1.1.1.1 }`; used inside sets `y` and `z`.
- **Dependencies:** `$NFT` repeated macro expansion behavior.
- **Integration role:** Checks non-destructive reuse of defines across sibling objects.
- **Risks & study notes:** No output comparison to ensure full literal expansion in both sets.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0031vmap_string_0`
- **Purpose:** Negative test for corrupted/invalid verdict mapping value.
- **Important symbols/config:** Map `type ipv4_addr : verdict` with element `192.168.0.1 : ber` where `ber` chain exists but map expects verdict token semantics.
- **Dependencies:** `$NFT` strict verdict parsing in map element values.
- **Integration role:** Hardens parser against ambiguous string/identifier verdict values.
- **Risks & study notes:** Behavior depends on exact verdict-map grammar interpretation; expects rejection.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/0032pknock_0`
- **Purpose:** Functional-style syntax test for a full port-knocking policy using dynamic timeout sets.
- **Important symbols/config:** `guarded_ports` define, `clients_ipv4`/`candidates_ipv4` timeout sets, progressive `tcp dport` sequence adding/updating sets, guarded accept/reject logic.
- **Dependencies:** `$NFT` support for dynamic set updates, tuple keys, timeouts, logging.
- **Integration role:** High-complexity end-to-end grammar validation resembling real policy authoring.
- **Risks & study notes:** Load-only; does not generate packets to verify knock sequence behavior.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/map_ratelimit_mark`
- **Purpose:** Loads an external dump scenario related to map/rate-limit/mark semantics.
- **Important symbols/config:** `dumpfile=.../dumps/map_ratelimit_mark.nft`; feature gate comment `NFT_TEST_HAVE_set_expr`.
- **Dependencies:** `$NFT`, presence of dump file, set expression feature.
- **Integration role:** Keeps complex fixture content outside shell script while preserving batch-load test coverage.
- **Risks & study notes:** Without dump content, semantic coverage cannot be audited from this file alone.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/named_set_as_protocol_dep`
- **Purpose:** Smoke test that a dump using named set as protocol-dependent construct loads.
- **Important symbols/config:** External dump path resolution via script directory + basename.
- **Dependencies:** `$NFT`, corresponding dump file.
- **Integration role:** Fixture-based regression likely for parser/type-resolution corner case.
- **Risks & study notes:** Script has minimal assertions (only exit code), and no inline visibility into scenario.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/nfqueue`
- **Purpose:** Smoke test for NFQUEUE-related ruleset fixture loading.
- **Important symbols/config:** Loads `dumps/nfqueue.nft`.
- **Dependencies:** `$NFT`, fixture availability, potentially kernel nfqueue capabilities depending dump content.
- **Integration role:** Regression anchor for queue-target syntax/object combinations.
- **Risks & study notes:** No explicit feature gating in script; failures may be environment/kernel-dependent.

## FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/sample-ruleset`
- **Purpose:** Large representative production-style ruleset load test across filtering, NAT, maps, sets, vmaps, ct-state paths, and logging.
- **Important symbols/config:** Extensive `define` macros (interfaces, CIDRs, hosts), `table inet filter` with many chains (`PREROUTING_*`, `INPUT`, `FORWARD*`, `OUTPUT`, `POSTROUTING_SRCNAT`), verdict maps by interface, blacklist sets with interval/auto-merge, dynamic limit sets, rpfilter/fib checks, NAT masquerade.
- **Dependencies:** `$NFT`, feature gate `NFT_TEST_HAVE_chain_binding`, broad kernel nftables feature support (inet family, ct, fib, nat, vmap, dynamic sets, logging).
- **Integration role:** End-to-end parser/integration stress case approximating real firewall architecture; validates many subsystems in one batch.
- **Risks & study notes:** Very broad script can mask exact failing primitive; load-only (no packet-behavior assertions); excellent corpus for grammar and config pattern study.

