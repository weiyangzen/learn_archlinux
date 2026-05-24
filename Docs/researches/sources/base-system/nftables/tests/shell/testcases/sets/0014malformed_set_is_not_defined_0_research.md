# Research: sources/base-system/nftables/tests/shell/testcases/sets/0014malformed_set_is_not_defined_0

Source group: `group-004246-f52b93d58724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/sets/0001named_interval_0`
- Purpose/integration: Baseline positive test for named interval sets across multiple dtypes and rule references in one `inet` table.
- Key symbols/config: `RULESET`; sets `s1..s4` (`ipv4_addr`, `ipv6_addr`, `inet_proto`, `inet_service`) with `flags interval`; chain `c` uses `@set` lookups.
- Dependencies/risks/study: Depends on `$NFT -f -`; broad parser/backend smoke test. Good anchor for interval syntax and cross-family selector coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/0002named_interval_automerging_0`
- Purpose/integration: Verifies adjacent CIDRs are not auto-merged unless explicitly configured.
- Key symbols/config: Adds interval set `t:s`, inserts `192.168.0.0/24, 192.168.1.0/24`, greps for unexpected `192.168.0.0/23`.
- Dependencies/risks/study: Uses `grep` output matching; confirms default interval behavior vs `auto-merge`.

### `sources/base-system/nftables/tests/shell/testcases/sets/0003named_interval_missing_flag_0`
- Purpose/integration: Negative test for missing `flags interval` on named set while inserting interval-style elements.
- Key symbols/config: Set `t:s` type `ipv4_addr` without interval flag; insert CIDRs should fail.
- Dependencies/risks/study: Error path only via command status; validates semantic enforcement of set flags.

### `sources/base-system/nftables/tests/shell/testcases/sets/0004named_interval_shadow_0`
- Purpose/integration: Rejects inserting broader prefix that shadows existing narrower element.
- Key symbols/config: Add `fe00::/64`, then try add `fe00::/48` expecting failure.
- Dependencies/risks/study: IPv6 interval overlap/shadow validation.

### `sources/base-system/nftables/tests/shell/testcases/sets/0005named_interval_shadow_0`
- Purpose/integration: Complementary shadow test (existing broad prefix then narrower add).
- Key symbols/config: Add `fe00::/48`, then add `fe00::/64` should fail.
- Dependencies/risks/study: Confirms symmetry of overlap rejection for named interval sets.

### `sources/base-system/nftables/tests/shell/testcases/sets/0006create_set_0`
- Purpose/integration: Distinguishes `create set` (must fail if exists) from `add set` behavior.
- Key symbols/config: `add set` then `create set` same name should fail; final `add set` invoked again.
- Dependencies/risks/study: Last `add set` outcome depends on nft semantics/harness expectations; useful for idempotency semantics review.

### `sources/base-system/nftables/tests/shell/testcases/sets/0007create_element_0`
- Purpose/integration: Distinguishes `create element` vs `add element` on duplicate keys.
- Key symbols/config: Pre-add `1.1.1.1`; `create element` must fail; repeat `add element`.
- Dependencies/risks/study: Confirms duplicate element command semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/0008comments_interval_0`
- Purpose/integration: Regression for netfilter bug 1090; comments must persist on interval set elements.
- Key symbols/config: `flags interval`; element `1.1.1.1 comment "test"`; verify via `list ruleset | grep`.
- Dependencies/risks/study: Output-format dependent check; comment serialization coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/0008create_verdict_map_0`
- Purpose/integration: Positive parse/runtime test for verdict maps and `vmap` usage.
- Key symbols/config: Map `sourcemap` (`ipv4_addr : verdict`), chain with `ip saddr vmap @sourcemap`, jump target chain `c`.
- Dependencies/risks/study: Exercises named map object plus rule-time verdict indirection.

### `sources/base-system/nftables/tests/shell/testcases/sets/0009comments_timeout_0`
- Purpose/integration: Ensures comments survive on timeout-enabled set elements.
- Key symbols/config: `flags timeout`; element with `comment "test"`; grep ruleset.
- Dependencies/risks/study: Starts with `flush ruleset`; comment handling in timeout backend.

### `sources/base-system/nftables/tests/shell/testcases/sets/0010comments_0`
- Purpose/integration: Comment support for standard (non-interval/non-timeout) sets.
- Key symbols/config: `inet` table, `ipv6_addr` set, add `::1 comment`.
- Dependencies/risks/study: Basic serialization/regression coverage for element comments.

### `sources/base-system/nftables/tests/shell/testcases/sets/0011add_many_elements_0`
- Purpose/integration: Stress add path with many IPv4 elements in one batch file.
- Key symbols/config: `HOWMANY` (255 or 30 under `NFT_TEST_HAS_SOCKET_LIMITS`), `generate()` nested loops, temp rules file.
- Dependencies/risks/study: Depends on socket buffer limits and `mktemp`; returns `77` when downgraded, signaling partial skip.

### `sources/base-system/nftables/tests/shell/testcases/sets/0012add_delete_many_elements_0`
- Purpose/integration: Stress add+delete many elements in a single `nft -f` transaction.
- Key symbols/config: Same generator as 0011; file includes both `add element` and `delete element`.
- Dependencies/risks/study: Tests transaction parser/path with large payload and delete correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/0013add_delete_many_elements_0`
- Purpose/integration: Same scale test as 0012 but split across two separate `nft -f` runs.
- Key symbols/config: First run add batch, second run delete batch from rewritten temp file.
- Dependencies/risks/study: Validates persistence/state across separate transactions.

