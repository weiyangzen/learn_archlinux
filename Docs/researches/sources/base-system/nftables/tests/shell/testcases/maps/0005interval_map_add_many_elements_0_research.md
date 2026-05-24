# Research: sources/base-system/nftables/tests/shell/testcases/maps/0005interval_map_add_many_elements_0

Source group: `group-004226-af66ea980bb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/nftables/tests/shell/testcases/maps/0003map_add_many_elements_0`
- Purpose: Regression test for bulk `add element` into a named IPv4→IPv4 map across multiple nft invocations.
- Important symbols/config: `HOWMANY=31`; `generate_add()` builds initial batch (intentionally omits last pair), `generate_test()` builds canonical expected listing format.
- Dependencies/integration: Uses `$NFT`, `$DIFF`, temp file + `trap`; compares full `list ruleset` output string equality.
- Risks/study notes: Very formatting-sensitive expected string; relies on deterministic nft pretty-print ordering and whitespace.

## `sources/base-system/nftables/tests/shell/testcases/maps/0004interval_map_create_once_0`
- Purpose: Validates bulk insertion into interval maps works when done in one call, for both `create element` and `add element`.
- Important symbols/config: `HOWMANY=63` (or `5` when `NFT_TEST_SKIP_slow=y`); `flags interval`; reused `EXPECTED`.
- Dependencies/integration: Uses `$NFT flush ruleset` between phases; emits exit `77` for partial/slow-skip run.
- Risks/study notes: Large cartesian element generation stresses parser/allocator; partial mode reduces coverage significantly.

## `sources/base-system/nftables/tests/shell/testcases/maps/0005interval_map_add_many_elements_0`
- Purpose: Reproducer for interval-map multi-call insertion issues (historical allocation failure path).
- Important symbols/config: `HOWMANY=2`; first call inserts almost all ranges, second call inserts last range separately.
- Dependencies/integration: `$NFT -f` twice via temp file; no final ruleset diff check.
- Risks/study notes: Pass/fail is command success only; doesn’t verify canonical output or internal state beyond non-crash.

## `sources/base-system/nftables/tests/shell/testcases/maps/0006interval_map_overlap_0`
- Purpose: Reproducer for false overlap detection in interval maps across separate transactions.
- Important symbols/config: Adds `10.0.1.0/24`, then `10.0.2.0/24` to same interval map.
- Dependencies/integration: First load via heredoc ruleset, second via direct command.
- Risks/study notes: No explicit assertion block; expected behavior is implicit success of second add.

## `sources/base-system/nftables/tests/shell/testcases/maps/0007named_ifname_dtype_0`
- Purpose: Verifies `ifname` key type support in named maps and in map lookups from `iifname`/`oifname`.
- Important symbols/config: `map m1 { type ifname : ipv4_addr }`; rules set `ip daddr` via map lookup.
- Dependencies/integration: Single parse/load of `EXPECTED` ruleset.
- Risks/study notes: Pure parser/semantic test; no runtime packet-path validation.

## `sources/base-system/nftables/tests/shell/testcases/maps/0008interval_map_delete_0`
- Purpose: Tests delete/re-add behavior for interval map elements and stable serialization.
- Important symbols/config: `type ipv4_addr : mark`, `flags interval`; delete two keys, re-add with short hex values.
- Dependencies/integration: Uses `$NFT -s list ruleset` (stable formatted output) for exact compare.
- Risks/study notes: Strongly tied to normalized mark formatting (`0x00000002` etc).

## `sources/base-system/nftables/tests/shell/testcases/maps/0009vmap_0`
- Purpose: Basic anonymous `vmap` syntax test in chain rules.
- Important symbols/config: Requires `NFT_TEST_HAVE_set_expr`; `tcp dport vmap` and `iif vmap`.
- Dependencies/integration: One ruleset load with empty jump target chains.
- Risks/study notes: Minimal semantic depth; mainly parser acceptance.

## `sources/base-system/nftables/tests/shell/testcases/maps/0010concat_map_0`
- Purpose: Tests concatenated-key map usage for DNAT target tuple mapping.
- Important symbols/config: Key type `ipv4_addr . inet_proto . inet_service`; value type `ipv4_addr . inet_service`.
- Dependencies/integration: Requires `NFT_TEST_HAVE_inet_nat`; uses `dnat ... map @z`.
- Risks/study notes: Exercises concat typing + NAT statement compatibility.

## `sources/base-system/nftables/tests/shell/testcases/maps/0011vmap_0`
- Purpose: Validates named verdict map usage and optional catchall element insertion.
- Important symbols/config: `map portmap { type inet_service : verdict; counter; }`; conditional add `* : drop`.
- Dependencies/integration: Uses `NFT_TEST_HAVE_catchall_element`; partial skip via exit `77`.
- Risks/study notes: Base test passes without catchall; catchall path coverage is environment-dependent.

