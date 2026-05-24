# Research: sources/base-system/nftables/tests/shell/testcases/rule_management/0002addinsertlocation_1

Source group: `group-004244-e6afe758433c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `0001addinsertposition_0`
- **Purpose**: Regression test for Netfilter bug #965 behavior when adding/inserting rules using `position`, `handle`, and `index` selectors.
- **Important symbols/config**: `RULESET`, evolving `EXPECTED`, loops over selector forms (`position 2`, `handle 2`, `index 0`, etc.), strict `set -e`.
- **Dependencies**: Harness-provided `$NFT` CLI and `$DIFF`; relies on deterministic `list ruleset` output formatting/order.
- **Integration role**: Verifies semantic equivalence of selector keywords and correct insertion point for both `add` and `insert`.
- **Risks**: Brittle against output-format changes; assumes initial handles/indices map exactly to the two baseline `accept` rules.
- **Study notes**: Captures nuanced distinction: same selector values can target different logical positions depending on `add` vs `insert`.

### `0002addinsertlocation_1`
- **Purpose**: Negative test ensuring invalid selector value (`5`) is rejected for `add`/`insert` with `position|handle|index`.
- **Important symbols/config**: Nested loops over `cmd` and `keyword`; failure if command unexpectedly succeeds.
- **Dependencies**: `$NFT`; stderr redirected to suppress expected errors.
- **Integration role**: Guards parser/kernel validation path for out-of-range rule-location arguments.
- **Risks**: Only tests one invalid value and one ruleset shape (2 rules).
- **Study notes**: Pattern is “success means bug” (`|| continue`, else emit `E:` and exit 1).

### `0003insert_0`
- **Purpose**: Regression for bug #965 around repeated `insert rule`, including interval-like set syntax in expression evaluation.
- **Important symbols/config**: Sequential inserts (`accept`, `drop`, `masquerade`), then `tcp sport { 3478-3497, 16384-16387 }`.
- **Dependencies**: `$NFT`; no explicit output diff, pass/fail by command success.
- **Integration role**: Smoke-tests parser/evaluator path for insert with compound set/range expression.
- **Risks**: No explicit state assertions; only detects hard failures, not subtle ordering/state bugs.
- **Study notes**: Comment references “un-break rule insert with intervals,” so this is primarily evaluator-regression coverage.

### `0004replace_0`
- **Purpose**: Positive test for `replace rule ... handle` behavior across increasingly complex rule payloads.
- **Important symbols/config**: Sets `s1` and interval set `s2`; assumes first rule handle is `4`; multiple replacements on same handle.
- **Dependencies**: `$NFT`; support for sets and interval flags.
- **Integration role**: Validates replace-by-handle with plain verdict, inline set literals, and named interval set reference.
- **Risks**: Handle-number assumption can break if implicit objects/rule numbering changes.
- **Study notes**: Useful to understand handle lifecycle: replace mutates payload at stable handle.

### `0005replace_1`
- **Purpose**: Negative test that replacing nonexistent handle returns kernel `ENOENT`.
- **Important symbols/config**: `replace ... handle 2` on empty chain; success path is command failure.
- **Dependencies**: `$NFT`; kernel error propagation.
- **Integration role**: Ensures missing-target replace does not silently create or succeed.
- **Risks**: Does not assert exact errno text/code, only non-zero exit.
- **Study notes**: Minimal guardrail for kernel/userspace contract on missing handles.

### `0006replace_1`
- **Purpose**: Negative test that `replace` does not accept `position` selector.
- **Important symbols/config**: `replace rule ... position 2 drop` expected to fail.
- **Dependencies**: `$NFT` syntax/semantic validation.
- **Integration role**: Enforces allowed selector grammar for replace operations.
- **Risks**: Only tests one invalid keyword/value combination.
- **Study notes**: Complements handle-based replace tests by pinning forbidden API surface.

### `0007delete_0`
- **Purpose**: Positive delete-by-handle workflow test.
- **Important symbols/config**: Adds two rules, comments expected handles (`2`, `3`), deletes handle `2`.
- **Dependencies**: `$NFT`; handle allocation ordering.
- **Integration role**: Confirms handle-targeted delete path works on existing rule.
- **Risks**: No post-delete assertion; relies on command success only.
- **Study notes**: Good baseline for comparing with negative delete cases below.

### `0008delete_1`
- **Purpose**: Negative test that `delete` cannot use `position` selector.
- **Important symbols/config**: `delete rule ... position 2 drop` expected failure.
- **Dependencies**: `$NFT` argument validation.
- **Integration role**: Locks down delete API: handle-based targeting only (in this context).
- **Risks**: Narrow scenario coverage.
- **Study notes**: Mirrors replace-position rejection pattern.

### `0009delete_1`
- **Purpose**: Negative test for deleting nonexistent handle (`3333`) expecting kernel `ENOENT`.
- **Important symbols/config**: Empty chain, delete by large nonexistent handle.
- **Dependencies**: `$NFT`; kernel error return.
- **Integration role**: Ensures delete does not silently no-op/succeed on missing handle.
- **Risks**: Exit-code-only assertion.
- **Study notes**: Together with `0005replace_1`, forms missing-handle error-contract coverage.

### `0010replace_0`
- **Purpose**: Regression for kernel commit fixing expression deactivation during rule replacement.
- **Important symbols/config**: `jump c2` rule in `c1`, replace handle `3` with `accept`, then `flush ruleset`.
- **Dependencies**: `$NFT`; kernel behavior tied to commit `ca08987885a...`.
- **Integration role**: Exercises replace on jump expression to catch lifecycle/cleanup bugs (e.g., stale expression refs).
- **Risks**: No explicit assertion beyond non-crash success.
- **Study notes**: Flush at end likely intended to trigger cleanup paths after replacement.

### `0011reset_0`
- **Purpose**: Comprehensive functional test for `reset rules` scopes: single rule, chain, table, family, and whole ruleset; includes anonymous and dynamic sets.
- **Important symbols/config**: Feature gate comment `NFT_TEST_HAVE_reset_rule`; conditional `size` string based on `NFT_TEST_HAVE_setcount`; multiple `EXPECT` snapshots diffed with `$DIFF`; handle extraction via `nft -a ... | sed`.
- **Dependencies**: `$NFT`, `$DIFF`, `sed`; support for counters, dynamic sets, per-scope reset subcommands.
- **Integration role**: High-value semantic test for counter reset granularity without unintended data loss (set elements preserved, counters zeroed per scope).
- **Risks**: Very formatting-sensitive expected text; dependent on exact listing style and optional setcount behavior.
- **Study notes**: Best reference in this group for understanding reset semantics across nftables object hierarchy.

### `0012destroy_0`
- **Purpose**: Tests `destroy rule` behavior: tolerant on nonexistent handle and successful removal of existing rule.
- **Important symbols/config**: Feature gate comment `NFT_TEST_HAVE_destroy`; obtains inserted rule handle using `-a -e` and `sed`.
- **Dependencies**: `$NFT`, `sed`; destroy action availability.
- **Integration role**: Distinguishes `destroy` semantics from strict delete erroring on missing handles.
- **Risks**: No explicit post-condition listing after destroy.
- **Study notes**: Key behavioral nuance: nonexistent target is allowed (“pass for non-existent rule”), unlike delete/replace ENOENT tests.