### `sources/base-system/nftables/tests/shell/testcases/sets/0014malformed_set_is_not_defined_0`
- Purpose/integration: Regression for malformed set creation leaving ghost/uninitialized set (old segfault class).
- Key symbols/config: Adds set then rule referencing `@s` in malformed context; expects exit code `1`.
- Dependencies/risks/study: Asserts clean failure path, not crash; specifically guards parser/transaction rollback correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/0015rulesetflush_0`
- Purpose/integration: Ensures repeated `flush ruleset` + recreate sequence is safe.
- Key symbols/config: Replays same ruleset twice with `flush ruleset` and interval set in `inet filter`.
- Dependencies/risks/study: Idempotency/regression around full reset and subsequent object recreation.

### `sources/base-system/nftables/tests/shell/testcases/sets/0016element_leak_0`
- Purpose/integration: Regression for duplicate inserts incorrectly increasing element count.
- Key symbols/config: Sized set (`size 2`), adds same element three times.
- Dependencies/risks/study: No explicit assert besides non-failure; primarily crash/leak/pathological count guard.

### `sources/base-system/nftables/tests/shell/testcases/sets/0017add_after_flush_0`
- Purpose/integration: Regression where adding after `flush set` could fail due to stale descriptor-size flags.
- Key symbols/config: Fill size-2 set, flush, then re-add.
- Dependencies/risks/study: Ensures set state reset is complete after flush.

### `sources/base-system/nftables/tests/shell/testcases/sets/0018set_check_size_1`
- Purpose/integration: Enforces hard set size limit.
- Key symbols/config: Size-2 set; third insert should fail.
- Dependencies/risks/study: Simple negative assertion on overflow.

### `sources/base-system/nftables/tests/shell/testcases/sets/0019set_check_size_0`
- Purpose/integration: Same limit check plus retry to catch incorrect `nelems` decrement on failed path.
- Key symbols/config: Two attempted third inserts, both must fail.
- Dependencies/risks/study: Valuable abort-path accounting regression.

### `sources/base-system/nftables/tests/shell/testcases/sets/0020comments_0`
- Purpose/integration: Comment support for bitmap backend (`inet_service`) sets.
- Key symbols/config: Has feature guard comment `NFT_TEST_HAVE_comment`; adds port `22` with comment.
- Dependencies/risks/study: Backend-specific coverage (bitmap implementation).

### `sources/base-system/nftables/tests/shell/testcases/sets/0021nesting_0`
- Purpose/integration: Parser/evaluator support for nested `define` set expansions.
- Key symbols/config: `define set1`, `set2` referencing `$set1`, inline chain literal set expansion.
- Dependencies/risks/study: Macro/nesting expansion semantics and parse stability.

### `sources/base-system/nftables/tests/shell/testcases/sets/0022type_selective_flush_0`
- Purpose/integration: Flush command must be type-specific across set infrastructure objects (set/map/meter).
- Key symbols/config: Creates set `s`, map `m`, meter `f`; loops invalid flush commands expecting failure.
- Dependencies/risks/study: Guards command routing/type confusion in CLI/parser.

### `sources/base-system/nftables/tests/shell/testcases/sets/0023incomplete_add_set_command_0`
- Purpose/integration: Regression for incomplete `add set` command causing segfault previously.
- Key symbols/config: `add set t c` missing body; expects return code `1`.
- Dependencies/risks/study: Parse error robustness; explicit exit-code contract.

### `sources/base-system/nftables/tests/shell/testcases/sets/0024synproxy_0`
- Purpose/integration: Named `synproxy` object creation and map/rule indirection.
- Key symbols/config: `synproxy` objects, map `ipv4_addr : synproxy`, chain uses `synproxy name ... map`.
- Dependencies/risks/study: Requires synproxy feature; integration of named objects + map resolution.

### `sources/base-system/nftables/tests/shell/testcases/sets/0025anonymous_set_0`
- Purpose/integration: Anonymous literal sets in rules (IPs and TCP ports).
- Key symbols/config: Chain `output`; `ip daddr { ... }` and `tcp dport {22,23}`.
- Dependencies/risks/study: Parser coverage for multiline anonymous set literals.

### `sources/base-system/nftables/tests/shell/testcases/sets/0026named_limit_0`
- Purpose/integration: Named `limit` object and rule-time lookup via map.
- Key symbols/config: Limit `http-traffic`; chain uses `limit name tcp dport map { 80:..., 443:... }`.
- Dependencies/risks/study: Named object binding/lookup coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/0027ipv6_maps_ipv4_0`
- Purpose/integration: Accept IPv4-mapped IPv6 range/prefix in ipv6 interval set.
- Key symbols/config: Set type `ipv6_addr`, element `::ffff:0.0.0.0/96`.
- Dependencies/risks/study: Address-family edge case coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/0028autoselect_0`
- Purpose/integration: Kernel backend auto-selection for dynamic update-capable sets.
- Key symbols/config: Dynamic sets `s1..s3`; rules with packet-path `add @set { ... }`.
- Dependencies/risks/study: Backend must implement `->update()`; regression if wrong backend selected.

### `sources/base-system/nftables/tests/shell/testcases/sets/0028delete_handle_0`
- Purpose/integration: Delete set by handle and verify resulting ruleset text exactly.
- Key symbols/config: Extract handle via `$NFT -a list ruleset | awk`, compare `EXPECTED` vs `GET`.
- Dependencies/risks/study: Output-canonicalization sensitive; depends on stable listing format and `$DIFF`.

### `sources/base-system/nftables/tests/shell/testcases/sets/0029named_ifname_dtype_0`
- Purpose/integration: ifname dtype support in sets/maps, concatenations, and `typeof`.
- Key symbols/config: Sets `s/sc/nv/z/m`; maps `cz/cm`; chain references `iifname/oifname/fib/...`; multiple add-element operations.
- Dependencies/risks/study: Broad dtype/concat parser and runtime coverage; includes tolerated duplicate add (`|| true`).

### `sources/base-system/nftables/tests/shell/testcases/sets/0030add_many_elements_interval_0`
- Purpose/integration: Stress insertion of many interval prefixes.
- Key symbols/config: Generates `10.i.j.0/24` elements into interval set.
- Dependencies/risks/study: Same socket-limit skip behavior as earlier mass tests.

### `sources/base-system/nftables/tests/shell/testcases/sets/0031set_timeout_size_0`
- Purpose/integration: Verifies timeout serialization on dynamic timeout set updates.
- Key symbols/config: Set `y` with `size`, `timeout`, `flags dynamic`; chain rules with `timeout 1d2h3m4s10ms` and `100ms`; grep accepts 10/8ms rounding.
- Dependencies/risks/study: Timing print normalization tolerance indicates kernel/userland granularity differences.

### `sources/base-system/nftables/tests/shell/testcases/sets/0032restore_set_simple_0`
- Purpose/integration: Restore test from companion dump file.
- Key symbols/config: `dumpfile=$(dirname $0)/dumps/$(basename $0).nft`.
- Dependencies/risks/study: Coverage defined externally in dump artifact; this script validates replay only.

### `sources/base-system/nftables/tests/shell/testcases/sets/0033add_set_simple_flat_0`
- Purpose/integration: Create flat concatenated sets with timeout flag.
- Key symbols/config: `setA` type `ipv4_addr . inet_service . ipv4_addr`; `setB` type `ipv4_addr . inet_service`.
- Dependencies/risks/study: Parser support for concatenated flat types.

### `sources/base-system/nftables/tests/shell/testcases/sets/0034get_element_0`
- Purpose/integration: Comprehensive `get element` behavior for intervals, prefixes, and concatenated ranges.
- Key symbols/config: Helper `check(set, query, expected)` accumulates `RC`; sets `s`, `ips`, `cs`; many positive/negative queries.
- Dependencies/risks/study: Strong semantic suite for containment vs exactness and returned canonical match.

### `sources/base-system/nftables/tests/shell/testcases/sets/0035add_set_elements_flat_0`
- Purpose/integration: Add then delete a simple interval-set prefix element.
- Key symbols/config: Set `x:y` interval with element `10.0.24.0/24`.
- Dependencies/risks/study: Minimal add/delete round-trip sanity.

### `sources/base-system/nftables/tests/shell/testcases/sets/0036add_set_element_expiration_0`
- Purpose/integration: Validate `expires` rendering/rounding and subsequent set reference in rule.
- Key symbols/config: `drop_seconds()` sed normalization; compare emitted commands (`-e`) with expected.
- Dependencies/risks/study: Output-format sensitive; checks expiration serialization and rule linkage to dynamic timeout set.

### `sources/base-system/nftables/tests/shell/testcases/sets/0037_set_with_inet_service_0`
- Purpose/integration: Replay-based test from dump for inet_service set scenario.
- Key symbols/config: Dumpfile lookup by basename.
- Dependencies/risks/study: Externalized logic; script is harness wrapper.

### `sources/base-system/nftables/tests/shell/testcases/sets/0038meter_list_0`
- Purpose/integration: `list meters` should include meter-backed dynamic set, not unrelated dynamic sets.
- Key symbols/config: Creates dynamic set `s`, meter `m`; compares exact `expected_output`.
- Dependencies/risks/study: Exact string equality is brittle but intentional for output contract.

### `sources/base-system/nftables/tests/shell/testcases/sets/0039delete_interval_0`
- Purpose/integration: Deleting non-existing range representation should fail.
- Key symbols/config: Set has `192.168.1.0-192.168.1.254` and singleton `.255`; deletion attempt via `/24`.
- Dependencies/risks/study: Tests strict element identity semantics for interval deletions.

### `sources/base-system/nftables/tests/shell/testcases/sets/0040get_host_endian_elements_0`
- Purpose/integration: `get element` correctness on host-endian scalar (`mark`) interval set.
- Key symbols/config: Elements include hex ranges and singleton; multiple success/failure gets.
- Dependencies/risks/study: Guards endian/interval lookup logic for numeric types.

### `sources/base-system/nftables/tests/shell/testcases/sets/0041interval_0`
- Purpose/integration: Complex mutation sequence on interval set (delete/add/get/create).
- Key symbols/config: Chained command strings with multi-ops and silent error routing.
- Dependencies/risks/study: Regression-style state machine for interval splitting/merging edge cases.

### `sources/base-system/nftables/tests/shell/testcases/sets/0042update_set_0`
- Purpose/integration: Rule-driven update from static set to dynamic set (`add @set2`).
- Key symbols/config: `set1` regular, `set2` dynamic+size; chain expression `ether daddr @set1 add @set2`.
- Dependencies/risks/study: Ensures packet-path update statement compiles with concatenated actions.

### `sources/base-system/nftables/tests/shell/testcases/sets/0043concatenated_ranges_0`
- Purpose/integration: Large combinatorial suite for concatenated interval set/map operations, including timeout behavior.
- Key symbols/config: Type matrices (`TYPES`), per-type specs (`RULESPEC_*`, `ELEMS_*`, `ADD_*`, `GET_*`), templated ruleset render, `run_test` for both `set` and `map`.
- Dependencies/risks/study: Depends on `pipapo`; long-running/slow; high-value for concat interval correctness, delete idempotency, get semantics, timeout expiry.

### `sources/base-system/nftables/tests/shell/testcases/sets/0043concatenated_ranges_1`
- Purpose/integration: Inserts/lists mixed subnet-size intervals in concatenated ip/ip6 interval sets.
- Key symbols/config: `check()` adds and greps exact element; loops `seq 32..127` for ipv6 and `24..31` for ipv4.
- Dependencies/risks/study: Focused regression for variable-prefix handling in concatenated ranges.

### `sources/base-system/nftables/tests/shell/testcases/sets/0044interval_overlap_0`
- Purpose/integration: Validates overlap accept/reject policy for simple and concatenated intervals, with and without timeout.
- Key symbols/config: Embedded expectation tables (`intervals_simple`, `intervals_concat`), helpers for element matching, timeout estimation, repeated add cycles.
- Dependencies/risks/study: Marked slow; complex parser/token logic and output parsing are fragile but cover nuanced overlap semantics and timeout reinsert behavior.

### `sources/base-system/nftables/tests/shell/testcases/sets/0044interval_overlap_1`
- Purpose/integration: Ensures single-sized intervals never create partial-overlap false positives across add/delete/add with tree rebalancing.
- Key symbols/config: `xorshift()` RNG for ports; 500-iteration loops over operations.
- Dependencies/risks/study: Stresses rbtree shape invariance and overlap checks under churn.

### `sources/base-system/nftables/tests/shell/testcases/sets/0045concat_ipv4_service`
- Purpose/integration: Dynamic timeout set with concatenated key (`ipv4_addr . inet_service`) and packet-path add.
- Key symbols/config: Set `s` with initial element; chain rule `tcp dport 21 add @s { ip saddr . 22 timeout 60s }`.
- Dependencies/risks/study: Validates concat dynamic update syntax for NAT/filter style usage.

### `sources/base-system/nftables/tests/shell/testcases/sets/0046netmap_0`
- Purpose/integration: Tests `snat ... prefix ... map` netmap syntax for IPv4 and IPv6.
- Key symbols/config: Expected ruleset includes `ip prefix` and `ip6 prefix` map expressions.
- Dependencies/risks/study: Feature-gated (`NFT_TEST_HAVE_netmap`); parser and NAT expression integration.

### `sources/base-system/nftables/tests/shell/testcases/sets/0047nat_0`
- Purpose/integration: NAT maps with interval values and concatenated key/value mappings (dnat/snat paths).
- Key symbols/config: Multiple expected blocks; adds extra map element after initial load.
- Dependencies/risks/study: Requires `pipapo`; exercises complex NAT map typing and rule generation across `ip`/`inet` tables.

### `sources/base-system/nftables/tests/shell/testcases/sets/0048set_counters_0`
- Purpose/integration: Set-level counter expression with `typeof` key and rule reference.
- Key symbols/config: Set `y` has `counter`; elements listed without per-element stats in initial declaration.
- Dependencies/risks/study: Feature-gated set expressions; verifies parser acceptance.

### `sources/base-system/nftables/tests/shell/testcases/sets/0049set_define_0`
- Purpose/integration: Macro-defined element sets in rule literals and set creation with `auto-merge`.
- Key symbols/config: `define BASE_ALLOWED...`, empty define handling in combined literal, `create set ... elements = $ip-block-4`.
- Dependencies/risks/study: Macro expansion/regression, including dashed symbol names.

### `sources/base-system/nftables/tests/shell/testcases/sets/0050set_define_1`
- Purpose/integration: Empty define used as sole set literal should be rejected.
- Key symbols/config: `BASE_ALLOWED_INCOMING_TCP_PORTS = {}` then `tcp dport {$BASE...}`.
- Dependencies/risks/study: Negative parser/semantic check for empty expanded literal.

### `sources/base-system/nftables/tests/shell/testcases/sets/0051set_interval_counter_0`
- Purpose/integration: Interval set with `counter` expression.
- Key symbols/config: Set `s` type `ipv4_addr`, `flags interval`, `counter`, element `/24`.
- Dependencies/risks/study: Confirms coexistence of interval and counter expressions.

### `sources/base-system/nftables/tests/shell/testcases/sets/0052overlap_0`
- Purpose/integration: Auto-merge interval behavior under flush and new inserts.
- Key symbols/config: Set `w_all` with `auto-merge`; add adjacent/sparse elements before/after flush.
- Dependencies/risks/study: Regression around overlap/merge state after flush.

### `sources/base-system/nftables/tests/shell/testcases/sets/0053echo_0`
- Purpose/integration: Echo mode (`-e`) round-trip for add/delete/table+rule with anonymous sets.
- Key symbols/config: Uses `$NFT -ef -` on scripted expected input.
- Dependencies/risks/study: Serialization/parser compatibility test.

### `sources/base-system/nftables/tests/shell/testcases/sets/0054comments_set_0`
- Purpose/integration: Comments on set and map objects (not element comments).
- Key symbols/config: `add set ... comment "test"` and `add map ... comment "another test"`.
- Dependencies/risks/study: Metadata support regression for object comments.

### `sources/base-system/nftables/tests/shell/testcases/sets/0055tcpflags_0`
- Purpose/integration: Constant set of `tcp_flag` tuple combinations parsing.
- Key symbols/config: Large explicit `elements` list of bit tuples.
- Dependencies/risks/study: Parser correctness for symbolic flag tuple literals.

### `sources/base-system/nftables/tests/shell/testcases/sets/0056dynamic_limit_0`
- Purpose/integration: Intended test for dynamic timeout set elements carrying `limit` expression and packet-path updates.
- Key symbols/config: Defines `RULESET` with set `ssh_meter` and chain update statement.
- Dependencies/risks/study: Script appears buggy: executes `$NFT -f - <<< $EXPECTED` but `EXPECTED` is undefined; likely false-negative/false-pass risk.

### `sources/base-system/nftables/tests/shell/testcases/sets/0057set_create_fails_0`
- Purpose/integration: Ensures oversized `create element` batch returns `EEXIST` (not ENOSPC/ACK size issue).
- Key symbols/config: Preload set with `1.1.1.1`; huge `CMD` includes duplicate and many unique IPs; grep for `File exists`.
- Dependencies/risks/study: Netlink message sizing regression and error-code precedence.

### `sources/base-system/nftables/tests/shell/testcases/sets/0058_setupdate_timeout_0`
- Purpose/integration: Dynamic timeout set used by `add @set { ... timeout ... }` in chain.
- Key symbols/config: Set `ssh_meter` timeout `30d`; chain `test` contains set-update statement.
- Dependencies/risks/study: Basic acceptance test for update statement with explicit timeout.

### `sources/base-system/nftables/tests/shell/testcases/sets/0059set_update_multistmt_0`
- Purpose/integration: Update statement with two expressions (`limit` + `counter`) in dynamic set update path.
- Key symbols/config: Feature guard `NFT_TEST_HAVE_set_with_two_expressions`; `update @y { ip daddr limit ... counter }`.
- Dependencies/risks/study: Parser/runtime support for multi-expression set updates.

### `sources/base-system/nftables/tests/shell/testcases/sets/0060set_multistmt_0`
- Purpose/integration: Mixed positive/negative tests for multi-expression set element syntax/order.
- Key symbols/config: Set-level `limit rate ... counter`; element adds with/without required expressions; expected fails on incomplete/wrong order forms.
- Dependencies/risks/study: Good semantic contract test for element expression compatibility.

### `sources/base-system/nftables/tests/shell/testcases/sets/0060set_multistmt_1`
- Purpose/integration: Multi-expression dynamic set with `counter quota`; element additions with defaults/overrides.
- Key symbols/config: Initial element has packet/byte/quota-used fields; `update @y { ip daddr }`.
- Dependencies/risks/study: Tests expression defaults and override acceptance.

### `sources/base-system/nftables/tests/shell/testcases/sets/0061anonymous_automerge_0`
- Purpose/integration: Anonymous rule-set literal should auto-handle duplicate/overlapping range entry.
- Key symbols/config: Rule `ip saddr { 1.1.1.1-1.1.1.2, 1.1.1.1 }`.
- Dependencies/risks/study: Parser/runtime dedup/merge behavior in anonymous context.

### `sources/base-system/nftables/tests/shell/testcases/sets/0062set_connlimit_0`
- Purpose/integration: Set expressions using `ct count` in per-element and set-default forms.
- Key symbols/config: Two sets (`est-connlimit`, `new-connlimit`) dynamic size 65535; flushes both.
- Dependencies/risks/study: Feature-gated; covers connlimit expression placement variants.

### `sources/base-system/nftables/tests/shell/testcases/sets/0063set_catchall_0`
- Purpose/integration: Catch-all (`*`) element behavior in regular and interval sets with counters.
- Key symbols/config: Set `y` and interval set `z` each contain specific element + `*`; delete/re-add catchall.
- Dependencies/risks/study: Requires catchall support; validates mutable wildcard element handling.

### `sources/base-system/nftables/tests/shell/testcases/sets/0064map_catchall_0`
- Purpose/integration: Catch-all in maps, interval maps, and inline NAT map expressions (including concat keys).
- Key symbols/config: Maps `y`, `z`; modify `*` mapping; add rules with named and inline maps.
- Dependencies/risks/study: High-value wildcard map semantics for translation/NAT logic.

### `sources/base-system/nftables/tests/shell/testcases/sets/0065_icmp_postprocessing`
- Purpose/integration: Regression around ICMP expression post-processing and later rule insertion.
- Key symbols/config: Rule `icmp id 42` then `insert rule ... accept` at index 0.
- Dependencies/risks/study: Minimal but targets parser/internal normalization path.

### `sources/base-system/nftables/tests/shell/testcases/sets/0067nat_concat_interval_0`
- Purpose/integration: NAT with concatenated keys and interval-valued map outputs, including typeof forms.
- Key symbols/config: Multiple maps (`ipportmap2/4/5`, `fwdtoip_th`) with tuple ranges; rules for `dnat` by map.
- Dependencies/risks/study: Requires `pipapo`; validates complex NAT tuple mapping syntax and semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/0067nat_interval_0`
- Purpose/integration: NAT map from source IP to interval destination tuple (IP+port range) and dynamic extension.
- Key symbols/config: Map `ipportmap` type `ipv4_addr : interval ipv4_addr . inet_service`; extra element add after load.
- Dependencies/risks/study: Interval map update path in NAT context.