## `sources/base-system/nftables/tests/shell/testcases/maps/0012map_0`
- Purpose: Tests map variables (`define`) used in named map elements and inline `vmap`.
- Important symbols/config: `define interfaces = { eth0, eth1 }`; key type `ifname : verdict`.
- Dependencies/integration: One-shot ruleset load.
- Risks/study notes: Focused on variable substitution correctness, not runtime behavior.

## `sources/base-system/nftables/tests/shell/testcases/maps/0012map_concat_0`
- Purpose: Tests `typeof` concat map with interval+counter in verdict mapping.
- Important symbols/config: `typeof ip saddr . meta mark : verdict`; interval range key for addr and mark.
- Dependencies/integration: Requires `NFT_TEST_HAVE_pipapo`.
- Risks/study notes: Good coverage for concat interval parser and internal set backend handling.

## `sources/base-system/nftables/tests/shell/testcases/maps/0013map_0`
- Purpose: Verifies interval concat verdict map in FORWARD hook with `vmap` lookup.
- Important symbols/config: Map `forwport` key `ipv4_addr . inet_proto . inet_service`; `counter` enabled.
- Dependencies/integration: Explicit `flush ruleset` and full table/chain/map/rule setup.
- Risks/study notes: Checks successful construction only, no packet-flow assertions.

## `sources/base-system/nftables/tests/shell/testcases/maps/0014destroy_0`
- Purpose: Tests `destroy map` semantics for non-existent and existent maps.
- Important symbols/config: Requires `NFT_TEST_HAVE_destroy`; `destroy` on missing map should pass.
- Dependencies/integration: Uses `#!/bin/bash -e`; command failure aborts immediately.
- Risks/study notes: Narrow API behavior test; doesn’t inspect post-state via listing.

## `sources/base-system/nftables/tests/shell/testcases/maps/0016map_leak_0`
- Purpose: Refcount/leak regression test when applying same ruleset repeatedly and flushing.
- Important symbols/config: Two phases: verdict map to `jump c`; stateful-object map (`counter` object reference).
- Dependencies/integration: Re-load same `RULESET` twice each phase, then `flush ruleset`.
- Risks/study notes: Leak detection is indirect (expects no failure/crash), not memory-instrumented here.

## `sources/base-system/nftables/tests/shell/testcases/maps/0017_map_variable_0`
- Purpose: Tests reusable map variable across multiple maps, with optional catchall element.
- Important symbols/config: `define x = { ... }`; `elements = $x` in maps `y` and `z`; conditional `CATCHALL`.
- Dependencies/integration: Uses `NFT_TEST_HAVE_catchall_element`; returns `77` when catchall unsupported.
- Risks/study notes: Partial-mode semantics differ slightly from full test (map content changes).

## `sources/base-system/nftables/tests/shell/testcases/maps/0018map_leak_timeout_0`
- Purpose: Leak/refcount regression with expiring map elements (`timeout`) and repeated additions.
- Important symbols/config: `timeout 3s`; `sleep 5` to force expiry; includes verdict and stateful-object map phases.
- Dependencies/integration: Marked slow (`NFT_TEST_SKIP_slow` comment); repeated apply + flush.
- Risks/study notes: Timing-sensitive; flaky behavior possible on heavily loaded systems.

## `sources/base-system/nftables/tests/shell/testcases/maps/0024named_objects_0`
- Purpose: Validates named object creation (counter/quota), map-to-object references, and rule usage.
- Important symbols/config: `map test { type ipv4_addr : quota }`; `counter name ... map {...}` and `quota name ... map @test`.
- Dependencies/integration: Post-check uses `reset counter inet x user321` and exact output compare.
- Risks/study notes: Also checks object scoping/reference bookkeeping via reset output.

## `sources/base-system/nftables/tests/shell/testcases/maps/0024named_objects_1`
- Purpose: Same domain as `_0`, but via `define`d map variables embedded in statements.
- Important symbols/config: `counter_map` and `quota_map` variables; `counter name ... map $counter_map`.
- Dependencies/integration: Single ruleset load path.
- Risks/study notes: Parser/substitution coverage only; no post-operation state checks.

## `sources/base-system/nftables/tests/shell/testcases/maps/0024named_objects_2`
- Purpose: Negative tests for invalid variable forms passed to `counter name ... map`.
- Important symbols/config: Iterates invalid `m` values (`"192.168.2.2"`, set literal without `key:value` map form).
- Dependencies/integration: Expects `$NFT` failure code `1` for each case.
- Risks/study notes: `rc` is not explicitly reset per iteration; behavior depends on command setting it each loop.

