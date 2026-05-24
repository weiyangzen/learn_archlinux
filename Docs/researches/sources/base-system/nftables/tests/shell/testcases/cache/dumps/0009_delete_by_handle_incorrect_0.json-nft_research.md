# Research: sources/base-system/nftables/tests/shell/testcases/cache/dumps/0009_delete_by_handle_incorrect_0.json-nft

Source group: `group-004213-7ce28a7a8541`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0001_cache_handling_0.json-nft`
- **Purpose:** JSON-form expected state for a cache-handling test that mixes named set references and inline anonymous sets, with repeated equivalent rules.
- **Important symbols/config:** `table inet test`, `chain test`, named `set test` (`type ipv4_addr`, elems `1.1.1.1`, `3.3.3.3`), rules matching `ip daddr` against inline set and `ip saddr` against `@test`, each with `counter` + `accept`.
- **Dependencies/integration role:** Consumed by shell testcase diff/validation against `nft -j list ruleset`-style output (`json_schema_version: 1`), validating cache object tracking and rule materialization.
- **Risks/study notes:** Repeated rule bodies can expose accidental deduping/reindexing bugs; placeholder `handle: 0` means tests focus on structure/content, not runtime handles.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0001_cache_handling_0.nft`
- **Purpose:** Textual ruleset twin of the JSON dump for human-readable and parser round-trip validation.
- **Important symbols/config:** Same objects as JSON; explicit inline set literals and `@test` reference in chain.
- **Dependencies/integration role:** Baseline for text-mode `nft list ruleset` comparison in cache tests.
- **Risks/study notes:** Formatting/order sensitivity (especially duplicate first/third rules) is likely intentional and should not be “optimized away” in tests.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0002_interval_0.json-nft`
- **Purpose:** Verifies interval-set serialization in JSON cache dumps.
- **Important symbols/config:** `table inet t`, `set s` with `flags: ["interval"]`, `type ipv4_addr`, element as prefix object `{addr: 192.168.0.0, len: 24}`.
- **Dependencies/integration role:** Exercises JSON schema representation of CIDR/prefix-as-interval semantics.
- **Risks/study notes:** Interval vs plain-element encoding is easy to regress; prefix object form must stay stable for parser interoperability.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0002_interval_0.nft`
- **Purpose:** Text-mode counterpart for interval set behavior.
- **Important symbols/config:** `flags interval`, element `192.168.0.0/24`.
- **Dependencies/integration role:** Confirms parser/printer consistency between CIDR text and JSON prefix encoding.
- **Risks/study notes:** Subtle mismatch risk between textual CIDR and JSON `{prefix}` form under cache reload/echo flows.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0003_cache_update_0.json-nft`
- **Purpose:** Captures multi-table cache-update state with sparse content (some tables/chains empty, one chain populated).
- **Important symbols/config:** Tables `t`, `t2`, `t3`, `t4` (`family ip`); chains `c` in `t`, `t2`, `t4`; `t4:c` has alternating `meta l4proto` matches (`icmp`, `igmp`) and `drop`.
- **Dependencies/integration role:** Validates cache coherence when updates span multiple objects and only subsets contain rules.
- **Risks/study notes:** Object lifetime/order bugs are likely target (empty vs non-empty entities); rule ordering in `t4:c` is semantically relevant.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0003_cache_update_0.nft`
- **Purpose:** Textual equivalent of the above cache-update snapshot.
- **Important symbols/config:** Empty chain/table declarations plus populated `table ip t4` chain rule sequence.
- **Dependencies/integration role:** Used for string-level expected output in update-path tests.
- **Risks/study notes:** Empty blocks are meaningful fixtures; removing them would hide cache invalidation/update regressions.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0004_cache_update_0.json-nft`
- **Purpose:** Minimal cache-update case with one table, one chain, one counter-only rule.
- **Important symbols/config:** `table inet testfilter`, `chain test`, rule expr only `counter {packets:0, bytes:0}`.
- **Dependencies/integration role:** Exercises update logic for stateful expressions without match/verdict complexity.
- **Risks/study notes:** Counter-only rules can be edge cases in diffing/normalization because they lack predicates/verdict pairs.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0004_cache_update_0.nft`
- **Purpose:** Text-mode baseline for the minimal counter rule snapshot.
- **Important symbols/config:** `counter packets 0 bytes 0` in single chain.
- **Dependencies/integration role:** Supports textual output validation for lightweight cache updates.
- **Risks/study notes:** Counter formatting/zero-value rendering must remain stable for deterministic tests.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0005_cache_chain_flush.json-nft`
- **Purpose:** Tests cache behavior around chain flush with dependencies from dynamic map update rule.
- **Important symbols/config:** `table ip x`; chains `y`, `z`; map `mapping` (`ipv4_addr -> inet_service`, `size 65535`, flags `timeout`, `dynamic`); chain `y` rule uses `map` op `update` with `ip saddr : tcp sport`.
- **Dependencies/integration role:** Validates that flushing chains preserves/updates related map objects and references correctly.
- **Risks/study notes:** Strong dependency edge between rule and map; stale references after flush are a key failure mode.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0005_cache_chain_flush.nft`
- **Purpose:** Readable fixture for chain-flush + dynamic map interaction.
- **Important symbols/config:** `update @mapping { ip saddr : tcp sport }` in chain `y`, empty chain `z`.
- **Dependencies/integration role:** Text output oracle for chain-flush testcase.
- **Risks/study notes:** Dynamic/timeout map flags imply runtime behavior; test likely checks structural preservation, not timing behavior.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0006_cache_table_flush.json-nft`
- **Purpose:** Same structural fixture as `0005` but for table-flush semantics.
- **Important symbols/config:** Identical table/chains/map/rule model as chain-flush case.
- **Dependencies/integration role:** Differentiates cache handling logic when flush scope is table-wide vs chain-only.
- **Risks/study notes:** Easy for implementation to conflate chain/table flush paths; this fixture helps detect that.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0006_cache_table_flush.nft`
- **Purpose:** Text-mode expected state for table-flush-related cache testing.
- **Important symbols/config:** Same as `0005` textual dump.
- **Dependencies/integration role:** Paired oracle for table-flush test script path.
- **Risks/study notes:** Identical snapshot across different testcase names implies behavior difference may be in operation sequence, not final state.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0007_echo_cache_init_0.json-nft`
- **Purpose:** Verifies initial cache build/order under echo mode with multiple commented rules.
- **Important symbols/config:** `table inet t`, `chain c`, three `accept` rules with comments `"first"`, `"second"`, `"third"`.
- **Dependencies/integration role:** Exercises comment retention and stable insertion order in cache initialization.
- **Risks/study notes:** Comment text is often dropped/normalized by buggy paths; ordering bugs are easy to catch with ordinal labels.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0007_echo_cache_init_0.nft`
- **Purpose:** Textual expected output for echo-cache initialization testcase.
- **Important symbols/config:** `accept comment "first|second|third"` sequence.
- **Dependencies/integration role:** Used to verify printer includes comments and preserves order.
- **Risks/study notes:** Any canonicalization that reorders equivalent `accept` rules would fail this fixture.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0008_delete_by_handle_0.json-nft`
- **Purpose:** Post-operation minimal state after delete-by-handle flow where only table remains.
- **Important symbols/config:** Single `table ip t` object.
- **Dependencies/integration role:** Validates cache deletion path removed targeted children/objects by handle.
- **Risks/study notes:** With `handle: 0` placeholder, test checks structural emptiness outcome rather than concrete handle arithmetic.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0008_delete_by_handle_0.nft`
- **Purpose:** Textual mirror of minimal remaining ruleset for delete-by-handle success case.
- **Important symbols/config:** Empty `table ip t {}`.
- **Dependencies/integration role:** Expected text dump after successful deletion.
- **Risks/study notes:** Empty-table printing must stay consistent; accidental auto-prune of empty table would change semantics.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0009_delete_by_handle_incorrect_0.json-nft`
- **Purpose:** Negative-case dump for incorrect delete-by-handle input, resulting in no objects.
- **Important symbols/config:** Only `metainfo` block present; no tables/chains/rules.
- **Dependencies/integration role:** Confirms error path does not leave partial cache artifacts.
- **Risks/study notes:** Absence-based assertions are brittle if harness injects default objects; requires strict empty-state handling.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0009_delete_by_handle_incorrect_0.nft`
- **Purpose:** Text expected output for incorrect-handle delete case.
- **Important symbols/config:** Empty file content.
- **Dependencies/integration role:** Serves as canonical “no ruleset” textual state.
- **Risks/study notes:** Whitespace/newline differences can cause noisy failures; harness should normalize carefully.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0010_implicit_chain_0.nft`
- **Purpose:** Fixture for implicit-chain/jump syntax handling in text format.
- **Important symbols/config:** `table ip f`, `chain c`, rule `jump { accept }` (inline anonymous block-like target).
- **Dependencies/integration role:** Tests parser/printer behavior for uncommon control-flow form.
- **Risks/study notes:** This syntax is less common than named-chain jumps; potential ambiguity in parse tree and pretty-print normalization.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0011_index_0.json-nft`
- **Purpose:** Validates indexed rule ordering in a base chain with hook/policy metadata.
- **Important symbols/config:** `table inet t`; base `chain c` (`type filter`, `hook input`, `prio 0`, `policy accept`); rules: `tcp dport 1234 accept`, `udp dport 4321 accept`, fallback `accept`.
- **Dependencies/integration role:** Exercises cache indexing/order logic for chained rule insertion in hook-bound chain context.
- **Risks/study notes:** Base-chain attributes are critical; losing `hook/prio/policy` changes semantics even if rules remain intact.

### FILE: `sources/base-system/nftables/tests/shell/testcases/cache/dumps/0011_index_0.nft`
- **Purpose:** Textual expected ruleset for index-order testcase.
- **Important symbols/config:** Explicit base-chain declaration line plus three ordered rules.
- **Dependencies/integration role:** Output oracle for rule index operations (insert/append ordering checks).
- **Risks/study notes:** Priority textual alias (`priority filter`) and final catch-all `accept` placement are common regression points.