### `sources/base-system/nftables/tests/shell/testcases/sets/0068interval_stack_overflow_0`
- Purpose/integration: Regression for stack overflow under very large interval define expansion.
- Key symbols/config: Generates huge `define big_set`; runs nft under reduced stack (`ulimit -s 400`).
- Dependencies/risks/study: Stress/security stability test; skip behavior with socket limits.

### `sources/base-system/nftables/tests/shell/testcases/sets/0069interval_merge_0`
- Purpose/integration: Auto-merge behavior across mixed point/range/prefix inserts and subsequent updates.
- Key symbols/config: Interval auto-merge set `y`; two ruleset loads then add-element ranges/points.
- Dependencies/risks/study: Merge canonicalization and duplicate-safe updates.

### `sources/base-system/nftables/tests/shell/testcases/sets/0070stacked_l2_headers`
- Purpose/integration: Replay-based coverage for stacked L2 header set expressions.
- Key symbols/config: Loads per-test dump file.
- Dependencies/risks/study: Scenario details externalized in dump.

### `sources/base-system/nftables/tests/shell/testcases/sets/0071unclosed_prefix_interval_0`
- Purpose/integration: Validates interval sets containing broad prefixes that might expose interval-closing edge cases.
- Key symbols/config: IPv4 set with `192.0.0.0/2` + `10.0.0.0/8`; IPv6 `ff00::/8` + `fe80::/10`; rule references both.
- Dependencies/risks/study: Parser/backend boundary handling for wide prefixes.

