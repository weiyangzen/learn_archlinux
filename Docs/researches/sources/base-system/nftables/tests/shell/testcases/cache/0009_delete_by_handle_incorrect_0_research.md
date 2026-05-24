# Research: sources/base-system/nftables/tests/shell/testcases/cache/0009_delete_by_handle_incorrect_0

Source group: `group-004212-bb061f437b7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/tests/shell/testcases/cache/0001_cache_handling_0`
- **Purpose:** Regression test for cache consistency when reloading rulesets from file include, deleting a rule by handle, deleting a set, then reloading the same ruleset.
- **Important symbols/config:** `RULESET` (table `inet test`, set `test`, chain `test`), `$NFT -f -`, `include "$TMP"`, handle extraction via `awk '/saddr/{print $NF}'`.
- **Dependencies:** Bash, `mktemp`, `awk`, nft CLI via `$NFT`, test harness env.
- **Integration role:** Verifies nft userspace cache and kernel state stay coherent across include-based reload + object deletions.
- **Risks:** Handle parsing is text-format dependent (`list ruleset` output changes could break test). Assumes one matching `saddr` rule.
- **Study notes:** Good example of cache invalidation around `delete rule ... handle` and `delete set` sequencing.

## `sources/base-system/nftables/tests/shell/testcases/cache/0002_interval_0`
- **Purpose:** Reproduces/fixes bug where loading same interval-set ruleset twice caused overlap error.
- **Important symbols/config:** `flags interval`, element `192.168.0.1/24`, two consecutive `$NFT -f -` with same `RULESET`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Guards idempotent replay behavior for interval sets after `flush ruleset`.
- **Risks:** Narrow coverage (single interval prefix case).
- **Study notes:** Minimal test specifically for stale interval cache state between runs.

## `sources/base-system/nftables/tests/shell/testcases/cache/0003_cache_update_0`
- **Purpose:** Multi-scenario regression for cache update logic across interactive/file modes, batch transactions, and rule `index` insertion.
- **Important symbols/config:** Uses `$NFT -i` and `$NFT -f`; comments describe `genid`, naive cache repopulation, locked cache, incremental update gaps; tests `index 0` and `index 2` insertions.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** High-value cache correctness coverage for transaction boundaries and rule-handle/index visibility.
- **Risks:** Behavior depends on internal cache/genid implementation details and ordering semantics; brittle if CLI transaction behavior changes.
- **Study notes:** Read this first when debugging cache-update regressions; comments encode failure model clearly.

## `sources/base-system/nftables/tests/shell/testcases/cache/0004_cache_update_0`
- **Purpose:** Regression for crash/rule-restore error seen with nft 0.9.1 on duplicate table declarations with subsequent chain definition.
- **Important symbols/config:** Two `table inet testfilter` blocks in one input; second defines `chain test`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Ensures parser/cache/state merge handles repeated table blocks safely.
- **Risks:** Version-specific historical bug context; may not expose nearby edge cases.
- **Study notes:** Useful for understanding robustness against repeated object declarations in same batch.

## `sources/base-system/nftables/tests/shell/testcases/cache/0005_cache_chain_flush`
- **Purpose:** Tests cache behavior when flushing chains and adding rules referencing dynamic map updates in same command string.
- **Important symbols/config:** Table `ip x`, chains `y/z`, dynamic timeout map `mapping`; second ruleset: `flush chain x y; add rule ... update @mapping ...; flush chain x z`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Verifies per-chain flush does not corrupt object lookup for subsequent commands in same batch.
- **Risks:** Uses combined semicolon command; subtle ordering assumptions.
- **Study notes:** Focus area: object lifetime during mixed flush/add operations.

## `sources/base-system/nftables/tests/shell/testcases/cache/0006_cache_table_flush`
- **Purpose:** Similar to 0005 but with `flush table x` before adding rule/flush chain commands.
- **Important symbols/config:** Same initial setup; second batch starts `flush table x; ...`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Ensures full-table flush updates cache correctly and later references fail/succeed as expected (test is pass/fail by nft exit code).
- **Risks:** Post-flush references are intentionally tricky; expected behavior must align with nft semantics at test time.
- **Study notes:** Complements chain-level flush coverage with broader table-level invalidation.

## `sources/base-system/nftables/tests/shell/testcases/cache/0007_echo_cache_init_0`
- **Purpose:** Confirms `--echo` path initializes rule cache so `index` insertion works.
- **Important symbols/config:** Preloads chain with `"first"` and `"third"` rules; then `--echo add rule ... index 0 ... "second"`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Covers alternate command execution mode (`--echo`) interacting with positional rule insertion.
- **Risks:** Relies on index interpretation and prior rule ordering.
- **Study notes:** Good probe for feature parity between standard and echo execution paths.

## `sources/base-system/nftables/tests/shell/testcases/cache/0008_delete_by_handle_0`
- **Purpose:** Positive-path test for deleting multiple object types by numeric handle.
- **Important symbols/config:** Creates/deletes table, chain, set, map, flowtable, counter; gets handles from `$NFT -a list ruleset` using `grep|cut`.
- **Dependencies:** Bash, `grep`, `cut`, `$NFT`.
- **Integration role:** Validates handle-based delete API across object classes.
- **Risks:** Fragile parsing (`cut -fN`) tied to output token positions; could break with format changes.
- **Study notes:** Broad handle-API coverage but extraction method is legacy/brittle.

## `sources/base-system/nftables/tests/shell/testcases/cache/0009_delete_by_handle_incorrect_0`
- **Purpose:** Negative-path test: invalid handle deletions must fail.
- **Important symbols/config:** Attempts delete with handle `4000` for table/chain/set/map/flowtable/counter; each failure expected (`&& exit 1`).
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Ensures error handling for non-existent handles is consistent.
- **Risks:** Assumes handle `4000` is absent; theoretically could collide in abnormal environments.
- **Study notes:** Compact expected-failure pattern; exits `0` only if all deletes fail.

## `sources/base-system/nftables/tests/shell/testcases/cache/0010_implicit_chain_0`
- **Purpose:** Verifies implicit chain block rendering/parsing for `jump { accept; }` form.
- **Important symbols/config:** Requires `NFT_TEST_HAVE_chain_binding`; compares exact output string from `list chain ip f c` to `EXPECTED`; uses `$DIFF -u` on mismatch.
- **Dependencies:** Bash, `$NFT`, `$DIFF`, harness feature gate comment.
- **Integration role:** Snapshot-style regression test for normalized AST/output and cache/list correctness.
- **Risks:** Exact string comparison is formatting-sensitive (whitespace/pretty-printer changes).
- **Study notes:** Good for semantic + printer stability checks in one test.

## `sources/base-system/nftables/tests/shell/testcases/cache/0011_index_0`
- **Purpose:** Ensures `insert rule ... index` works in a chain with existing rules.
- **Important symbols/config:** Requires `NFT_TEST_HAVE_position_id`; builds chain with two rules, then inserts UDP accept at `index 1`.
- **Dependencies:** Bash + `$NFT`.
- **Integration role:** Core positional insertion regression tied to cache/index bookkeeping.
- **Risks:** Does not verify final ordering explicitly; only checks command success.
- **Study notes:** Pair with list/assert test if deeper ordering validation is needed.

