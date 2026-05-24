# Research: sources/base-system/nftables/tests/shell/testcases/json/0007add_insert_delete_objects_0

Source group: `group-004222-b16f7a0dec8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/json/0001set_statements_0`
- **Purpose:** Validates JSON parsing/execution for a rule that performs a `set` statement with inline per-element statement (`limit`) and `op: add`.
- **Important symbols/config:** `RULESET` JSON includes `table`, `set ssh_meter`, `chain testc`, and a `rule` matching `tcp dport 22` + `ct state new`, then `set` add of `ip saddr` with `limit rate 10 burst 5/second`, then `accept`.
- **Dependencies:** Requires JSON support (`NFT_TEST_HAVE_json`), shell harness variables (`$NFT`), kernel nftables features for sets/limits/conntrack.
- **Integration role:** Regression guard for JSON AST coverage of advanced statement embedding (`stmt` under `set` op), not just basic object creation.
- **Risks:** Heavy inline JSON is hard to diff; relies on successful load only (no explicit post-load assertion), so semantic misbehavior could pass if parser accepts but runtime differs.
- **Study notes:** This is a good reference for JSON encoding of dynamic set updates with attached rate-limiting logic.

### `sources/base-system/nftables/tests/shell/testcases/json/0002table_map_0`
- **Purpose:** Tests JSON creation of a `map` object carrying a statement payload (`counter` template).
- **Important symbols/config:** `map m` in table `t`, key type `ipv4_addr`, map value `"mark"`, `stmt` contains counter init.
- **Dependencies:** Requires JSON plus set-expression support (`NFT_TEST_HAVE_set_expr`).
- **Integration role:** Ensures JSON frontend can materialize map objects that include statement data, not only scalar map types.
- **Risks:** No verification via `list`; parser success is the only pass condition.
- **Study notes:** Demonstrates map JSON shape with `"map": "mark"` plus `"stmt"` array.

### `sources/base-system/nftables/tests/shell/testcases/json/0003json_schema_version_0`
- **Purpose:** Positive test for accepted JSON schema version.
- **Important symbols/config:** Minimal ruleset with only `{"metainfo":{"json_schema_version":1}}`.
- **Dependencies:** JSON-enabled nft binary.
- **Integration role:** Baseline compatibility check for schema gate in JSON loader.
- **Risks:** Minimal scope; does not test mixed valid schema + objects.
- **Study notes:** Useful as canonical “smallest valid schema header” fixture.

### `sources/base-system/nftables/tests/shell/testcases/json/0004json_schema_version_1`
- **Purpose:** Negative test ensuring unsupported schema version is rejected.
- **Important symbols/config:** Uses `json_schema_version: 999`; script expects command failure (`&& exit 1` pattern).
- **Dependencies:** JSON support and shell error handling.
- **Integration role:** Guards strict schema validation behavior in JSON parser.
- **Risks:** If parser starts tolerating unknown versions intentionally, this test becomes outdated.
- **Study notes:** Classic inverted expectation pattern: success path is command failure + `exit 0`.

### `sources/base-system/nftables/tests/shell/testcases/json/0005secmark_objref_0`
- **Purpose:** Validates JSON support for `secmark` object definitions and references in rules, plus ct/meta secmark propagation rules.
- **Important symbols/config:** Defines `secmark ssh_server` with SELinux context; chains `y`(input) and `z`(output); rules for new/established states with `mangle` between `ct secmark` and `meta secmark`.
- **Dependencies:** JSON + secmark feature (`NFT_TEST_HAVE_secmark`), conntrack, SELinux secmark-capable stack.
- **Integration role:** Exercises object-reference wiring (`{"secmark":"ssh_server"}`) and secmark data-path expressions in JSON frontend.
- **Risks:** Environment-dependent behavior (secmark/SELinux availability); no runtime packet-level assertion.
- **Study notes:** Good specimen for combined object creation + reference + stateful mangle expressions in one transaction.

