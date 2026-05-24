# Research: sources/base-system/nftables/tests/shell/testcases/json/dumps/0007add_insert_delete_objects_0.json-nft

Source group: `group-004223-cdf6a099f924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0001set_statements_0.json-nft`
- Purpose: JSON dump fixture for a dynamic set statement with an attached per-element `limit` expression.
- Important symbols/config: `table ip testt`, `chain testc` (`type filter`, `hook input`, `policy accept`), dynamic set `ssh_meter` (`type ipv4_addr`, `size 65535`), rule matching `tcp dport 22` + `ct state new`, then `set op add` of `ip saddr` with `limit rate 10 burst 5 per second`.
- Dependencies/integration role: Exercises JSON schema v1 encoding for complex rule expr arrays and set-statement sub-statements (`stmt`).
- Risks/study notes: `handle: 0` and placeholder metainfo are normalized test values, not runtime kernel handles; easy to misread this as production-export fidelity.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0001set_statements_0.nft`
- Purpose: Human-readable nft syntax counterpart of the dynamic set/limit test.
- Important symbols/config: `add @ssh_meter { ip saddr limit rate 10/second burst 5 packets } accept` in an input filter chain.
- Dependencies/integration role: Round-trip oracle against the JSON fixture to validate parser/printer equivalence.
- Risks/study notes: Dense single-line rule packs multiple semantics (match, state, set update, limit, verdict), so regression diffs can hide subtle printer changes.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0002table_map_0.json-nft`
- Purpose: JSON fixture for table-level map object with embedded statement behavior.
- Important symbols/config: `map m` in `table ip t`, key `type ipv4_addr`, value type `mark`, with `stmt` containing `counter`.
- Dependencies/integration role: Verifies object-level map serialization including map value type and attached statement list.
- Risks/study notes: `map: "mark"` string field can be confused with packet mark expression usage; here it is the map value datatype.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0002table_map_0.nft`
- Purpose: nft text equivalent of map object declaration test.
- Important symbols/config: `type ipv4_addr : mark` and standalone `counter` inside map block.
- Dependencies/integration role: Confirms printer emits map type-pair and statement body correctly.
- Risks/study notes: Minimal fixture; does not validate element population semantics, only object declaration format.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0003json_schema_version_0.json-nft`
- Purpose: Metainfo-only JSON fixture focused on `json_schema_version` presence.
- Important symbols/config: Only `metainfo` object (`version`, `release_name`, `json_schema_version: 1`).
- Dependencies/integration role: Baseline for schema-version handling without rules/tables.
- Risks/study notes: Easy to over-interpret as no-op config; it is primarily a parser/schema compatibility probe.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0003json_schema_version_0.nft`
- Purpose: Empty nft text counterpart for metainfo-only JSON test.
- Important symbols/config: No declarations.
- Dependencies/integration role: Ensures JSON metainfo does not force textual rule output.
- Risks/study notes: Empty output can mask failures unless test harness checks metainfo path explicitly.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0004json_schema_version_1.json-nft`
- Purpose: Second metainfo-only schema version fixture (variant index `_1`).
- Important symbols/config: Same `json_schema_version: 1` structure as 0003.
- Dependencies/integration role: Likely guards variant codepaths/case indexing in dump tests.
- Risks/study notes: Near-duplicate fixture increases maintenance drift risk if one gets updated and the other does not.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0004json_schema_version_1.nft`
- Purpose: Empty nft counterpart for the second schema-version-only JSON fixture.
- Important symbols/config: None.
- Dependencies/integration role: Confirms consistent empty textual emission across duplicated schema test cases.
- Risks/study notes: Duplicate empties provide little semantic coverage beyond harness indexing behavior.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0005secmark_objref_0.json-nft`
- Purpose: JSON fixture for `secmark` object references and secmark propagation between packet metadata and conntrack.
- Important symbols/config: `table inet x`; chains `y` (input, prio `-225`) and `z` (output, prio `225`); `secmark ssh_server` with SELinux context string; rules for `tcp dport 2222 ct state new` applying secmark, plus `mangle` rules syncing `ct secmark` and `meta secmark` for `new` and `established,related`.
- Dependencies/integration role: Tests JSON encoding of named secmark objects, object reference by name, and bidirectional secmark copy expressions.
- Risks/study notes: Security-label semantics depend on SELinux/secmark-capable environment; fixture validates syntax/representation, not policy correctness at runtime.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0005secmark_objref_0.nft`
- Purpose: nft text rendering of secmark object and secmark propagation rules.
- Important symbols/config: `secmark ssh_server { "system_u:object_r:ssh_server_packet_t:s0" }`, `meta secmark set "ssh_server"`, and ct/meta secmark synchronization rules in both input/output chains.
- Dependencies/integration role: Printer/parser regression target for secmark object references and `mangle` transformations.
- Risks/study notes: Chain priorities are meaningful for security pipeline ordering; accidental priority changes can alter enforcement behavior.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0006obj_comment_0.json-nft`
- Purpose: JSON fixture for object comments on named stateful objects.
- Important symbols/config: `table inet t`, `counter mycounter` with `comment`, `packets: 0`, `bytes: 0`.
- Dependencies/integration role: Validates serialization of optional `comment` field for counter objects.
- Risks/study notes: Counter values are static test literals; not indicative of live counter export/import semantics.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0006obj_comment_0.nft`
- Purpose: nft syntax equivalent for commented counter object.
- Important symbols/config: `counter mycounter { comment "..."; packets 0 bytes 0; }`.
- Dependencies/integration role: Ensures comments survive text/JSON conversion for object blocks.
- Risks/study notes: Comment escaping/quoting edge cases are not covered here (single straightforward string only).

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0007add_insert_delete_objects_0.json-nft`
- Purpose: Minimal JSON fixture for object lifecycle testcase baseline (table creation presence).
- Important symbols/config: Only `table ip created_table`.
- Dependencies/integration role: Likely snapshot point in add/insert/delete workflow tests where final dump has only table scaffold.
- Risks/study notes: By itself it does not encode insert/delete operations; interpretation depends on external test driver steps.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0007add_insert_delete_objects_0.nft`
- Purpose: Empty table text representation matching lifecycle baseline dump.
- Important symbols/config: `table ip created_table {}`.
- Dependencies/integration role: Confirms printer behavior for empty table after object mutations.
- Risks/study notes: Low coverage fixture; useful mainly as state checkpoint, not feature-depth test.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0008rule_position_handle_0.json-nft`
- Purpose: JSON fixture for multi-rule ordering/handle-related dump behavior.
- Important symbols/config: `table inet test`, `chain c`, two rules in order: `tcp dport 22 accept` then `tcp dport 80 accept`; all handles normalized to `0`.
- Dependencies/integration role: Validates deterministic rule sequence emission even when explicit runtime handles are not preserved in fixture.
- Risks/study notes: Since handles are not distinct, this cannot validate true handle identity, only positional output order.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/0008rule_position_handle_0.nft`
- Purpose: Text counterpart for rule ordering testcase.
- Important symbols/config: Chain `c` with two accept rules for ports 22 and 80 in fixed order.
- Dependencies/integration role: Oracle for printer ordering stability.
- Risks/study notes: Any reordering by optimizer/printer would change semantics in first-match contexts; this file helps catch that class of regression.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/netdev.json-nft`
- Purpose: JSON fixture ensuring `netdev` family table dumping is represented correctly.
- Important symbols/config: `table family netdev name test_table`.
- Dependencies/integration role: Coverage for non-`ip`/`inet` family serialization path.
- Risks/study notes: No chains/hooks/devices defined, so it validates family declaration only.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/netdev.nft`
- Purpose: nft text equivalent for basic `netdev` family table fixture.
- Important symbols/config: `table netdev test_table {}`.
- Dependencies/integration role: Confirms parser/printer support for `netdev` family keyword.
- Risks/study notes: Missing ingress chain/device binding means limited functional coverage.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/single_flag.json-nft`
- Purpose: JSON fixture for queue statement flags formatting/parsing.
- Important symbols/config: `table ip t`, `chain c`, rule with `queue` to range `1..10`, flags array `["bypass", "fanout"]`.
- Dependencies/integration role: Tests JSON representation of queue range plus multi-flag list normalization.
- Risks/study notes: Filename says `single_flag` but data includes two flags; likely testing historical edge in flag list handling.

### `sources/base-system/nftables/tests/shell/testcases/json/dumps/single_flag.nft`
- Purpose: Text form of queue flags/range testcase.
- Important symbols/config: `queue flags bypass,fanout to 1-10`.
- Dependencies/integration role: Printer reference for comma-separated flag rendering and range syntax.
- Risks/study notes: Flag ordering can matter for strict text comparisons even if semantically equivalent; this fixture fixes expected order.