### `sources/base-system/nftables/tests/shell/testcases/sets/0072destroy_0`
- Purpose/integration: Tests `destroy set` semantics for nonexistent and existing sets.
- Key symbols/config: `NFT_TEST_HAVE_destroy`; `destroy set x s` before and after creation.
- Dependencies/risks/study: Confirms idempotent destroy behavior.

### `sources/base-system/nftables/tests/shell/testcases/sets/0073flat_interval_set`
- Purpose/integration: Interval map pointing to named counter object.
- Key symbols/config: `map ... type ipv4_addr : counter; flags interval;` plus `add counter`.
- Dependencies/risks/study: Flat interval map with object reference value type.

### `sources/base-system/nftables/tests/shell/testcases/sets/0074nested_interval_set`
- Purpose/integration: Replay wrapper for nested interval set scenario.
- Key symbols/config: Dump-based test execution.
- Dependencies/risks/study: External scenario; script only executes fixture.

### `sources/base-system/nftables/tests/shell/testcases/sets/0075tunnel_0`
- Purpose/integration: Named tunnel objects (`geneve`, `vxlan`, `erspan`) and map-based selection in netdev ingress chain.
- Key symbols/config: Multiple tunnel definitions and `tunnel name ip saddr map { ... }`.
- Dependencies/risks/study: Feature-gated tunnel support; integration across object creation and data-plane selection.