## `sources/base-system/nftables/tests/shell/testcases/maps/anon_objmap_concat`
- Purpose: Loads a prepared dump covering anonymous object-map concat behavior.
- Important symbols/config: `dumpfile=.../dumps/<basename>.nft`.
- Dependencies/integration: Requires `NFT_TEST_HAVE_pipapo`; delegates logic to external dump content.
- Risks/study notes: Core assertions live in dump file, not visible in this wrapper.

## `sources/base-system/nftables/tests/shell/testcases/maps/anonymous_snat_map_0`
- Purpose: Verifies inline anonymous map can be used in `snat` rule.
- Important symbols/config: `snat ip saddr map {1.1.1.1 : 2.2.2.2}`.
- Dependencies/integration: Creates `nat` table and `postrouting` chain before rule.
- Risks/study notes: Simple parser/semantic acceptance test.

## `sources/base-system/nftables/tests/shell/testcases/maps/anonymous_snat_map_1`
- Purpose: Same as `_0`, but map comes from a variable.
- Important symbols/config: `define m = {1.1.1.1 : 2.2.2.2}` then `snat ... map $m`.
- Dependencies/integration: One-shot table definition via heredoc.
- Risks/study notes: Validates variable expansion path for NAT map expressions.

## `sources/base-system/nftables/tests/shell/testcases/maps/anonymous_snat_map_2`
- Purpose: Negative tests for invalid variable values used as SNAT map.
- Important symbols/config: Invalid `m` values (`1.1.1.1`, `{1.1.1.1}`).
- Dependencies/integration: Expects each `$NFT` invocation to fail with rc `1`.
- Risks/study notes: Same `rc` reset caveat as other loop-based negatives.

## `sources/base-system/nftables/tests/shell/testcases/maps/delete_element`
- Purpose: Tests delete/add/delete operations on interval map with concatenated-like value type (`meta priority`).
- Important symbols/config: `typeof ct bytes : meta priority`; interval ranges as keys.
- Dependencies/integration: Full ruleset load, then direct element mutations.
- Risks/study notes: Checks both delete-by-key and delete-by-key:value forms.

## `sources/base-system/nftables/tests/shell/testcases/maps/delete_element_catchall`
- Purpose: Extends `delete_element` with catchall element mutation paths.
- Important symbols/config: Requires `NFT_TEST_HAVE_catchall_element`; manipulates `*` element lifecycle.
- Dependencies/integration: Same base map setup plus quoted commands for `*`.
- Risks/study notes: Exercises wildcard-specific transaction logic and value updates.

