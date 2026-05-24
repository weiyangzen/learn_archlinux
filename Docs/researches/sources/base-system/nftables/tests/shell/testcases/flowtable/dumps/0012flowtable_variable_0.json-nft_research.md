# Research: sources/base-system/nftables/tests/shell/testcases/flowtable/dumps/0012flowtable_variable_0.json-nft

Source group: `group-004219-7e26a879e02b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `0001flowtable_0.json-nft`
- **Purpose:** Expected JSON dump for a basic `inet` flowtable setup plus a chain rule that offloads flows.
- **Important symbols/configuration:** `table t`, `chain c`, `flowtable f` (`hook: ingress`, `prio: 10`, `dev: lo`), rule expression `flow op add -> @f`.
- **Dependencies:** nft JSON schema v1 output format; flowtable support in `inet` family.
- **Integration role:** Validates parser/serializer round-trip for flowtable + flow statement in rules.
- **Risks:** Uses fixed `handle: 0` placeholders; test can be brittle if dump handle semantics change.
- **Study notes:** Confirms JSON encodes flow action as `expr[].flow` object.

### FILE: `0001flowtable_0.nft`
- **Purpose:** Human-readable ruleset equivalent of the above JSON.
- **Important symbols/configuration:** `hook ingress priority filter + 10`; `devices = { "lo" }`; chain rule `flow add @f`.
- **Dependencies:** nft CLI syntax for flowtable declaration and flow statement.
- **Integration role:** Baseline canonical text form for dump comparison.
- **Risks:** Priority textual alias (`filter + 10`) depends on parser normalization rules.
- **Study notes:** Good reference for minimal usable flowtable + consumer rule.

### FILE: `0002create_flowtable_0.json-nft`
- **Purpose:** Expected JSON after creating a standalone flowtable in `ip` family.
- **Important symbols/configuration:** `table ip t`, `flowtable f`, `hook ingress`, `prio 10`, `dev lo`.
- **Dependencies:** `ip` family flowtable support.
- **Integration role:** Tests creation path without chain/rule consumers.
- **Risks:** No rule references, so it does not validate in-use behavior.
- **Study notes:** Minimal object graph: metainfo -> table -> flowtable.

### FILE: `0002create_flowtable_0.nft`
- **Purpose:** Text dump for standalone flowtable creation.
- **Important symbols/configuration:** `flowtable f { hook ingress priority filter + 10; devices = { "lo" } }`.
- **Dependencies:** nft grammar for priority expression.
- **Integration role:** Text fixture for create-only scenario.
- **Risks:** Device list has one element; wildcard/multi-device not covered.
- **Study notes:** Contrast with case `0016` for multi-device syntax.

### FILE: `0003add_after_flush_0.json-nft`
- **Purpose:** Expected state after re-adding flowtable after flush.
- **Important symbols/configuration:** `table x`, `flowtable y`, `prio 0` (`filter` base), `dev lo`.
- **Dependencies:** Flush semantics preserving ability to recreate objects.
- **Integration role:** Regression check for lifecycle add-after-flush.
- **Risks:** Does not verify chain rule linkage after recreation.
- **Study notes:** `prio: 0` corresponds to plain `priority filter` in text form.

### FILE: `0003add_after_flush_0.nft`
- **Purpose:** Text equivalent for add-after-flush scenario.
- **Important symbols/configuration:** `hook ingress priority filter`; `devices = { "lo" }`.
- **Dependencies:** Parser default priority mapping.
- **Integration role:** Confirms recreated flowtable appears as normal declaration.
- **Risks:** No counter/flags to prove full attribute persistence beyond basics.
- **Study notes:** Good comparison against create-only and delete-after-add cases.

### FILE: `0004delete_after_add_0.json-nft`
- **Purpose:** Expected JSON after adding then deleting flowtable (table remains).
- **Important symbols/configuration:** Only `table ip x` present.
- **Dependencies:** Delete operation cleanup.
- **Integration role:** Verifies object removal from dump graph.
- **Risks:** Absence-only assertion can miss leaked hidden state not dumped.
- **Study notes:** Typical negative-state fixture (emptied table).

### FILE: `0004delete_after_add_0.nft`
- **Purpose:** Text dump after delete-after-add.
- **Important symbols/configuration:** Empty table block `table ip x {}`.
- **Dependencies:** nft dump formatting for empty containers.
- **Integration role:** Confirms no residual flowtable syntax remains.
- **Risks:** Formatting-only changes in upstream could break textual diff tests.
- **Study notes:** Matches JSON absence pattern exactly.

### FILE: `0005delete_in_use_1.json-nft`
- **Purpose:** Expected state where flowtable is still present because it is referenced by a rule.
- **Important symbols/configuration:** `table x`, `chain x`, `flowtable y`, rule `flow add @y`.
- **Dependencies:** Reference tracking / in-use protections.
- **Integration role:** Regression for delete-while-referenced behavior.
- **Risks:** Fixture only shows surviving state, not explicit error code/message path.
- **Study notes:** Important lifecycle invariant: referenced flowtable persists.

### FILE: `0005delete_in_use_1.nft`
- **Purpose:** Text representation of in-use flowtable scenario.
- **Important symbols/configuration:** Flowtable declaration + chain rule `flow add @y`.
- **Dependencies:** Same-table chain and flowtable linkage.
- **Integration role:** Human-readable counterpart for in-use delete test.
- **Risks:** Chain named same as table (`x`) could be confusing in manual review.
- **Study notes:** Useful for tracing dependency direction: rule -> flowtable.

### FILE: `0006segfault_0.json-nft`
- **Purpose:** Post-condition dump for a segfault-regression case (should remain stable/empty aside from table).
- **Important symbols/configuration:** Only `table ip t`.
- **Dependencies:** Robust error handling in parser/executor.
- **Integration role:** Verifies operation sequence does not corrupt ruleset.
- **Risks:** Silent failure could still pass if expected result is generic empty table.
- **Study notes:** Name suggests historical crash regression, but fixture captures safe end-state only.

### FILE: `0006segfault_0.nft`
- **Purpose:** Text dump for segfault regression end-state.
- **Important symbols/configuration:** Empty `table ip t`.
- **Dependencies:** Stable dumper after invalid/edge operations.
- **Integration role:** Confirms no phantom objects created.
- **Risks:** Weak observability into intermediate failure path.
- **Study notes:** Pair with test driver script to understand trigger sequence.

### FILE: `0007prio_0.json-nft`
- **Purpose:** Expected state for invalid/handled priority case leaving no flowtable.
- **Important symbols/configuration:** Only `table ip t`.
- **Dependencies:** Priority validation logic.
- **Integration role:** Negative test assertion: bad prio path should not persist flowtable.
- **Risks:** Without stderr assertions, reason for absence can be ambiguous.
- **Study notes:** Case name implies first priority boundary scenario.

### FILE: `0007prio_0.nft`
- **Purpose:** Text dump for priority test case `0`.
- **Important symbols/configuration:** Empty table.
- **Dependencies:** Parser/semantic checks for priority expressions.
- **Integration role:** Confirms no accepted declaration from tested input.
- **Risks:** Same output shape as unrelated failures.
- **Study notes:** Must read testcase command file to know exact invalid input.

### FILE: `0008prio_1.json-nft`
- **Purpose:** Expected state for second priority edge case.
- **Important symbols/configuration:** Only `table ip t`.
- **Dependencies:** Priority range/alias handling.
- **Integration role:** Companion negative/edge test for priority behavior.
- **Risks:** Duplicate-looking fixture may mask distinct failure mode unless paired with driver.
- **Study notes:** Compare with `0007` in script-level expected return code.

### FILE: `0008prio_1.nft`
- **Purpose:** Text output for priority case `1`.
- **Important symbols/configuration:** Empty `table ip t`.
- **Dependencies:** Same as above.
- **Integration role:** Ensures no persistent flowtable after tested operation.
- **Risks:** Low diagnostic richness from dump alone.
- **Study notes:** Serves as stability checkpoint, not semantic explanation.

### FILE: `0009deleteafterflush_0.json-nft`
- **Purpose:** State after delete-after-flush sequence preserving only table and chain.
- **Important symbols/configuration:** `table x`, `chain y`; no flowtable/rules.
- **Dependencies:** Flush/delete ordering semantics.
- **Integration role:** Regression for idempotent cleanup after flush.
- **Risks:** Does not verify whether delete targeted by handle/name correctly before flush.
- **Study notes:** Useful lifecycle case: chain survives while flowtable removed.

### FILE: `0009deleteafterflush_0.nft`
- **Purpose:** Text equivalent for delete-after-flush.
- **Important symbols/configuration:** Empty chain block inside `table ip x`.
- **Dependencies:** Chain declaration persistence.
- **Integration role:** Confirms selective cleanup.
- **Risks:** Empty chain could hide missing expected chain attributes if any were intended.
- **Study notes:** Distinguishes from fully empty table cases.

### FILE: `0010delete_handle_0.json-nft`
- **Purpose:** Expected state after deletion by handle.
- **Important symbols/configuration:** Only `table inet t`.
- **Dependencies:** Handle-based deletion path.
- **Integration role:** Verifies targeted object removal using numeric handles.
- **Risks:** All handles shown as `0` in fixture reduce realism of true runtime handle values.
- **Study notes:** Helps ensure handle API path maps to same final state as name deletion.

### FILE: `0010delete_handle_0.nft`
- **Purpose:** Text dump for delete-by-handle test.
- **Important symbols/configuration:** Empty `inet` table.
- **Dependencies:** Equivalent semantic deletion reflected in text output.
- **Integration role:** Round-trip check for handle deletion scenario.
- **Risks:** No surviving identifiers to prove exact target correctness beyond emptiness.
- **Study notes:** Complements JSON fixture for dual output format validation.

### FILE: `0011deleteafterflush_0.json-nft`
- **Purpose:** Another delete-after-flush lifecycle case with surviving chain.
- **Important symbols/configuration:** `table x`, `chain y`.
- **Dependencies:** Correct ordering and idempotency of flush/delete operations.
- **Integration role:** Likely variant regression (different command path) producing same stable end-state.
- **Risks:** Near-duplicate expected output may permit unnoticed behavioral divergence upstream.
- **Study notes:** Need testcase script diff vs `0009` to understand why both exist.

### FILE: `0011deleteafterflush_0.nft`
- **Purpose:** Text dump for second delete-after-flush variant.
- **Important symbols/configuration:** Empty chain `y` remains.
- **Dependencies:** Chain object retention behavior.
- **Integration role:** Ensures parser/dumper consistency for this variant.
- **Risks:** Ambiguous without command trace; same textual shape as `0009`.
- **Study notes:** Treat as regression guard for a specific historical bug path.

### FILE: `0012flowtable_variable_0.json-nft`
- **Purpose:** Expected JSON for multiple tables each with similarly patterned flowtable names.
- **Important symbols/configuration:** Tables `filter1..filter4`; flowtables `Main_ft1..Main_ft4`; each `hook ingress`, `prio 0`, `dev lo`.
- **Dependencies:** Variable/name expansion logic in test driver; multi-table object creation.
- **Integration role:** Validates repeated declarations and unique symbol binding across tables.
- **Risks:** JSON lacks `counter` attribute present in `.nft`, suggesting either omitted dump field or normalization gap.
- **Study notes:** Strong case for checking feature parity between text and JSON exporters.

### FILE: `0012flowtable_variable_0.nft`
- **Purpose:** Text ruleset with four near-identical flowtable declarations using variable-like naming pattern.
- **Important symbols/configuration:** Each flowtable includes `counter` plus `devices = { "lo" }`.
- **Dependencies:** Flowtable `counter` option support and multi-table syntax.
- **Integration role:** Stress test for repeated templated declarations.
- **Risks:** Potential mismatch with JSON dump fields (counter not represented there).
- **Study notes:** Good reference for bulk generation behavior in shell tests.

### FILE: `0013addafterdelete_0.json-nft`
- **Purpose:** Expected state after delete then add flowtable, ensuring recreation works.
- **Important symbols/configuration:** `table inet filter`; flowtable `f` with `prio -1`, `hook ingress`, `dev lo`.
- **Dependencies:** Negative priority handling (`filter - 1` mapping).
- **Integration role:** Lifecycle regression on re-add after prior deletion.
- **Risks:** No chain/rule consumer, so only creation state is verified.
- **Study notes:** Confirms JSON encodes resolved numeric priority.

### FILE: `0013addafterdelete_0.nft`
- **Purpose:** Text form of add-after-delete with negative offset priority.
- **Important symbols/configuration:** `priority filter - 1`.
- **Dependencies:** Arithmetic priority syntax parsing.
- **Integration role:** Ensures textual canonicalization of negative priority declarations.
- **Risks:** Priority alias semantics could shift across kernel/nft versions.
- **Study notes:** Compare with `0001/0002` positive priority offset representation.

### FILE: `0014addafterdelete_0.json-nft`
- **Purpose:** Extended add-after-delete case including chain hook and rule using flowtable plus counter.
- **Important symbols/configuration:** Chain `y` (`type filter`, `hook forward`, `policy accept`), flowtable `f` (`prio -1`), rule expr: `flow add @f` + explicit `counter packets 0 bytes 0`.
- **Dependencies:** Cross-object integration: chain lifecycle, flow action, counter serialization.
- **Integration role:** Validates end-to-end wiring of recreated flowtable into active forwarding chain.
- **Risks:** Counter starts at zero, so traffic behavior is not validated by fixture alone.
- **Study notes:** Most complete integration snapshot in this group.

### FILE: `0014addafterdelete_0.nft`
- **Purpose:** Text counterpart of integrated chain+flowtable scenario.
- **Important symbols/configuration:** Flowtable has `counter`; chain declaration includes hook/policy; rule `flow add @f counter packets 0 bytes 0`.
- **Dependencies:** Combined syntax for action chaining in one rule.
- **Integration role:** Canonical readable example of forwarding offload pipeline.
- **Risks:** Tight formatting/ordering expectations may be sensitive to dumper changes.
- **Study notes:** Useful exemplar for writing complex flowtable rulesets.

### FILE: `0015destroy_0.json-nft`
- **Purpose:** Expected post-destroy state where only table remains.
- **Important symbols/configuration:** Single `table ip t`.
- **Dependencies:** Destroy/teardown path for flowtable objects.
- **Integration role:** Confirms cleanup completeness for destroy operation.
- **Risks:** End-state identical to many negative tests; requires harness context for meaning.
- **Study notes:** Another lifecycle stability fixture.

### FILE: `0015destroy_0.nft`
- **Purpose:** Text dump for destroy regression.
- **Important symbols/configuration:** Empty table block.
- **Dependencies:** Dumper behavior with no children.
- **Integration role:** Verifies textual output after teardown.
- **Risks:** Limited diagnostic detail.
- **Study notes:** Pair with test command expected return code for full interpretation.

### FILE: `0016name_based_hook_0.json-nft`
- **Purpose:** Expected JSON for name-based/multi-device flowtable hook binding.
- **Important symbols/configuration:** Flowtable `ft` with `dev: ["foo*", "lo"]`, `hook ingress`, `prio 0`.
- **Dependencies:** Device name pattern/wildcard support in flowtable device lists.
- **Integration role:** Tests serialization of device arrays including wildcard-like token.
- **Risks:** Pattern semantics (`foo*`) may be environment/kernel dependent.
- **Study notes:** Only fixture here showing multi-device JSON array form.

### FILE: `0016name_based_hook_0.nft`
- **Purpose:** Text form for name-based hook/device matching scenario.
- **Important symbols/configuration:** `devices = { "foo*", "lo" }`; `priority filter`.
- **Dependencies:** nft set-like device list parsing with quoted patterns.
- **Integration role:** Validates CLI syntax and dump normalization for patterned interface names.
- **Risks:** Quoting/escaping behavior can differ if parser rules evolve.
- **Study notes:** Good reference for wildcard-capable device declarations in flowtables.