### `sources/base-system/nftables/tests/shell/testcases/sets/automerge_0`
- Purpose/integration: Large randomized/stress test for interval auto-merge, get/delete correctness.
- Key symbols/config: Service set with `auto-merge`; bulk inserts from files, random `shuf`, range add/get/delete loops.
- Dependencies/risks/study: Slow and environment-sensitive (`wmem_max`, random source helper, `shuf`); good long-path backend robustness test.

### `sources/base-system/nftables/tests/shell/testcases/sets/collapse_elem_0`
- Purpose/integration: Element collapsing and macro expansion across multiple families/tables.
- Key symbols/config: Tables `ip a` and `ip6 a`; later `define m = {3,4}` and add via macro.
- Dependencies/risks/study: Tests parser collapse/expansion consistency across command batches.

### `sources/base-system/nftables/tests/shell/testcases/sets/concat_interval_0`
- Purpose/integration: Concatenated interval sets with counters and deletion.
- Key symbols/config: Set `s` type `ipv4_addr . inet_proto . inet_service` with `counter`; set `s2` type `ipv4_addr . mark`.
- Dependencies/risks/study: Requires `pipapo`; concat interval add/delete basics.

### `sources/base-system/nftables/tests/shell/testcases/sets/concat_nlmsg_overrun`
- Purpose/integration: Regression for oversized netlink message handling on concatenated elements with comments.
- Key symbols/config: Huge ruleset containing many repeated concat elements + long comments.
- Dependencies/risks/study: Payload-size/pathological batching stress; catches nla size/overrun handling.

