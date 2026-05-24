# Research: sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/expr_evaluate_concat_empty_concat_key_assert

Source group: `group-004211-88c57fa59498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/Assertion__out_failed_assert`
- **Purpose:** Native-syntax bogon input intended to trigger parser/assertion-path failure handling.
- **Important symbols/config:** `table ip test-ip`, `quota htquota`, non-ASCII/garbled comment (`t�st5`), trailing `list ruleset` and `add rule t c counter`.
- **Dependencies:** Native nft script parser, quota object parsing, command sequencing.
- **Integration role:** Negative fixture in `bogons/nft-j-f` for robustness regression checks.
- **Risks:** Encoding handling and partially valid command stream could expose inconsistent error paths.
- **Study notes:** Verify expected failure point (quota/comment parse vs later command resolution).

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/binop_rhs_decode_error_crash`
- **Purpose:** Stress JSON expression decoder for malformed binary-op RHS trees.
- **Important symbols/config:** `match` on `meta oif == "lo"`; `mangle` `ct mark` value with nested `|` and `<<` plus an empty object `{}` in operands.
- **Dependencies:** JSON parser, expression AST builder, bitwise/binop decoder.
- **Integration role:** Crash-regression fixture for expression decode/evaluate pipeline.
- **Risks:** Null/invalid node in RHS may trigger dereference/assertion in binop evaluation.
- **Study notes:** Check operand arity/type validation for `<<` and handling of empty JSON objects in expr arrays.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/catchall_as_data_element_assert`
- **Purpose:** Validate rejection of catch-all token used as map data.
- **Important symbols/config:** Map `type: ipv4_addr`, `map: mark`, element `["1.2.3.4", "*"]`.
- **Dependencies:** Map element type checker, catch-all semantics for set/map elements.
- **Integration role:** Negative JSON fixture for map data validation.
- **Risks:** Confusing `*` as wildcard vs literal data may bypass type checks.
- **Study notes:** Compare catch-all acceptance rules for keys vs values in maps.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/concat_is_not_concat_assert`
- **Purpose:** Exercise malformed concat element handling with corrupted JSON fields.
- **Important symbols/config:** Broken keys (`ver`, `rame`, `le`, `he`), set `type` is 3-tuple, element `val.concat` contains only `"10.1.2.3"`.
- **Dependencies:** Lenient/strict JSON field decoding, concat arity/type validation.
- **Integration role:** Bogon fixture for parser and evaluator hardening.
- **Risks:** Partial key decoding plus invalid concat shape can desync internal object state.
- **Study notes:** Confirm behavior when unknown/misspelled keys coexist with structurally valid subtrees.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/constant_expr_alloc_assert`
- **Purpose:** Probe constant-expression allocation for malformed verdict map elements.
- **Important symbols/config:** Map `map: verdict`; `elem` contains only a `jump` object with empty `target`.
- **Dependencies:** Verdict object decoding, map element schema checks, constant expr allocator.
- **Integration role:** Negative regression input for map/verdict expression pipeline.
- **Risks:** Missing key/value structure and empty jump target can trip allocator/assert paths.
- **Study notes:** Validate required shape for verdict-map `elem` entries before allocation.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/ct_timeout_null_crash`
- **Purpose:** Test `ct timeout` object parsing with invalid protocol value.
- **Important symbols/config:** `ct timeout` object with `protocol: "Xcp"`, policy entries, then rule referencing `"cttime"`.
- **Dependencies:** Conntrack-timeout object parser, protocol enum resolution, rule reference binding.
- **Integration role:** Crash-regression fixture for ct-timeout creation + usage.
- **Risks:** Invalid protocol mapping may produce null internal proto and later crash on rule eval.
- **Study notes:** Check validation order: object creation should fail cleanly before rule linkage.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/dev_name_parser_overflow_crash`
- **Purpose:** Boundary/overflow testing for netdev chain `dev` name parsing.
- **Important symbols/config:** Multiple `netdev` chains; one very long interface name, one shorter boundary-looking name, mixed scalar/list `dev`, ingress and egress hooks.
- **Dependencies:** Interface-name length validation, netdev chain JSON decoding, netlink attribute packing.
- **Integration role:** Robustness fixture for device-name parser and serializer paths.
- **Risks:** Overlong names or mixed forms (`string` vs `array`) can cause buffer/length bugs.
- **Study notes:** Track max-ifname enforcement consistency across parser and netlink builder.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/expr_evaluate_concat_empty_concat_key_assert`
- **Purpose:** Validate handling of concat expressions when set type tuple is empty.
- **Important symbols/config:** Set `type: []`; element uses `concat: ["foo","bar"]`.
- **Dependencies:** Set type inference, concat evaluator, element/type compatibility checks.
- **Integration role:** Negative fixture for evaluator precondition checks.
- **Risks:** Empty type vector with non-empty concat can hit out-of-bounds/assert in tuple logic.
- **Study notes:** Ensure explicit guard for zero-length concat key/type metadata.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/flowtable-no-priority-crash`
- **Purpose:** Native-syntax test for incomplete flowtable definition.
- **Important symbols/config:** `flowtable ft1` with `devices = { lo }` but no explicit priority/hook fields.
- **Dependencies:** Flowtable syntax validator, defaulting rules for required attributes.
- **Integration role:** Bogon script for flowtable object validation.
- **Risks:** Missing mandatory attributes can leave partially initialized flowtable objects.
- **Study notes:** Confirm exact required fields and whether parser rejects before object creation.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/list_a_destroyed_table_crash`
- **Purpose:** Exercise table lifecycle/listing behavior across create/list/destroy sequence.
- **Important symbols/config:** `table t`, `list table t`, `destroy table t`.
- **Dependencies:** Table object lifecycle management, list command resolution in transaction context.
- **Integration role:** Minimal native fixture for stale-object/listing crash regression.
- **Risks:** Use-after-free/stale lookup if list/destroy ordering is mishandled internally.
- **Study notes:** Verify whether commands execute atomically or sequentially in this harness path.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/mnl_nft_dev_add_ifname_len_0_assert`
- **Purpose:** Probe zero-length interface name handling in netdev chain creation.
- **Important symbols/config:** `family: netdev`; chain has `dev: ""`; several intentionally malformed keys/values (`ha`, `le`, `dormy1`, `fi`).
- **Dependencies:** JSON parser tolerance, device-name validation, mnl/netlink message build path.
- **Integration role:** Assertion regression fixture aimed at `ifname` length checks.
- **Risks:** Empty string may bypass parser and fail later in netlink builder with assert.
- **Study notes:** Separate “bad key” failures from explicit zero-length `dev` failure to confirm target condition.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/null_ingress_type_crash`
- **Purpose:** Test netdev chain creation with missing base-chain attributes.
- **Important symbols/config:** `table netdev filter1`, `chain c` with `devices = { lo }` only.
- **Dependencies:** Base-chain validator (`type`, `hook`, `prio` expectations), netdev family semantics.
- **Integration role:** Negative native fixture for null ingress-type handling.
- **Risks:** Missing chain type/hook may lead to null accesses during chain initialization.
- **Study notes:** Confirm whether parser emits schema error vs runtime init failure.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/reject_stmt_with_no_expression_crash`
- **Purpose:** Validate reject-statement decoding when required expression fields are malformed/missing.
- **Important symbols/config:** Rule expr has `reject` with `type: "icmpv6"` and nonstandard `exprlimit` key.
- **Dependencies:** Reject stmt parser, reject type/code mapping, family/protocol validation.
- **Integration role:** Crash-regression fixture for reject statement normalization.
- **Risks:** Unknown field plus protocol/type mismatch can hit uninitialized expression paths.
- **Study notes:** Check strict unknown-key rejection and required-field enforcement in reject JSON schema.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/set_with_single_value_concat_assert`
- **Purpose:** Stress set element parsing for degenerate/empty concat-like element payload.
- **Important symbols/config:** Set `type: ["ifname"]`, `flags: ["interval"]`, `elem: [ [] ]`.
- **Dependencies:** Set element decoder, interval-set element validation, concat/singleton normalization.
- **Integration role:** Negative fixture for set element shape validation.
- **Risks:** Empty nested element can pass structural checks and fail during normalization.
- **Study notes:** Verify distinction between empty element, empty range, and valid singleton encoding.

### `sources/base-system/nftables/tests/shell/testcases/bogons/nft-j-f/unkown_stateful_statement_type_19_assert`
- **Purpose:** Test handling of unexpected stateful statement within map definition.
- **Important symbols/config:** Map `map: mark`; `stmt` contains `{ "notrack": null }`.
- **Dependencies:** Stateful statement decoder/dispatcher, map statement schema enforcement.
- **Integration role:** Bogon JSON fixture for unknown/invalid statement-type resilience.
- **Risks:** Unsupported stmt in this context can route to wrong enum/type handler and assert.
- **Study notes:** Confirm context rules for `stmt` inside map objects and graceful unknown-type errors.