### `sources/base-system/nftables/tests/shell/testcases/json/0006obj_comment_0`
- **Purpose:** Tests JSON object comment support on stateful objects (`counter`).
- **Important symbols/config:** `counter mycounter` includes `"comment": "my comment in counter"` with zeroed packet/byte fields.
- **Dependencies:** JSON + comment feature (`NFT_TEST_HAVE_comment`).
- **Integration role:** Ensures parser/serializer paths accept metadata fields on objects.
- **Risks:** Only creation tested; comment persistence/display not explicitly checked.
- **Study notes:** Minimal fixture for comment-capable object syntax.

### `sources/base-system/nftables/tests/shell/testcases/json/0007add_insert_delete_objects_0`
- **Purpose:** Broad CRUD/replace coverage for JSON command wrappers (`add`, `create`, `replace`, `delete`) across multiple nft object types.
- **Important symbols/config:** Sequential tests 1–14; uses here-doc JSON commands; verifies via `$NFT list*`, `grep`, and one full ruleset diff (`$DIFF -u`).
- **Dependencies:** JSON support, standard nft object support (table/chain/rule/set/counter/quota), harness vars `$NFT` and `$DIFF`, `sed` for handle extraction.
- **Integration role:** End-to-end behavioral regression for explicit JSON command API semantics, including idempotency distinction (`add` vs `create`) and handle-based `replace`/`delete rule`.
- **Risks:** Handle extraction regex may be output-format brittle; verification via text matching can break on formatting changes.
- **Study notes:** High-value integration test; also documents expected user-visible semantics for `create` failure on existing object.

### `sources/base-system/nftables/tests/shell/testcases/json/0008rule_position_handle_0`
- **Purpose:** Verifies rule positioning semantics with JSON `add`/`insert` and `handle`, including multi-command transaction behavior and implicit-format handle ignore behavior.
- **Important symbols/config:** Tests explicit ordering outcomes (`22,443,80` etc.), multiple operations in one `nftables` array, and implicit object form where `handle` should not position.
- **Dependencies:** JSON support, handle output via `$NFT -a`, `sed` parsing, `grep` ordering extraction.
- **Integration role:** Protects nuanced ordering contract between explicit commands and implicit rule declarations.
- **Risks:** Assumes stable insertion ordering within a transaction; if engine internals change ordering semantics, this may fail despite acceptable behavior change.
- **Study notes:** Important for understanding JSON transaction ordering and the explicit-vs-implicit command model.

### `sources/base-system/nftables/tests/shell/testcases/json/netdev`
- **Purpose:** Tests JSON creation of `netdev` family table/chain with ingress hook bound to a device.
- **Important symbols/config:** Creates dummy iface `d0`; JSON includes `flush ruleset`, `add table netdev test_table`, `add chain ... hook ingress ... dev d0`; conditional skip when `NFT_TEST_HAVE_json=n`.
- **Dependencies:** `ip` command with dummy module support, JSON support flag, nft netdev family support.
- **Integration role:** Ensures JSON frontend handles device-bound netdev chain attributes (`dev`) and ingress hook path.
- **Risks:** Host/kernel dependency on dummy interface and netdev hooks; partial skip logic can mask issues when JSON unavailable.
- **Study notes:** Includes proper cleanup trap pattern for interface lifecycle in tests.

### `sources/base-system/nftables/tests/shell/testcases/json/single_flag`
- **Purpose:** Round-trip/equivalence test for JSON `flags` encoding across many contexts, especially single-item scalar vs single-item array normalization.
- **Important symbols/config:** Helpers `json_sanitize`, `back_n_forth`, `json_equiv`; compares std syntax ↔ JSON syntax for table/set flags, fib flags, nat/log/synproxy/queue statement flags, synproxy object flags.
- **Dependencies:** JSON + table persist flag support, `diff`, `sed`, `$NFT`; stable output after sanitization of `metainfo` and `handle`.
- **Integration role:** Conformance test for parser flexibility and printer normalization rules for flag-valued fields.
- **Risks:** Textual diff sensitivity; relies on specific output tokenization (`"tcp sequence"` vs `"tcp options"` string forms).
- **Study notes:** Best coverage file for JSON canonicalization policy: accepts scalar or one-element array input, prints abbreviated form for singletons.