### `sources/base-system/nftables/tests/shell/testcases/sets/dynset_missing`
- Purpose/integration: Regression for restore behavior when dynamic update set listing lacks explicit `flags dynamic`.
- Key symbols/config: Creates set without dynamic/size, adds update rule, dumps ruleset, replay twice around `flush`.
- Dependencies/risks/study: Exercises backend autoselection (rhash) and `set_eval` flag handling on restore paths.

### `sources/base-system/nftables/tests/shell/testcases/sets/elem_limit_0`
- Purpose/integration: Set expression `limit` at set and element level in netdev family.
- Key symbols/config: Set `test123` with `limit rate over ...`; stateless list piped back into nft.
- Dependencies/risks/study: Feature-gated; includes stateless serialization/reload round-trip.

### `sources/base-system/nftables/tests/shell/testcases/sets/elem_opts_compat_0`
- Purpose/integration: Backward/forward compatibility for element option ordering (`counter` vs `expires`).
- Key symbols/config: `check()` parses list output for expires and counters; adds elements in both orderings.
- Dependencies/risks/study: Output parsing with `sed`; validates parser tolerance and canonical output.

### `sources/base-system/nftables/tests/shell/testcases/sets/errors_0`
- Purpose/integration: Bundle of negative-path regressions for invalid deletes/adds/set definitions/map overlaps.
- Key symbols/config: Multiple independent `RULESET` blocks each expected to fail except final auto-merge case.
- Dependencies/risks/study: Mixed-case script; final block exits `0` on failure (`|| exit 0`), so intent is mostly “must not crash/accept invalid earlier cases.”