## `sources/base-system/nftables/tests/shell/testcases/maps/different_map_types_1`
- Purpose: Ensures map literal with mixed value dtypes is rejected.
- Important symbols/config: Attempted map `{ 22 : 1, 23 : 192.168.0.1 }` in `meta mark set ...`.
- Dependencies/integration: Declares table/chain then adds invalid rule.
- Risks/study notes: Success criterion is failure of rule add; script exits `1` if parser wrongly accepts it.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_catchall_delete_undo`
- Purpose: Regression for catchall element chain-refcount rollback on aborted transactions.
- Important symbols/config: Uses `--check` abort paths; helper `assert_delete()` expects chain deletion to fail while referenced.
- Dependencies/integration: Requires catchall support; references kernel commit in comment.
- Risks/study notes: High-value transactional integrity test; failure implies use-count corruption.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_catchall_double_deactivate`
- Purpose: Regression test for double deactivation around catchall + map deletion sequences.
- Important symbols/config: Multiple failing command sequences intentionally redirected to `/dev/null`.
- Dependencies/integration: Requires catchall support; final `flush map` + `delete map` must succeed.
- Risks/study notes: Distinguishes expected-fail intermediate paths from expected-success cleanup.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_catchall_double_free`
- Purpose: Stress/regression for potential double-free with catchall elements + timeout + concat interval map.
- Important symbols/config: `flags interval,timeout; timeout 1s`; sleep windows between operations.
- Dependencies/integration: Requires catchall support; adds subsequent non-catchall elements after expiry.
- Risks/study notes: Timing-dependent memory-lifecycle test; mostly crash/corruption detector.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_catchall_double_free_2`
- Purpose: Ensures repeated deletion of same catchall element in one transaction aborts cleanly.
- Important symbols/config: Two identical `delete element ... { * }` commands in one batch.
- Dependencies/integration: Requires catchall support; expects final `$?` equals `1`.
- Risks/study notes: Validates abort handling and no double free on duplicate delete intent.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_catchall_refcount_underflow`
- Purpose: Regression for catchall pending-walk/refcount underflow in mixed delete/add/delete-map check transaction.
- Important symbols/config: Uses `--check` only; map with `* : accept` then staged modifications.
- Dependencies/integration: Requires catchall support; references kernel commit in comment.
- Risks/study notes: No final list/diff, but strong transactional safety coverage.

## `sources/base-system/nftables/tests/shell/testcases/maps/map_with_flags_0`
- Purpose: Smoke test for map creation with `flags timeout`.
- Important symbols/config: `add map x y { type ipv4_addr : ipv4_addr; flags timeout; }`.
- Dependencies/integration: Minimal setup (`add table`, `add map`).
- Risks/study notes: Pure syntax/feature-availability check.

## `sources/base-system/nftables/tests/shell/testcases/maps/named_ct_objects`
- Purpose: Comprehensive named conntrack object mapping test (expectation/helper/timeout objects in maps and rules).
- Important symbols/config: Multiple map object dtypes (`ct expectation`, `ct helper`, `ct timeout`), set of helper names, positive+negative rule checks.
- Dependencies/integration: Requires `NFT_TEST_HAVE_cttimeout` and `NFT_TEST_HAVE_ctexpect`; uses helper functions `must_fail`/`must_work`.
- Risks/study notes: Broad semantic coverage; negative checks enforce family/type compatibility (e.g., IPv4 selector against IPv6-keyed map).

## `sources/base-system/nftables/tests/shell/testcases/maps/named_limits`
- Purpose: Tests map elements pointing to named limiters and duplicate-key semantics for `add` vs `create`.
- Important symbols/config: Utility funcs `add_add_then_create`, `add_create_dupe`, `delete`; uses external dump setup.
- Dependencies/integration: Requires pipapo; relies on `inet filter` objects from dump file.
- Risks/study notes: Encodes nuanced expected errno behavior (`add` idempotent, `create` duplicate must fail).

## `sources/base-system/nftables/tests/shell/testcases/maps/named_snat_map_0`
- Purpose: Validates SNAT using a named IPv4→IPv4 map reference.
- Important symbols/config: Creates map `m`, inserts element, applies `snat ip saddr map @m`.
- Dependencies/integration: Builds minimal NAT table/chain.
- Risks/study notes: Simple named-map NAT integration smoke test.

## `sources/base-system/nftables/tests/shell/testcases/maps/nat_addr_port`
- Purpose: Large semantic matrix for DNAT addr/port map typing across `ip`, `ip6`, and `inet` families.
- Important symbols/config: Includes valid skeletons plus many must-fail cases (missing L4 proto checks, wrong family maps, invalid map value tuple shape).
- Dependencies/integration: Gated partial skip via `NFT_TEST_HAVE_inet_nat`; heavy use of direct `add rule` failure assertions.
- Risks/study notes: High coverage for NAT type-checking rules; failure messages not inspected, only exit status.

## `sources/base-system/nftables/tests/shell/testcases/maps/open-interval-anonymous_0`
- Purpose: Validates anonymous interval map behavior with open/closed interval boundaries and overlap detection.
- Important symbols/config: Series of `add rule ... map { range : value ... }` checks with explicit pass/fail expectations.
- Dependencies/integration: Starts from minimal table/chain; manual `$?` checks after each command.
- Risks/study notes: Good edge-case coverage for adjacency/ordering/overlap semantics.

## `sources/base-system/nftables/tests/shell/testcases/maps/pipapo_double_flush`
- Purpose: Regression for repeated `flush map` operations on pipapo interval concat verdict map.
- Important symbols/config: Map key `ipv4_addr . ipv4_addr`; loop adds many ranged elements, then flushes multiple times in one batch.
- Dependencies/integration: Requires pipapo; uses both single commands and heredoc batch.
- Risks/study notes: Targets flush lifecycle robustness and idempotency under non-trivial content.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_integer_0`
- Purpose: Tests integer/raw-expression `typeof` maps and vmap usage.
- Important symbols/config: `typeof udp length . @ih,32,32 : verdict`; interval and exact element forms.
- Dependencies/integration: Requires pipapo; includes pre-`set -e` add/delete commands before full ruleset load.
- Risks/study notes: Early commands can fail silently (before `set -e`), so strict verification is mainly final ruleset acceptance.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_maps_0`
- Purpose: Verifies `typeof` inference for string/integer/concat keys and normalized output rendering.
- Important symbols/config: Maps for `osf name`, `vlan id`, tuple keys, ipsec reqid+iifname; compares `INPUT` vs canonical `EXPECTED`.
- Dependencies/integration: Requires IPsec support; optional OSF clause controlled by `NFT_TEST_HAVE_osf`; strict diff-based check.
- Risks/study notes: Strong parser+normalizer test; partial skip when OSF unavailable.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_maps_add_delete`
- Purpose: Dynamic map add/delete/timeout behavior test using `typeof` map and live traffic trigger.
- Important symbols/config: `map dynmark` with `counter`, `size 64`, `timeout 5m`; chain actions add and delete entries; optional lookup conditions.
- Dependencies/integration: Requires dynset delete support; uses `ping` on loopback and `get element`; conditional reduced mode via `NFT_TEST_HAVE_map_lookup`.
- Risks/study notes: Runtime/network dependent (needs `lo` up, ping available); timeout check (`sleep 3`) can be timing-sensitive.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_maps_concat`
- Purpose: Wrapper to load dump-based concat `typeof` map test.
- Important symbols/config: `dumpfile=.../dumps/<basename>.nft`.
- Dependencies/integration: Delegates assertions to dump content.
- Risks/study notes: Minimal local logic; inspect dump for exact semantics.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_maps_concat_update_0`
- Purpose: Ensures `update` statement stringification includes both concatenated key and data expressions.
- Important symbols/config: Map `pinned` with `typeof ip saddr . ct original proto-dst : ip daddr . tcp dport`; update with timeout.
- Dependencies/integration: Single parse/load of expected ruleset text.
- Risks/study notes: Primarily formatter/parser regression; no live packet checks.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_maps_update_0`
- Purpose: Regression to ensure `update` on map data does not emit/interpret “invalid dtype”.
- Important symbols/config: One classic typed map and one `typeof` map; two `update @map { ... }` rules.
- Dependencies/integration: One-shot ruleset load.
- Risks/study notes: Targets parser/type-resolution path in update statements.

## `sources/base-system/nftables/tests/shell/testcases/maps/typeof_raw_0`
- Purpose: Tests `typeof` map keys combining normal fields and raw payload expressions.
- Important symbols/config: `typeof ip saddr . @ih,32,32 : verdict`; chain uses `@nh,32,32`; add/delete element operations post-load.
- Dependencies/integration: Requires successful parsing of raw extractor syntax in map keys.
- Risks/study notes: Mix of named map + anonymous vmap ensures both declaration and inline usage paths.

## `sources/base-system/nftables/tests/shell/testcases/maps/vmap_mark_bitwise_0`
- Purpose: Tests bitwise-transformed `meta mark` as map key for verdict and named counter-object mapping.
- Important symbols/config: `meta mark >> 8 & 0xf vmap @sctm_o0`; `counter name ... map @sctm_o1`.
- Dependencies/integration: Requires `NFT_TEST_HAVE_bitshift`; full ruleset load only.
- Risks/study notes: Script defines `chain SET_ctmark_RPLYroute` twice; behavior depends on nft handling of duplicate chain declarations.

## `sources/base-system/nftables/tests/shell/testcases/maps/vmap_timeout`
- Purpose: Stress test for timeout-enabled verdict maps with randomized bulk inserts, updates, duplicates, and expiry.
- Important symbols/config: 100 iterations; random `timeout`/`expires`; constructs `portmap` and concat `portaddrmap`; deliberate duplicate-create failures for `i>90`.
- Dependencies/integration: Slow test; optional catchall additions when supported; final `sleep 5` for expiry.
- Risks/study notes: High nondeterminism from `RANDOM` and timing; good at surfacing race/GC/duplicate-handling bugs.

## `sources/base-system/nftables/tests/shell/testcases/maps/vmap_timeout_2`
- Purpose: Regression for timeout-chain reference cleanup in non-commit paths (`--check`) and no-transaction reinsert paths.
- Important symbols/config: Interval timeout verdict map in IPv6 table; chain deletion expected to fail before expiry and succeed after GC-triggering operations.
- Dependencies/integration: Uses explicit `die()` diagnostics and stepwise assertions; no feature macro guard in file.
- Risks/study notes: Timing (`sleep 3`) and GC behavior sensitive; specifically targets stale chain-use references.

## `sources/base-system/nftables/tests/shell/testcases/maps/vmap_unary`
- Purpose: Tests unary/concat-like `typeof` key with IPsec reqid + interface in verdict vmap.
- Important symbols/config: `typeof ipsec in reqid . iif : verdict`; interval map used in INPUT hook.
- Dependencies/integration: Requires pipapo backend support.
- Risks/study notes: Parser/type support coverage for IPsec expression + interface key composition.

