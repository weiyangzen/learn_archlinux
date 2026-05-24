# Research: sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0007action_object_set_segfault_1.json-nft

Source group: `group-004231-6053b60b8881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0001define_slash_0.json-nft`
- **Purpose/role:** Minimal JSON dump fixture (metainfo only), likely for a failed/empty ruleset case around `define` handling.
- **Symbols/config:** `json_schema_version: 1`, placeholder `VERSION`/`RELEASE_NAME`; no tables/chains/rules.
- **Deps/integration/risk/study:** Consumed by nftables shell test diffing; risk is false positives if harness expects objects beyond metainfo. Study as baseline “empty dump” shape.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0001define_slash_0.nft`
- **Purpose/role:** Empty textual ruleset counterpart to `0001...json-nft`.
- **Symbols/config:** No declarations.
- **Deps/integration/risk/study:** Tests parser/listing behavior with empty output; risk is ambiguity between “empty valid output” vs “parse failed and emitted nothing”.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0002rollback_rule_0.json-nft`
- **Purpose/role:** Canonical JSON of a small `ip` table with set + multiple rules, likely validating rollback safety on rule operations.
- **Symbols/config:** `table t`, `chain c`, `chain other`, set `t` (`ipv4_addr`), matches on `ct state`, `tcp dport` set, `ip saddr @t`, `jump other`.
- **Deps/integration/risk/study:** Exercises parser→AST→JSON serializer and ordering stability; risk is rule ordering/normalization regressions.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0002rollback_rule_0.nft`
- **Purpose/role:** Human-readable ruleset equivalent of `0002...json-nft`.
- **Symbols/config:** Same objects and rule sequence in nft syntax.
- **Deps/integration/risk/study:** Round-trip fidelity fixture; study correspondence of JSON `expr` arrays to compact nft rule lines.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0003rollback_jump_0.json-nft`
- **Purpose/role:** Same structural dump as `0002`, likely isolating rollback behavior for `jump`.
- **Symbols/config:** `jump target: other` plus same preceding set/matches.
- **Deps/integration/risk/study:** Integration point is jump target resolution during transactions; risk is broken rollback when chain references exist.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0003rollback_jump_0.nft`
- **Purpose/role:** nft text golden for rollback/jump scenario.
- **Symbols/config:** `jump other` in chain `c`.
- **Deps/integration/risk/study:** Validates textual dump remains stable for cross-chain control flow.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0004rollback_set_0.json-nft`
- **Purpose/role:** Same concrete ruleset, likely targeting rollback around set object/rule coupling.
- **Symbols/config:** Named set `t` referenced by `ip saddr @t`.
- **Deps/integration/risk/study:** Dependencies include set lifecycle and reference tracking; risk is dangling refs after partial rollback.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0004rollback_set_0.nft`
- **Purpose/role:** Text counterpart for rollback-set test.
- **Symbols/config:** Set declaration + reference rule.
- **Deps/integration/risk/study:** Useful for checking declaration-before-use in dump output ordering.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0005rollback_map_0.json-nft`
- **Purpose/role:** Despite filename, fixture content matches rollback baseline ruleset (no explicit map object).
- **Symbols/config:** Same table/chains/set/rules as 0002–0004.
- **Deps/integration/risk/study:** Risk is test-name/content drift; study harness to confirm this is intentional regression coverage.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0005rollback_map_0.nft`
- **Purpose/role:** Text golden matching `0005...json-nft`.
- **Symbols/config:** No map syntax present.
- **Deps/integration/risk/study:** Potential maintenance risk from misleading filename; worth checking upstream testcase input.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0006action_object_0.json-nft`
- **Purpose/role:** Metainfo-only output for action object testcase, likely expecting no persistent ruleset.
- **Symbols/config:** Only metainfo.
- **Deps/integration/risk/study:** Guards against crashes/garbage output in unsupported/invalid action-object path.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0006action_object_0.nft`
- **Purpose/role:** Empty nft output partner for `0006`.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Distinguishes “no rules emitted” behavior from syntax generation regressions.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0007action_object_set_segfault_1.json-nft`
- **Purpose/role:** Crash-regression style fixture (name mentions segfault), expecting empty-safe JSON.
- **Symbols/config:** Metainfo only.
- **Deps/integration/risk/study:** Integration risk area is action object + set handling robustness.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0007action_object_set_segfault_1.nft`
- **Purpose/role:** Empty textual output for segfault regression test.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Useful sentinel: any non-empty output might indicate parser behavior shift.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0008split_tables_0.json-nft`
- **Purpose/role:** Tests chain/hook split behavior in one `inet filter` table.
- **Symbols/config:** Two base chains on same hook (`input`) with different priority (`0` and `1`), rule in `ssh` chain.
- **Deps/integration/risk/study:** Validates priority encoding and stable chain serialization order.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0008split_tables_0.nft`
- **Purpose/role:** nft syntax rendering of split-chain priorities.
- **Symbols/config:** `priority filter` and `priority filter + 1`.
- **Deps/integration/risk/study:** Watch normalization between numeric and symbolic priorities.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0009variable_0.json-nft`
- **Purpose/role:** Fixture for concatenated set elements (`ipv4_addr` + `inet_service`).
- **Symbols/config:** Set `concat-set-variable` with two `concat` tuples.
- **Deps/integration/risk/study:** Tests concat type inference and tuple serialization.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0009variable_0.nft`
- **Purpose/role:** Text form of concat-type set.
- **Symbols/config:** `type ipv4_addr . inet_service`, multi-line `elements`.
- **Deps/integration/risk/study:** Good reference for canonical formatting of concatenation sets.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0010variable_0.json-nft`
- **Purpose/role:** Simple named set fixture for variable expansion behavior.
- **Symbols/config:** `inet filter` table, set `whitelist_v4` with one IPv4 element.
- **Deps/integration/risk/study:** Baseline for set declaration/listing paths.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0010variable_0.nft`
- **Purpose/role:** nft equivalent of simple whitelist set.
- **Symbols/config:** `type ipv4_addr`, one element.
- **Deps/integration/risk/study:** Useful minimal reproducible for set parsing.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0011manydefines_0.nodump`
- **Purpose/role:** Explicit “no dump expected” marker fixture.
- **Symbols/config:** Empty file with `.nodump` extension.
- **Deps/integration/risk/study:** Harness likely branches on extension; risk if test runner ignores `.nodump`.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0012different_defines_0.json-nft`
- **Purpose/role:** Broad coverage fixture for many expression forms and define substitutions.
- **Symbols/config:** Meta/iif/oif matches, ct state variants, IPv4/IPv6 payload matches, `vmap`, concat keys, ranges, queue actions (`bypass`, `fanout`, `symhash`, `jhash`).
- **Deps/integration/risk/study:** High-value integration test across parser, normalizer, and JSON schema; biggest risk is subtle representation drift for complex queue/hash/vmap expressions.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0012different_defines_0.nft`
- **Purpose/role:** Dense nft syntax source for the complex JSON above.
- **Symbols/config:** Single chain with many rule variants in compact form.
- **Deps/integration/risk/study:** Excellent study specimen for nft DSL idioms and their JSON lowering.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0013defines_1.json-nft`
- **Purpose/role:** Metainfo-only expected output for a defines-negative/empty case.
- **Symbols/config:** No objects beyond metainfo.
- **Deps/integration/risk/study:** Guards define-resolution failure paths.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0013defines_1.nft`
- **Purpose/role:** Empty text counterpart.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Should remain empty unless parser behavior changes.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0014defines_1.json-nft`
- **Purpose/role:** Another empty-output define fixture (variant case).
- **Symbols/config:** Metainfo only.
- **Deps/integration/risk/study:** Likely checks deterministic handling across define syntaxes.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0014defines_1.nft`
- **Purpose/role:** Empty nft counterpart.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Negative baseline.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0015defines_1.json-nft`
- **Purpose/role:** Third metainfo-only define case.
- **Symbols/config:** Metainfo only.
- **Deps/integration/risk/study:** Helps detect regressions in edge-case define expansion branches.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0015defines_1.nft`
- **Purpose/role:** Empty textual result for `0015`.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Same no-output expectation.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0016redefines_1.json-nft`
- **Purpose/role:** Tests redefine behavior by emitting two similar `ip saddr { ... }` rules with different sets.
- **Symbols/config:** Table `x`, chain `y`, two rules with distinct literal IPv4 sets.
- **Deps/integration/risk/study:** Validates symbol shadowing/rebinding doesn’t collapse rules.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0016redefines_1.nft`
- **Purpose/role:** Text rendering of redefine outcome.
- **Symbols/config:** Back-to-back `ip saddr` set matches.
- **Deps/integration/risk/study:** Risk area is accidental de-duplication by optimizer.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0017ct_timeout_obj_0.json-nft`
- **Purpose/role:** Conntrack timeout object declaration + application rule.
- **Symbols/config:** `ct timeout cttime` policy (`established:123`, `close:12` seconds), rule sets `ct timeout`.
- **Deps/integration/risk/study:** Depends on ct object subsystem; verify time-unit conversion consistency.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0017ct_timeout_obj_0.nft`
- **Purpose/role:** nft form of ct-timeout object usage.
- **Symbols/config:** `policy = { established : 2m3s, close : 12s }`, `ct timeout set "cttime"`.
- **Deps/integration/risk/study:** Good study for numeric seconds ↔ humanized duration formatting.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0018ct_expectation_obj_0.json-nft`
- **Purpose/role:** Conntrack expectation object declaration + set rule.
- **Symbols/config:** `protocol tcp`, `dport 9876`, `timeout 60000`, `size 12`, `l3proto ip`.
- **Deps/integration/risk/study:** Sensitive to timeout unit mapping and object reference emission.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0018ct_expectation_obj_0.nft`
- **Purpose/role:** Text equivalent for ct expectation object.
- **Symbols/config:** `timeout 1m` and `ct expectation set "ctexpect"`.
- **Deps/integration/risk/study:** Another conversion checkpoint (ms-like JSON value vs rendered duration).

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0018jump_variable_0.json-nft`
- **Purpose/role:** Variable/jump resolution with two chains and one jump.
- **Symbols/config:** Table `foo`, chains `bar` and `ber`, rule `jump ber`.
- **Deps/integration/risk/study:** Validates chain-name substitution and reference resolution.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0018jump_variable_0.nft`
- **Purpose/role:** nft textual form of jump-variable success case.
- **Symbols/config:** Simple jump and empty target chain.
- **Deps/integration/risk/study:** Baseline for control-flow target lookup.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0019jump_variable_1.json-nft`
- **Purpose/role:** Metainfo-only likely failure/negative jump-variable case.
- **Symbols/config:** No tables/chains.
- **Deps/integration/risk/study:** Ensures broken variable/jump input does not leak partial state.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0019jump_variable_1.nft`
- **Purpose/role:** Empty textual result for negative jump-variable case.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Should stay empty in strict-failure mode.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0020jump_variable_1.json-nft`
- **Purpose/role:** Another metainfo-only variant of jump-variable negative fixture.
- **Symbols/config:** Metainfo only.
- **Deps/integration/risk/study:** Redundant-by-design cases often catch parser mode differences.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0020jump_variable_1.nft`
- **Purpose/role:** Empty nft output partner.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Confirms no textual artifacts on failure path.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0021list_ruleset_0.json-nft`
- **Purpose/role:** Minimal base-chain listing fixture.
- **Symbols/config:** `ip filter` table with `prerouting` chain, `prio -50`, `policy accept`.
- **Deps/integration/risk/study:** Verifies list ruleset emission for hook/priority/policy fields.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0021list_ruleset_0.nft`
- **Purpose/role:** Text rendering of minimal prerouting chain.
- **Symbols/config:** `priority -50`.
- **Deps/integration/risk/study:** Checks numeric priority preservation instead of symbolic aliasing.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0022variables_0.json-nft`
- **Purpose/role:** Dynamic set operations test (`add`, `update timeout`, membership match).
- **Symbols/config:** Set `y` (`dynamic`,`timeout`, `size 65535`), chain `z` on input hook, three rules covering add/update/match.
- **Deps/integration/risk/study:** Integration with runtime set statements; risk in nested `elem` JSON shape compatibility.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0022variables_0.nft`
- **Purpose/role:** nft syntax counterpart for dynamic set lifecycle operations.
- **Symbols/config:** `add @y { ip saddr }`, `update @y { ip saddr timeout 30s }`.
- **Deps/integration/risk/study:** Study canonical syntax for stateful dynamic set updates.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0023check_1.json-nft`
- **Purpose/role:** Simple “check” fixture with table + base chain only.
- **Symbols/config:** `prerouting` filter chain, priority `0`, accept policy.
- **Deps/integration/risk/study:** Likely parser validation case without rules.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0023check_1.nft`
- **Purpose/role:** Text form of base chain check case.
- **Symbols/config:** `priority filter` symbolic alias for `0`.
- **Deps/integration/risk/study:** Helps verify symbolic priority rendering behavior.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0024priority_0.json-nft`
- **Purpose/role:** Priority aliasing + `numgen`/`map` mangle expression coverage.
- **Symbols/config:** `prerouting` prio `-100`, `postrouting` prio `100`; rule sets `ip daddr` via `numgen inc mod 16` map ranges.
- **Deps/integration/risk/study:** Exercises numeric↔symbolic priority mapping and map-of-range serialization.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0024priority_0.nft`
- **Purpose/role:** nft output using aliases `dstnat` and `srcnat`.
- **Symbols/config:** `priority dstnat/srcnat`, `numgen ... map { 0-7 : ..., 8-15 : ... }`.
- **Deps/integration/risk/study:** Risk is alias drift if internal constants change.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0025empty_dynset_0.json-nft`
- **Purpose/role:** Dynamic set fixture with populated and empty dynamic sets, including per-element `counter`/`limit`.
- **Symbols/config:** Sets `inflows`, `inflows6` (empty), `inflows_ratelimit`; concat key types across addr/port/ifname tuples.
- **Deps/integration/risk/study:** Tests optional `elem` presence and stateful element attributes serialization.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0025empty_dynset_0.nft`
- **Purpose/role:** Text equivalent for dynamic tuple sets and ratelimited element metadata.
- **Symbols/config:** Concat type declarations, `flags dynamic`, element with `limit rate ... burst ... counter`.
- **Deps/integration/risk/study:** Good reference for syntax of element-level limit/counter in sets.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0026listing_0.json-nft`
- **Purpose/role:** Minimal listing case with one accept rule using port set literal.
- **Symbols/config:** `table A`, `chain B`, rule `tcp dport {1,2} accept`.
- **Deps/integration/risk/study:** Baseline for small set-literal rule serialization.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0026listing_0.nft`
- **Purpose/role:** Text partner for `0026`.
- **Symbols/config:** Compact rule with set literal + verdict.
- **Deps/integration/risk/study:** Checks formatting of small unordered literals.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0027split_chains_0.json-nft`
- **Purpose/role:** Chain split ordering with one regular chain and one hooked input chain jumping to it.
- **Symbols/config:** `chain x` (regular), `chain input` (base), `jump x`.
- **Deps/integration/risk/study:** Ensures dump includes non-hook chains and maintains valid reference order.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0027split_chains_0.nft`
- **Purpose/role:** nft rendering of split chain/jump setup.
- **Symbols/config:** Empty chain body for `x`, jump in `input`.
- **Deps/integration/risk/study:** Good for verifying empty-chain pretty-printing.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0028variable_cmdline_0.json-nft`
- **Purpose/role:** Command-line variable expansion fixture resulting in expanded set elements.
- **Symbols/config:** Set `whitelist_v4` with five IPv4 elements.
- **Deps/integration/risk/study:** Tests that variable substitution resolves before JSON dump.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0028variable_cmdline_0.nft`
- **Purpose/role:** Text version of expanded whitelist.
- **Symbols/config:** Multi-line element formatting.
- **Deps/integration/risk/study:** Useful for line-wrap/pretty-printer stability checks.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0029split_file_0.json-nft`
- **Purpose/role:** Cross-object assembly case (set + chain + rule), likely from split input files.
- **Symbols/config:** `whitelist_v4` set, `prerouting` base chain, rule `ip daddr @whitelist_v4`.
- **Deps/integration/risk/study:** Validates linker-like merge of declarations from multiple sources.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0029split_file_0.nft`
- **Purpose/role:** Textual canonicalized merged ruleset.
- **Symbols/config:** Set declared before chain/rule.
- **Deps/integration/risk/study:** Ordering is key integration concern for split-file inputs.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0030variable_reuse_0.json-nft`
- **Purpose/role:** Variable reuse case where one literal (`1.1.1.1`) appears in multiple sets.
- **Symbols/config:** Sets `y` and `z` under table `x` with overlapping members.
- **Deps/integration/risk/study:** Ensures reuse does not alias unintended shared state in output.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0030variable_reuse_0.nft`
- **Purpose/role:** nft form of variable reuse output.
- **Symbols/config:** Two independent set declarations.
- **Deps/integration/risk/study:** Watch for accidental dedup/merge by formatter or optimizer.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0031vmap_string_0.json-nft`
- **Purpose/role:** Metainfo-only fixture for `vmap`+string edge case (likely negative/unsupported input).
- **Symbols/config:** No ruleset objects.
- **Deps/integration/risk/study:** Sentinel for parser robustness around string verdict maps.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0031vmap_string_0.nft`
- **Purpose/role:** Empty text counterpart.
- **Symbols/config:** None.
- **Deps/integration/risk/study:** Any non-empty output likely indicates behavior drift.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0032pknock_0.json-nft`
- **Purpose/role:** Full port-knocking state machine using dynamic timeout sets and staged tuple checks.
- **Symbols/config:** Table `portknock`, sets `clients_ipv4` and `candidates_ipv4`, sequence ports `10001..10005`, timeout progression, final SSH allow and reject logic.
- **Deps/integration/risk/study:** High integration complexity (stateful set ops, concat keys, logging, ct state); risk in rule order or timeout semantics breaking workflow.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/0032pknock_0.nft`
- **Purpose/role:** Readable implementation of the same port-knock policy.
- **Symbols/config:** `priority filter - 10`, chained `add @candidates_ipv4`, `add @clients_ipv4 { ip saddr timeout 10m }`, SSH accept/reject.
- **Deps/integration/risk/study:** Strong study example for advanced dynamic-set firewall patterns.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/map_ratelimit_mark.json-nft`
- **Purpose/role:** Dynamic map update from source IP to packet mark with embedded rate limit statement.
- **Symbols/config:** Map `m` type `ipv4_addr : mark`, `dynamic+timeout`, rule `map op add` with `limit rate 1/s burst 1`.
- **Deps/integration/risk/study:** Tests uncommon JSON shape (`map` stmt with `stmt` list); risk in serializer compatibility.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/map_ratelimit_mark.nft`
- **Purpose/role:** nft syntax form of dynamic map ratelimit+mark insertion.
- **Symbols/config:** `add @m { ip saddr limit rate ... : meta mark }`.
- **Deps/integration/risk/study:** Good reference for inline stateful statements inside map element creation.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/named_set_as_protocol_dep.json-nft`
- **Purpose/role:** Tests `typeof` named set derived from protocol meta key and used in tproxy rule.
- **Symbols/config:** Set `protos` typed from `meta l4proto`, elements `{tcp,udp}`, rule `meta l4proto @protos` then `tproxy port 1088`.
- **Deps/integration/risk/study:** Covers type-dependent sets and dependency resolution between match and transport action.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/named_set_as_protocol_dep.nft`
- **Purpose/role:** nft rendering for protocol-dependent named set.
- **Symbols/config:** `typeof meta l4proto`, `tproxy to :1088`, chain priority `mangle`.
- **Deps/integration/risk/study:** Useful to study `typeof` usage in practical match/action pipelines.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/nfqueue.nft`
- **Purpose/role:** Fixture showing queue-id selection via concatenated-key map lookup.
- **Symbols/config:** Map `get_queue_id` of `ip saddr . ip daddr . tcp dport : queue`, rule queues with `flags bypass` to mapped queue.
- **Deps/integration/risk/study:** No JSON twin here; likely input-side sample for queue map semantics.

### FILE: `sources/base-system/nftables/tests/shell/testcases/nft-f/dumps/sample-ruleset.nft`
- **Purpose/role:** Large realistic policy sample covering filter/mangle/nat hooks, maps, dynamic sets, vmap/jump/goto, logging, blacklist and service rules.
- **Symbols/config:** Key building blocks: interface→verdict maps (`if_input/forward/output`), blacklist sets (v4/v6 interval), dynamic limit sets, many base/user chains, `fib`, `ct state vmap`, inline chains, NAT `masquerade`.
- **Deps/integration/risk/study:** Integration stress fixture for parser and formatter breadth; major risks are semantic drift in complex control flow and protocol-specific edge cases. Best used as a comprehensive study corpus for nft idioms and cross-hook architecture.