### `sources/base-system/nftables/tests/shell/testcases/sets/exact_overlap_0`
- Purpose/integration: Exact duplicate prefix insertion should be tolerated; complex prefix landscape setup.
- Key symbols/config: Many prefix adds then duplicate `1.0.1.0/24`; extra add at end.
- Dependencies/risks/study: Distinguishes exact overlap from partial overlap rejection.

### `sources/base-system/nftables/tests/shell/testcases/sets/inner_0`
- Purpose/integration: Inner header matching/set usage for VXLAN fields in netdev chain.
- Key symbols/config: `typeof vxlan ip saddr . vxlan ip daddr`; dynamic set update from `vxlan ip saddr`.
- Dependencies/risks/study: Feature-gated inner matching; integrates set membership and update with encapsulated headers.

### `sources/base-system/nftables/tests/shell/testcases/sets/interval_size`
- Purpose/integration: Enforces size-limited interval set behavior with and without `auto-merge`.
- Key symbols/config: Two sets (`x` auto-merge, `y` no auto-merge), both `size 1`; many add/delete expected pass/fail checks.
- Dependencies/risks/study: Detailed semantic contract for size accounting under interval transforms.

### `sources/base-system/nftables/tests/shell/testcases/sets/interval_size_random`
- Purpose/integration: Randomized generator validates `size` vs number of interval entries in included define.
- Key symbols/config: Helpers to generate IP/range/prefix entries; include file `$elems_file`; run with exact size then size-1.
- Dependencies/risks/study: Randomized but bounded; relies on `mktemp`, `wc`, `RANDOM`; can expose flaky corner cases.

### `sources/base-system/nftables/tests/shell/testcases/sets/meter_0`
- Purpose/integration: Meter declarations with different key concatenations across ip/ip6 tables.
- Key symbols/config: `meter acct_out`, `acct_out2`, `xyz` with timeout+counter bodies.
- Dependencies/risks/study: Parser and object generation coverage for meter constructs.

### `sources/base-system/nftables/tests/shell/testcases/sets/meter_set_reuse`
- Purpose/integration: Regression where flushing chain must not break re-adding same meter rule.
- Key symbols/config: Helper `addrule`; add rule, list meters, flush chain, add rule again.
- Dependencies/risks/study: Checks anonymous set lifecycle tied to meter reuse.

### `sources/base-system/nftables/tests/shell/testcases/sets/open-interval_0`
- Purpose/integration: Extensive overlap rules for “open” end-boundary intervals near max IPv4.
- Key symbols/config: Sequential add/delete checks for simple intervals and `255.255.255.0-255.255.255.255` cases.
- Dependencies/risks/study: High-detail regression for overlap detection edge conditions and duplicate tolerance.

### `sources/base-system/nftables/tests/shell/testcases/sets/range_with_same_start_end`
- Purpose/integration: Accepts degenerate range notation (`30-30`) alongside singleton entries.
- Key symbols/config: Interval service set with elements `{10, 30-30, 30, 35}`.
- Dependencies/risks/study: Parser normalization/idempotency for equivalent singleton/range forms.

### `sources/base-system/nftables/tests/shell/testcases/sets/rbtree_timeout_no_commit`
- Purpose/integration: Regression for rbtree timeout blob sync on abort/no-commit paths.
- Key symbols/config: Timed interval set, forced expirations, aborted transactions (`add inet t s ...` mismatch), failing `create`.
- Dependencies/risks/study: Critical memory-safety/stale-pointer guard across GC + transaction abort combinations.

### `sources/base-system/nftables/tests/shell/testcases/sets/recursive_merge`
- Purpose/integration: Recursive/nested `define` expansion inside rule literal sets.
- Key symbols/config: `myset2`, `myset`, `myset3` plus nested braces in rule expressions.
- Dependencies/risks/study: Parser recursion and merge behavior for nested set literals/macros.

### `sources/base-system/nftables/tests/shell/testcases/sets/reset_command_0`
- Purpose/integration: Comprehensive `reset element/set/map` semantics for counters/quota with timeout/interval objects.
- Key symbols/config: Helpers `drop_seconds`, `expires_minutes`, `get_and_reset`; sets `s/s2`, maps `m/m1/m2`; many invariants checked.
- Dependencies/risks/study: Heavy output parsing and diffing; potential script typo risk (`VAL` vs `val`) in one check path worth auditing.

### `sources/base-system/nftables/tests/shell/testcases/sets/set_element_timeout_updates`
- Purpose/integration: Transactional correctness of element timeout updates, especially aborted batches.
- Key symbols/config: `assert_ok/assert_fail`; multiple failing `nft -f` batches (duplicate create, chain loop, invalid expires) then successful updates and expiry checks.
- Dependencies/risks/study: Strong abort-path regression ensuring failed transactions do not partially mutate timeout state.

### `sources/base-system/nftables/tests/shell/testcases/sets/set_eval_0`
- Purpose/integration: Basic NAT table with interval set present; tests unrelated rule still parses/loads.
- Key symbols/config: Set `set_with_interval`; prerouting rule uses L4 proto set literal and dnat.
- Dependencies/risks/study: Lightweight smoke test likely tied to internal set-eval flag interactions.

### `sources/base-system/nftables/tests/shell/testcases/sets/set_stmt`
- Purpose/integration: Generic harness for set statements with different expression families.
- Key symbols/config: `test_set_stmt(i, stmt1, stmt2)` invoked for counter, limit, ct count, last, quota.
- Dependencies/risks/study: Ensures set-level statement defaults, element overrides, and bare element acceptance.

### `sources/base-system/nftables/tests/shell/testcases/sets/sets_with_ifnames`
- Purpose/integration: End-to-end functional test for ifname sets/maps (including wildcard), concat keys, and live packet matching in namespaces.
- Key symbols/config: Loads dump, creates netns/veth topology, helpers for add/del/get checks and counter verification via pings.
- Dependencies/risks/study: Heavy external deps (`ip netns`, ping, interface ops); high integration value but environment-sensitive/flaky potential.

### `sources/base-system/nftables/tests/shell/testcases/sets/type_set_symbol`
- Purpose/integration: Dump-based test for type/set symbol handling.
- Key symbols/config: `dumpfile` replay.
- Dependencies/risks/study: Scenario logic is in dump, script is wrapper.

### `sources/base-system/nftables/tests/shell/testcases/sets/typeof_raw_0`
- Purpose/integration: `typeof` with raw payload extraction (`@ih`, `@nh`) in sets and rule literals.
- Key symbols/config: Set `y` type `ip daddr . @ih,32,32`; chain uses raw header slices.
- Dependencies/risks/study: Parser/typing coverage for raw expressions and concatenation.

### `sources/base-system/nftables/tests/shell/testcases/sets/typeof_sets_0`
- Purpose/integration: Broad `typeof` coverage (vlan/meta/frag/options/sctp/osf/mptcp/ipsec/concat), including feature-conditional partial test logic.
- Key symbols/config: Dynamically builds `INPUT` and `EXPECTED` based on env flags (`NFT_TEST_HAVE_*`), loads input, diffs listed ruleset.
- Dependencies/risks/study: High-value normalization/canonicalization test; intentionally may exit `77` for partial capability coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/typeof_sets_1`
- Purpose/integration: Regression for `netlink_delinearize` corner case with `typeof vlan id` sets and chained predicates.
- Key symbols/config: Bridge table with set `nodhcpvlan`; chain compares `vlan id` against set and literals.
- Dependencies/risks/study: Focused parser/netlink translation stability test.

### `sources/base-system/nftables/tests/shell/testcases/sets/typeof_sets_concat`
- Purpose/integration: Replay-based test for `typeof` concatenated set cases.
- Key symbols/config: Feature-gated (`pipapo`), loads dump by basename.
- Dependencies/risks/study: External fixture-driven; validates concat typeof scenario end-to-end.

