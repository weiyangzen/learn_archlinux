# Research: sources/base-system/nftables/tests/shell/testcases/sets/dumps/0014malformed_set_is_not_defined_0.json-nft

Source group: `group-004247-914da883bfec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0001named_interval_0.json-nft`
- Purpose: canonical JSON dump for named interval sets across IPv4/IPv6/proto/service plus rule references; Symbols/config: sets `s1..s4`, `flags: interval`, mixed `range`/`prefix`, chain `c`; Dependencies/integration: validates parser/serializer and rule-to-set binding in `inet` table; Risks/study: interval boundary handling and cross-protocol payload-field mapping (`ip protocol` vs `ip6 nexthdr`).

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0001named_interval_0.nft`
- Purpose: text ruleset equivalent of the JSON fixture; Symbols/config: same `s1..s4`, chain `c` with `@set` matches; Dependencies/integration: checks nft CLI formatting round-trip to JSON form; Risks/study: normalization of interval syntax and multi-line element pretty-printing.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0002named_interval_automerging_0.json-nft`
- Purpose: verifies interval set with adjacent prefixes stored explicitly; Symbols/config: `ip` table `t`, set `s`, `interval` flag, two `/24` elements; Dependencies/integration: auto-merge behavior exercised by dump pipeline; Risks/study: whether adjacent intervals merge or remain discrete in dump output.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0002named_interval_automerging_0.nft`
- Purpose: human-readable fixture for automerge case; Symbols/config: set `s` with two contiguous prefixes; Dependencies/integration: CLI printer parity with JSON; Risks/study: expected non-collapsed representation despite merge-capable flag.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0003named_interval_missing_flag_0.json-nft`
- Purpose: negative/edge case for set created without interval flag; Symbols/config: plain `ipv4_addr` set `s`; Dependencies/integration: baseline object dump for missing-flag paths; Risks/study: consumers must not infer interval semantics from type alone.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0003named_interval_missing_flag_0.nft`
- Purpose: nft syntax counterpart of missing interval flag case; Symbols/config: minimal set block without `flags`; Dependencies/integration: parser acceptance of minimal declaration; Risks/study: easy confusion with interval tests if flags are omitted.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0004named_interval_shadow_0.json-nft`
- Purpose: interval prefix shadowing scenario (IPv6 /64); Symbols/config: set `s`, `interval`, one prefix; Dependencies/integration: postprocessing/optimization correctness for covered ranges; Risks/study: shadow elimination vs preservation rules.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0004named_interval_shadow_0.nft`
- Purpose: text fixture for shadow test (/64 variant); Symbols/config: `fe00::/64`; Dependencies/integration: pretty-printer symmetry; Risks/study: compare with 0005 (/48) to study masking breadth effects.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0005named_interval_shadow_0.json-nft`
- Purpose: second shadowing variant using broader prefix; Symbols/config: `fe00::/48`; Dependencies/integration: interval canonicalization for larger supernets; Risks/study: handling of supernet overlap in interval trees.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0005named_interval_shadow_0.nft`
- Purpose: nft form of /48 shadow case; Symbols/config: same single interval element; Dependencies/integration: serializer parity; Risks/study: confirm no unintended split/merge in output.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0006create_set_0.json-nft`
- Purpose: baseline create-set dump; Symbols/config: table `t`, set `s` type `ipv4_addr`; Dependencies/integration: minimal create path in netlink/json; Risks/study: use as control when diagnosing create failures.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0006create_set_0.nft`
- Purpose: minimal nft create-set script; Symbols/config: no flags/elements; Dependencies/integration: parser baseline; Risks/study: distinguishes declaration issues from element handling issues.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0007create_element_0.json-nft`
- Purpose: create set with one element; Symbols/config: set `s`, `elem: ["1.1.1.1"]`; Dependencies/integration: element encoding path; Risks/study: simple membership fixture for regression bisecting.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0007create_element_0.nft`
- Purpose: text counterpart for single-element create; Symbols/config: `elements = { 1.1.1.1 }`; Dependencies/integration: parser/formatter round-trip; Risks/study: confirms scalar element syntax.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0008comments_interval_0.json-nft`
- Purpose: comment support on interval-set element; Symbols/config: `flags: interval`, element wrapped with `elem.val` and `comment`; Dependencies/integration: statement metadata serialization; Risks/study: nested element object shape differs from scalar `elem`.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0008comments_interval_0.nft`
- Purpose: nft notation for commented interval element; Symbols/config: `1.1.1.1 comment "test"`; Dependencies/integration: comment token persistence across dumps; Risks/study: quote escaping and comment retention.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0008create_verdict_map_0.json-nft`
- Purpose: verdict map creation and use via `vmap`; Symbols/config: map `sourcemap` (`ipv4_addr -> verdict`), jump target chain `c`, rule in `postrouting`; Dependencies/integration: named-object resolution (map and chain) and verdict expression encoding; Risks/study: chain existence ordering and map->jump serialization.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0008create_verdict_map_0.nft`
- Purpose: nft form of verdict-map flow; Symbols/config: `type ipv4_addr : verdict`, `ip saddr vmap @sourcemap`; Dependencies/integration: runtime jump dispatch via map lookup; Risks/study: verify jump chain references remain valid on restore.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0009comments_timeout_0.json-nft`
- Purpose: comment support with timeout-flagged set; Symbols/config: `flags: timeout`, commented element; Dependencies/integration: interaction of per-element metadata with timeout-capable set; Risks/study: ensure comment does not affect expiration metadata.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0009comments_timeout_0.nft`
- Purpose: text fixture for timeout+comment; Symbols/config: `flags timeout`, element comment; Dependencies/integration: syntax parity with JSON nesting; Risks/study: ambiguity between set-level and element-level options.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0010comments_0.json-nft`
- Purpose: generic comments on non-flagged set elements (IPv6); Symbols/config: set `s`, element `::1` with comment; Dependencies/integration: base comment support independent of interval/timeout; Risks/study: IPv6 literal formatting with comments.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0010comments_0.nft`
- Purpose: nft syntax for simple commented element; Symbols/config: `::1 comment "test"`; Dependencies/integration: pretty-print consistency; Risks/study: comment order in element token stream.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0011add_many_elements_0.nodump`
- Purpose: marker for testcase expecting no dump artifact; Symbols/config: empty file; Dependencies/integration: harness behavior when dump is intentionally absent; Risks/study: do not treat emptiness as parse failure.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0012add_delete_many_elements_0.json-nft`
- Purpose: post add/delete stress leaves empty set declaration; Symbols/config: table `x`, set `y`; Dependencies/integration: confirms cleanup semantics after bulk ops; Risks/study: silent element leak if internal GC fails.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0012add_delete_many_elements_0.nft`
- Purpose: text mirror of emptied set state; Symbols/config: `type ipv4_addr` only; Dependencies/integration: ensures dump doesn’t retain removed elems; Risks/study: check for stale count comments (none here).

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0013add_delete_many_elements_0.json-nft`
- Purpose: second variant of bulk add/delete end state; Symbols/config: same minimal `x/y`; Dependencies/integration: deterministic behavior across runs/seeds; Risks/study: potential non-determinism hidden by identical final dump.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0013add_delete_many_elements_0.nft`
- Purpose: nft equivalent of 0013 final state; Symbols/config: empty set declaration; Dependencies/integration: parser baseline for recovered state; Risks/study: same as 0012, used for repeatability.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0014malformed_set_is_not_defined_0.json-nft`
- Purpose: malformed input should yield no objects beyond metainfo; Symbols/config: only `metainfo`; Dependencies/integration: error-path dump sanitizer; Risks/study: tooling must distinguish “empty valid dump” vs “failed testcase”.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0014malformed_set_is_not_defined_0.nft`
- Purpose: intentionally empty text artifact for malformed scenario; Symbols/config: blank; Dependencies/integration: harness expects no ruleset output; Risks/study: avoid false positives from whitespace-only diffs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0015rulesetflush_0.json-nft`
- Purpose: validates ruleset flush/selective survival across tables; Symbols/config: table `ip t` with chain, plus `inet filter` interval set; Dependencies/integration: multi-table object lifecycle; Risks/study: flush scope mistakes can delete wrong family objects.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0015rulesetflush_0.nft`
- Purpose: text form of mixed-table post-flush state; Symbols/config: empty chain `c`, set `blacklist_v4`; Dependencies/integration: verifies preserved objects rendered correctly; Risks/study: family separation (`ip` vs `inet`) is critical.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0016element_leak_0.json-nft`
- Purpose: leak regression fixture with bounded-size set and one element; Symbols/config: `size:2`, elem `1.1.1.1`; Dependencies/integration: allocator/accounting path for add/remove; Risks/study: mismatch between `size` and live count hints leak bugs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0016element_leak_0.nft`
- Purpose: human output with explicit count comment; Symbols/config: `size 2 # count 1`; Dependencies/integration: count annotation aids state verification; Risks/study: comments are printer-generated, not config input.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0017add_after_flush_0.json-nft`
- Purpose: ensures add-after-flush still leaves consistent set state; Symbols/config: same as 0016; Dependencies/integration: flush/recreate/add transaction order; Risks/study: stale handles after flush can corrupt updates.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0017add_after_flush_0.nft`
- Purpose: text mirror for add-after-flush case; Symbols/config: `size 2 # count 1`; Dependencies/integration: confirms post-flush add path; Risks/study: compare with 0016 to isolate flush effect.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0018set_check_size_1.json-nft`
- Purpose: size enforcement fixture where set reaches exact capacity; Symbols/config: `size:2`, two elems; Dependencies/integration: add validation at boundary; Risks/study: off-by-one acceptance/rejection bugs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0018set_check_size_1.nft`
- Purpose: text counterpart showing full occupancy; Symbols/config: `# count 2`; Dependencies/integration: formatter indicates occupancy for assertions; Risks/study: count comments may vary by version.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0019set_check_size_0.json-nft`
- Purpose: alternate branch of size-check testcase with same final shape; Symbols/config: identical to 0018; Dependencies/integration: likely tests failure before reaching this stable dump; Risks/study: identical dump means semantics differ in test script, not artifact.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0019set_check_size_0.nft`
- Purpose: nft mirror of 0019; Symbols/config: same two-element size-2 set; Dependencies/integration: baseline for compare mode tests; Risks/study: requires external testcase context to know pass condition.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0020comments_0.json-nft`
- Purpose: element comments for service-port sets; Symbols/config: `inet_service` value `22` with comment; Dependencies/integration: integer-key comment handling; Risks/study: port numeric rendering consistency.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0020comments_0.nft`
- Purpose: text form of commented service element; Symbols/config: `22 comment "test"`; Dependencies/integration: parser stores comment metadata; Risks/study: verify no implicit protocol typing is introduced.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0021nesting_0.json-nft`
- Purpose: anonymous inline set nesting inside rule expression; Symbols/config: `match.right.set` contains three prefixes; Dependencies/integration: expression serializer for inline set literals; Risks/study: no named set handle means dedup/merge behavior differs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0021nesting_0.nft`
- Purpose: compact nft inline-set syntax for same rule; Symbols/config: `ip saddr { ... }`; Dependencies/integration: parser path for anonymous sets; Risks/study: inline sets can hide interval/constant defaults.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0022type_selective_flush_0.json-nft`
- Purpose: mixed object types (set/map/dynamic set) for selective flush-by-type behavior; Symbols/config: set `s`, map `m`, dynamic set `f`, rule with `add @f { ... limit ... }`; Dependencies/integration: dynamic stmt encoding and object-type filtering; Risks/study: deleting one type must preserve others and rule references.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0022type_selective_flush_0.nft`
- Purpose: nft mirror emphasizing dynamic set update syntax; Symbols/config: `flags dynamic`, `limit rate 10/second burst 5`; Dependencies/integration: tests statement blocks inside `add`; Risks/study: rate/burst units normalization.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0023incomplete_add_set_command_0.json-nft`
- Purpose: incomplete command leaves only table object; Symbols/config: table `t` only; Dependencies/integration: parser error recovery and safe partial-apply behavior; Risks/study: partial state persistence can surprise callers.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0023incomplete_add_set_command_0.nft`
- Purpose: empty table script representing recovered state; Symbols/config: table block with no children; Dependencies/integration: dump generator handles sparse table; Risks/study: distinguish from intentionally empty config.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0024named_objects_0.json-nft`
- Purpose: complex named object wiring (`counter`, `quota`, map-to-quota, rule-local map literals); Symbols/config: named counters/quotas, map `test` to `quota`, chain `y` with `counter map` and `quota map`; Dependencies/integration: named stateful object resolution and per-key statement application; Risks/study: name collisions (`user123` used by different object types) and map value typing.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0024synproxy_0.json-nft`
- Purpose: named synproxy objects and map-driven selection; Symbols/config: two `synproxy` definitions, interval map `test2`, rule using inline synproxy map; Dependencies/integration: synproxy named object subsystem + set/map serialization; Risks/study: quoted name handling and protocol-feature availability.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0024synproxy_0.nft`
- Purpose: nft textual representation for synproxy named-object mapping; Symbols/config: `synproxy name ip saddr map { ... }`; Dependencies/integration: parser supports synproxy profiles and map refs; Risks/study: option flags (`timestamp`, `sack-perm`) must round-trip exactly.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0025anonymous_set_0.json-nft`
- Purpose: anonymous sets in rule matches for IPs and ports; Symbols/config: inline address set and inline service set with additional `oifname`/counter; Dependencies/integration: expression-level set literals within multi-match rules; Risks/study: order of match expressions affects semantic equivalence on restore.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0025anonymous_set_0.nft`
- Purpose: concise CLI form of anonymous sets; Symbols/config: `ip daddr { ... }`, `tcp dport { 22, 23 }`; Dependencies/integration: anonymous set parsing in normal rule path; Risks/study: no named handles means hard to audit reuse.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0026named_limit_0.json-nft`
- Purpose: named `limit` object and map-based selection by dport; Symbols/config: `limit http-traffic`, rule with inline `map` 80/443 -> named limit; Dependencies/integration: named rate-limiter objects + map value type `limit`; Risks/study: burst defaults may differ between text and json unless explicit.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0026named_limit_0.nft`
- Purpose: nft syntax for named limit mapping; Symbols/config: `limit name tcp dport map { ... }`; Dependencies/integration: cross-object name lookup inside statement; Risks/study: quoted-string requirement for object names in maps.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0027ipv6_maps_ipv4_0.json-nft`
- Purpose: tests IPv4-mapped IPv6 prefix in interval set; Symbols/config: `::ffff:0.0.0.0/96`; Dependencies/integration: address parser and mixed-notation normalization; Risks/study: canonical text format may vary, must preserve semantic prefix.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0027ipv6_maps_ipv4_0.nft`
- Purpose: text output for IPv4-mapped IPv6 interval; Symbols/config: same mapped prefix; Dependencies/integration: printer keeps mapped notation; Risks/study: potential conversion to pure-hex style in other versions.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0028autoselect_0.json-nft`
- Purpose: dynamic set backend autoselection across key types/sizes; Symbols/config: sets `s1/s2/s3` with `dynamic`, sizes 65535/1024, add statements from payload fields; Dependencies/integration: runtime set update path and backend chooser; Risks/study: performance/algorithm differences by size key-space.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0028autoselect_0.nft`
- Purpose: nft mirror for autoselect test; Symbols/config: repeated `iifname "foobar" add @sX {...}`; Dependencies/integration: statement parser for dynamic adds; Risks/study: identical predicate with different sets isolates backend effect.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0028delete_handle_0.json-nft`
- Purpose: tests deleting by handle/name with mixed set attributes; Symbols/config: sets `x/y/z`, timeout on `y`, `constant,interval` on `z`; Dependencies/integration: object metadata richness for delete operations; Risks/study: handle stability and flag ordering.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0028delete_handle_0.nft`
- Purpose: textual equivalent for delete-handle state; Symbols/config: `timeout 3h45s`, combined flags; Dependencies/integration: duration formatting round-trip; Risks/study: human duration vs raw seconds conversion.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0029named_ifname_dtype_0.nft`
- Purpose: comprehensive ifname/typeof/concat data-type coverage; Symbols/config: sets `s/sc/nv/z/m`, maps `cz/cm`, chain `c` with various tuple matches; Dependencies/integration: datatype inference (`typeof`) and concat-key map/set resolution; Risks/study: interface-name wildcard semantics and mark width/endian handling.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0030add_many_elements_interval_0.nodump`
- Purpose: no-dump marker for bulk interval-element testcase; Symbols/config: empty; Dependencies/integration: harness should skip artifact compare; Risks/study: failures must be read from test logs, not dumps.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0031set_timeout_size_0.nodump`
- Purpose: placeholder for timeout+size behavior test without dump; Symbols/config: empty; Dependencies/integration: runtime semantics tested externally; Risks/study: dump absence can hide state drift if harness misconfigured.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0032restore_set_simple_0.json-nft`
- Purpose: restore path for concatenated set types; Symbols/config: `setA` type triple concat, `setB` double concat, both `timeout`; Dependencies/integration: restore parser for flattened type arrays; Risks/study: concat order is semantic, must stay stable.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0032restore_set_simple_0.nft`
- Purpose: nft restore syntax for same concat sets; Symbols/config: `type a . b . c`; Dependencies/integration: dot-concat type grammar; Risks/study: mismatch between restore and add paths can break compatibility.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0033add_set_simple_flat_0.json-nft`
- Purpose: add path equivalent of 0032 (flat concatenated types); Symbols/config: same `setA/setB`; Dependencies/integration: verifies add and restore produce same internal model; Risks/study: dedup of repeated type declarations.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0033add_set_simple_flat_0.nft`
- Purpose: nft counterpart for flat add test; Symbols/config: identical type concat and timeout flags; Dependencies/integration: parser normalization consistency; Risks/study: easy baseline for regression diffing.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0034get_element_0.json-nft`
- Purpose: exercises `get element` serialization for scalar, range, prefix, and concat interval elements; Symbols/config: sets `s`, `ips`, `cs`; Dependencies/integration: element query output across datatypes; Risks/study: mixed element forms in one set can trigger sort/canonicalization edge cases.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0034get_element_0.nft`
- Purpose: text rendering of heterogeneous interval elements; Symbols/config: explicit ranges/prefixes and tuple ranges; Dependencies/integration: printer canonical form for queried elements; Risks/study: line wrapping may obscure tuple boundaries.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0035add_set_elements_flat_0.json-nft`
- Purpose: add elements to interval set then final empty-of-elements declaration; Symbols/config: set `y` with `flags interval`; Dependencies/integration: post-operation flattening/cleanup; Risks/study: missing elements may mean full delete or failed add depending on script context.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0035add_set_elements_flat_0.nft`
- Purpose: text mirror of interval set metadata only; Symbols/config: type+flag no elems; Dependencies/integration: baseline for add/remove flatten test; Risks/study: requires testcase script to know expected transition.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0036add_set_element_expiration_0.nodump`
- Purpose: no-dump marker for expiration-specific element add test; Symbols/config: empty; Dependencies/integration: likely timing-sensitive, validated via runtime checks; Risks/study: nondeterministic timing if run under load.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0037_set_with_inet_service_0.json-nft`
- Purpose: concat set with `ipv4_addr . inet_proto . inet_service` used in forwarding decision; Symbols/config: `myset` elements and `ct state` gating rules; Dependencies/integration: tuple matching with transport header field `th dport`; Risks/study: protocol/port tuple correctness for TCP/UDP combinations.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0037_set_with_inet_service_0.nft`
- Purpose: textual form of 3-field concat set policy; Symbols/config: `ct state new` + tuple lookup `@myset`; Dependencies/integration: forward-hook rule evaluation order; Risks/study: stateful rules can mask tuple-match bugs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0038meter_list_0.json-nft`
- Purpose: meter-like dynamic set updates with limit statements; Symbols/config: dynamic sets `s`/`m`, rule `tcp dport 80 add @m { ip saddr limit ... }`; Dependencies/integration: dynset stmt-list encoding; Risks/study: memory pressure from unbounded key churn.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0038meter_list_0.nft`
- Purpose: nft syntax for dynamic meter list behavior; Symbols/config: `flags dynamic`/`timeout` split across sets; Dependencies/integration: add-with-limit statement block; Risks/study: distinction between tracking set and active meter set.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0039delete_interval_0.json-nft`
- Purpose: interval delete edge around end-address singleton; Symbols/config: range `...0-...254` plus `...255`; Dependencies/integration: interval boundary and point-element coexistence; Risks/study: off-by-one on closed interval endpoints.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0039delete_interval_0.nft`
- Purpose: text rendering of boundary interval case; Symbols/config: contiguous near-/24 coverage split into range+single; Dependencies/integration: parser must keep two distinct elements; Risks/study: auto-merge could accidentally collapse semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0040get_host_endian_elements_0.json-nft`
- Purpose: host-endian numeric element retrieval for `mark` type interval set; Symbols/config: range `35-66`, singleton `4919`; Dependencies/integration: endian conversion layer between kernel/user representation; Risks/study: hex/decimal mismatches across frontends.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0040get_host_endian_elements_0.nft`
- Purpose: nft output with hex-form marks; Symbols/config: `0x00000023-0x00000042`, `0x00001337`; Dependencies/integration: pretty-printer numeric base policy; Risks/study: semantic equality despite base representation differences.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0041interval_0.json-nft`
- Purpose: minimal interval set with single scalar element; Symbols/config: `flags interval`, one IPv4 value; Dependencies/integration: baseline interval storage not requiring range object; Risks/study: singletons in interval sets may be canonicalized differently.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0041interval_0.nft`
- Purpose: text counterpart of minimal interval singleton; Symbols/config: element `192.168.2.196`; Dependencies/integration: parser accepts singleton in interval context; Risks/study: watch for implicit start/end expansion.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0042update_set_0.json-nft`
- Purpose: combine membership check and dynamic add with per-element counter in one rule; Symbols/config: static `set1`, dynamic `set2`, rule `ether daddr @set1 add @set2 { ether daddr counter }`; Dependencies/integration: dynset update pipeline plus L2 payload extraction; Risks/study: same key source used for match and update can create feedback loops.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0042update_set_0.nft`
- Purpose: nft representation of update-set composite rule; Symbols/config: `size 65535 flags dynamic`; Dependencies/integration: statement-block parser for counter side-effect; Risks/study: MAC address type handling across families.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0043concatenated_ranges_0.json-nft`
- Purpose: interval+timeout map with concatenated key and mark-mangle lookup; Symbols/config: map `test` type `mark . inet_service . inet_proto : mark`, rule sets `meta mark` via map; Dependencies/integration: concat-key map lookup in mangle expression; Risks/study: timeout on map entries and concat ordering correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0043concatenated_ranges_0.nft`
- Purpose: text form of concat-range map in output chain; Symbols/config: `meta mark set ... map @test`; Dependencies/integration: output-hook mangle semantics; Risks/study: `meta l4proto` consistency with TCP dport field.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0043concatenated_ranges_1.json-nft`
- Purpose: large-scale stress fixture for concatenated interval ranges (IPv6+IPv6 and IPv4+IPv4); Symbols/config: hundreds of prefix/range tuples in set `s`; Dependencies/integration: netlink message sizing, parser scalability, interval tree complexity; Risks/study: high memory/time cost and potential stack-depth issues in recursive handling.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0043concatenated_ranges_1.nft`
- Purpose: huge textual dump matching stress JSON data; Symbols/config: long `elements` list for two tables/families; Dependencies/integration: pretty-printer chunking and deterministic ordering; Risks/study: diff noise and truncation risk in tooling.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0044interval_overlap_0.nodump`
- Purpose: no-dump marker for overlap detection scenario; Symbols/config: empty; Dependencies/integration: likely expects command failure, not state dump; Risks/study: must read exit code/assertions from testcase harness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0044interval_overlap_1.json-nft`
- Purpose: large sparse interval set (many singleton ports) to verify overlap logic/performance; Symbols/config: `inet_service` interval set with extensive element list; Dependencies/integration: interval dedup/sort and storage scaling; Risks/study: O(n²) pitfalls and accidental merge of near values.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0044interval_overlap_1.nft`
- Purpose: text mirror of large overlap dataset; Symbols/config: giant singleton port list; Dependencies/integration: printer stability for very long sets; Risks/study: manual review is impractical, rely on machine diff.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0045concat_ipv4_service.json-nft`
- Purpose: dynamic timeout set with concat key and runtime add containing literal service component; Symbols/config: set `s` type `ipv4_addr . inet_service`, `flags timeout,dynamic`, rule adds `ip saddr . 22 timeout 60`; Dependencies/integration: dynset element object with nested timeout; Risks/study: per-element timeout override vs set default semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0045concat_ipv4_service.nft`
- Purpose: nft representation of concat dynamic add; Symbols/config: `add @s { ip saddr . 22 timeout 1m }`; Dependencies/integration: duration formatting normalization; Risks/study: count comment indicates runtime occupancy, not static config.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0046netmap_0.json-nft`
- Purpose: NAT `netmap` via map/prefix for IPv4 and IPv6; Symbols/config: SNAT with `flags: netmap`, `type_flags: prefix`, per-family tables/chains; Dependencies/integration: NAT engine + map lookup + prefix-preserving translation; Risks/study: family-specific payload selectors and prefix length compatibility.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0046netmap_0.nft`
- Purpose: text form of netmap SNAT rules; Symbols/config: `snat ip prefix to ... map {...}` and ip6 equivalent; Dependencies/integration: dst/srcnat priority aliases rendered as `srcnat`; Risks/study: mis-specified prefix mode changes NAT semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0047nat_0.nft`
- Purpose: broad NAT mapping coverage (interval map values, concat keys, inline and named maps, inet/ip families); Symbols/config: map `y` with interval values, prerouting/postrouting chains with `dnat/snat`; Dependencies/integration: NAT + concat + interval map integration; Risks/study: complex tuple typing (`iifname . ip saddr`) and range mapping correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0048set_counters_0.json-nft`
- Purpose: set-level `counter` statement with per-element counter snapshots; Symbols/config: `typeof ip saddr`, set `y` elements each carry counters, rule `ip daddr @y`; Dependencies/integration: stateful element accounting serialization; Risks/study: snapshot values are mutable runtime state, diffs can be noisy.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0048set_counters_0.nft`
- Purpose: nft syntax for set counters fixture; Symbols/config: `counter` at set scope plus element-level `counter packets/bytes`; Dependencies/integration: readback of dynamic counters; Risks/study: counter zeroing behavior across reloads.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0049set_define_0.json-nft`
- Purpose: set declaration with `auto-merge` plus unrelated rule with anonymous port set; Symbols/config: `ip-block-4-test` interval/automerge, `input` rule `tcp dport {22,80,443} ct state new`; Dependencies/integration: coexistence of named interval set and anonymous literal sets; Risks/study: `auto-merge` should not alter singleton semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0049set_define_0.nft`
- Purpose: textual representation of define/automerge case; Symbols/config: `auto-merge` keyword explicit; Dependencies/integration: parser acceptance of set option ordering; Risks/study: keyword availability depends on nftables version.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0050set_define_1.json-nft`
- Purpose: failure/empty-output variant of set-define testcase; Symbols/config: metainfo only; Dependencies/integration: harness expects no persisted objects; Risks/study: hard to distinguish from skipped test without context.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0050set_define_1.nft`
- Purpose: blank textual artifact for failed/empty define path; Symbols/config: empty; Dependencies/integration: no ruleset should be produced; Risks/study: whitespace-only changes can break strict comparisons.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0051set_interval_counter_0.json-nft`
- Purpose: interval set with counters on interval element; Symbols/config: `flags interval`, `stmt counter`, element `192.168.2.0/24` with counter; Dependencies/integration: counter metadata on non-scalar interval values; Risks/study: per-prefix accounting correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0051set_interval_counter_0.nft`
- Purpose: nft form of interval-counter set; Symbols/config: set-level `counter` + element counter; Dependencies/integration: readback formatting for prefix counters; Risks/study: ensure counter attachment not lost on merge.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0052overlap_0.json-nft`
- Purpose: overlap/auto-merge sanity with distant singleton IPv4 values; Symbols/config: interval set `w_all`, `auto-merge`, two elements; Dependencies/integration: confirms non-overlapping values remain separate; Risks/study: unintended range expansion from merge logic.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0052overlap_0.nft`
- Purpose: text counterpart for overlap/automerge check; Symbols/config: `auto-merge` and two single IPs; Dependencies/integration: printer preserves scalar form; Risks/study: use with overlap-negative tests for contrast.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0053echo_0.json-nft`
- Purpose: straightforward rule serialization (meta + prefix + host + port + counter + accept); Symbols/config: chain `input` in `inet filter`; Dependencies/integration: baseline expression ordering and mixed matcher types; Risks/study: useful control file to detect unrelated serializer regressions.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0053echo_0.nft`
- Purpose: compact single-rule nft output; Symbols/config: chained predicates in one line; Dependencies/integration: formatting/echo behavior validation; Risks/study: line compaction can hide tokenization bugs.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0054comments_set_0.json-nft`
- Purpose: object-level comments on set and map definitions; Symbols/config: set `s` comment `"test"`, map `m` comment `"another test"` with `interval`; Dependencies/integration: comment attribute on named objects (not elements); Risks/study: comments must persist through export/import.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0054comments_set_0.nft`
- Purpose: nft syntax for object comments; Symbols/config: `comment "..."` in set/map blocks; Dependencies/integration: parser placement of comments after flags/type; Risks/study: comment ordering differences may still be semantically identical.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0055tcpflags_0.json-nft`
- Purpose: enumerates valid TCP flag combinations in constant set; Symbols/config: type `tcp_flag`, many OR-combined elements; Dependencies/integration: bitmask expression encoding and symbolic flag names; Risks/study: missing/extra combos can alter policy intent significantly.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0055tcpflags_0.nft`
- Purpose: readable bitwise flag-set fixture; Symbols/config: `fin | ack`, `syn`, `rst`, etc.; Dependencies/integration: textual bitwise operator parsing; Risks/study: operator precedence is fixed but readability can mislead reviewers.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0056dynamic_limit_0.json-nft`
- Purpose: expected-empty dump for dynamic-limit error/unsupported path; Symbols/config: metainfo only; Dependencies/integration: negative-path harness validation; Risks/study: requires test script to understand why no objects are present.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0056dynamic_limit_0.nft`
- Purpose: blank nft artifact for dynamic-limit case; Symbols/config: empty; Dependencies/integration: absence indicates command rejection/rollback; Risks/study: easy to misclassify as missing file generation bug.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0057set_create_fails_0.json-nft`
- Purpose: fixture around create-failure scenario but showing surviving set state; Symbols/config: `inet filter` set `test` size 65535 with one elem; Dependencies/integration: failure may happen after partial state transitions; Risks/study: test meaning depends on harness assertions, not dump alone.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0057set_create_fails_0.nft`
- Purpose: text mirror including occupancy comment; Symbols/config: `size 65535 # count 1`; Dependencies/integration: verifies dumped state consistency after failure path; Risks/study: high size vs low count can mask allocation issues.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0058_setupdate_timeout_0.json-nft`
- Purpose: dynamic timeout set updated with per-element timeout; Symbols/config: set `ssh_meter` timeout 30d, rule `add @ssh_meter { ip saddr timeout 30d }`; Dependencies/integration: dynset add + timeout propagation; Risks/study: unit conversion seconds↔duration and default-vs-explicit timeout precedence.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0058_setupdate_timeout_0.nft`
- Purpose: nft equivalent for timeout update case; Symbols/config: `flags dynamic,timeout`, `timeout 30d`; Dependencies/integration: update statement grammar; Risks/study: long timeouts sensitive to integer range handling.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0059set_update_multistmt_0.json-nft`
- Purpose: update dynamic timeout set with multi-statement payload (`limit` + `counter`); Symbols/config: set `y` timeout 1h, rule `update @y { ip daddr limit ... counter }`; Dependencies/integration: stmt-list serialization on `update`; Risks/study: statement ordering must be preserved.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0059set_update_multistmt_0.nft`
- Purpose: textual multi-stmt update fixture; Symbols/config: combined limit/counter block; Dependencies/integration: parser for chained element statements; Risks/study: subtle semantic shifts if parser reorders statements.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0060set_multistmt_0.json-nft`
- Purpose: static set with default per-element statements and explicit per-element state snapshots; Symbols/config: set-level `stmt` limit+counter, elements include counter data; Dependencies/integration: inheritance/override model for set element statements; Risks/study: duplicated state between default and element can diverge.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0060set_multistmt_0.nft`
- Purpose: nft representation of default+element multistmt; Symbols/config: `limit ... counter` at set scope and per-element; Dependencies/integration: serializer must emit both layers; Risks/study: verbose output can obscure effective policy.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0060set_multistmt_1.json-nft`
- Purpose: dynamic set with default `counter+quota` and per-element quota/counter usage; Symbols/config: set `y` dynamic size 65535, one element with `used` quota; Dependencies/integration: runtime accounting snapshot serialization; Risks/study: mutable counters/quotas make golden dumps brittle.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0060set_multistmt_1.nft`
- Purpose: text output for dynamic quota/counter multistmt; Symbols/config: `counter quota 500 bytes`, per-element overrides; Dependencies/integration: update rule with no extra stmt block; Risks/study: effective quota may differ per element from set default.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0061anonymous_automerge_0.json-nft`
- Purpose: anonymous interval range literal auto-merge behavior; Symbols/config: rule contains inline set range `1.1.1.1-1.1.1.2`; Dependencies/integration: anonymous interval normalization; Risks/study: anonymous sets lack explicit `auto-merge` toggle yet may still normalize.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0061anonymous_automerge_0.nft`
- Purpose: nft form of anonymous interval literal; Symbols/config: inline range syntax; Dependencies/integration: rule parser for anonymous range sets; Risks/study: ambiguity between closed range and two adjacent values.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0062set_connlimit_0.json-nft`
- Purpose: set statement `ct count over N` in dynamic set; Symbols/config: sets `est-connlimit` and `new-connlimit` (latter with `stmt ct count`); Dependencies/integration: conntrack count expression embedded in set definition; Risks/study: conntrack availability and performance under high cardinality.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0062set_connlimit_0.nft`
- Purpose: text counterpart for connlimit-on-set; Symbols/config: `ct count over 20`; Dependencies/integration: parser support for ct count as set stmt; Risks/study: semantics depend on connection tracking state accuracy.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0063set_catchall_0.json-nft`
- Purpose: catch-all `*` element support in plain and interval sets with counters; Symbols/config: set `y` and interval set `z`, both include specific + `*`; Dependencies/integration: wildcard matching precedence in set lookups; Risks/study: catch-all can mask specific entries if ordering semantics are misunderstood.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0063set_catchall_0.nft`
- Purpose: nft syntax for wildcard set elements; Symbols/config: `* counter packets 0 bytes 0`; Dependencies/integration: wildcard token parsing in set elements; Risks/study: interval + wildcard interactions need careful matching semantics.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0064map_catchall_0.json-nft`
- Purpose: map catch-all behavior for direct, interval, and concat-key NAT lookups; Symbols/config: maps `y`,`z`, rules with `snat ... map` using `*` default; Dependencies/integration: map fallback key resolution and NAT action integration; Risks/study: default entry may override intended specific matches if key typing mismatches.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0064map_catchall_0.nft`
- Purpose: readable map catch-all NAT fixture; Symbols/config: `* : 192.168.0.3/4` entries and concat map rule; Dependencies/integration: parser support for wildcard in map keys including concat forms; Risks/study: verify deterministic precedence of specific vs wildcard entries.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0065_icmp_postprocessing.json-nft`
- Purpose: ICMP set literal postprocessing check with preceding accept rule; Symbols/config: rule matching `icmp type {echo-*}` and `icmp id 42`; Dependencies/integration: protocol-specific symbolic constant handling; Risks/study: rule ordering (earlier unconditional accept) can render later rule unreachable operationally.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0065_icmp_postprocessing.nft`
- Purpose: text mirror of ICMP postprocessing scenario; Symbols/config: same two-rule chain; Dependencies/integration: symbolic ICMP names in set literal; Risks/study: semantic reachability vs serialization correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0067nat_concat_interval_0.nft`
- Purpose: NAT with interval maps whose values are concat tuples (address+port) and keys include concats/typeof; Symbols/config: maps `ipportmap2/fwdtoip_th/ipportmap4/ipportmap5`, multiple dnat rules; Dependencies/integration: advanced NAT map typing and interval value ranges; Risks/study: tuple width/type mismatches are easy and hard to debug.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0067nat_interval_0.nft`
- Purpose: simpler NAT interval map from source IP to `(dst IP range . port range)` tuple; Symbols/config: map `ipportmap`, prerouting `dnat ip to ip saddr map @ipportmap`; Dependencies/integration: interval mapping in NAT destination selection; Risks/study: range mapping cardinality explosion considerations.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0068interval_stack_overflow_0.nodump`
- Purpose: no-dump marker for stack-overflow regression test in interval processing; Symbols/config: empty; Dependencies/integration: stress/error path likely checked by crash absence; Risks/study: high importance for safety despite no artifact.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0069interval_merge_0.json-nft`
- Purpose: interval auto-merge with multiple ranges; Symbols/config: set `y`, `flags interval`, `auto-merge true`, three range elements; Dependencies/integration: merge engine behavior on nearby/non-nearby ranges; Risks/study: incorrect merge could over-include addresses.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0069interval_merge_0.nft`
- Purpose: text form of interval merge fixture; Symbols/config: explicit ranges preserved in dump; Dependencies/integration: serialization of merged/nonmerged intervals; Risks/study: compare kernel-side canonicalization across versions.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0070stacked_l2_headers.json-nft`
- Purpose: netdev test for stacked L2/VLAN header fields in `typeof` sets and dynamic updates; Symbols/config: sets `vlanidset/macset/ipset`, update rules with timeouts and counters, VLAN/ether matches; Dependencies/integration: parser for layered header extraction and dynamic set updates on ingress; Risks/study: interface with packet layout assumptions (tagged/untagged frames).

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0070stacked_l2_headers.nft`
- Purpose: textual equivalent of stacked header dynamic tracking; Symbols/config: `typeof vlan id`, `typeof ether saddr . vlan id`, update statements; Dependencies/integration: netdev ingress chain semantics; Risks/study: timeout units and header stacking correctness.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0071unclosed_prefix_interval_0.json-nft`
- Purpose: interval sets using broad prefixes near address-space edges; Symbols/config: IPv4 set `s1` with `/8` and `/2`, IPv6 set `s2` with `/10` and `/8`, rules match `@s1/@s2`; Dependencies/integration: interval closure logic for prefixes that approach max ranges; Risks/study: “unclosed interval” bugs around implicit end markers.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0071unclosed_prefix_interval_0.nft`
- Purpose: nft form for unclosed-prefix interval case; Symbols/config: listed broad prefixes and accept rules; Dependencies/integration: parser/printer of boundary prefixes; Risks/study: overlaps between huge prefixes may stress merge logic.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0072destroy_0.json-nft`
- Purpose: destroy/cleanup testcase final state with table only; Symbols/config: table `x` no children; Dependencies/integration: object teardown correctness; Risks/study: lingering hidden objects won’t appear here if dump scope is narrow.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0072destroy_0.nft`
- Purpose: empty table nft output after destroy flow; Symbols/config: bare table block; Dependencies/integration: confirms chain/set removal; Risks/study: same artifact as “never created” without external context.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0073flat_interval_set.json-nft`
- Purpose: interval map to named counter object (flat representation); Symbols/config: counter `TEST`, map `testmap` `ipv4_addr -> counter`, interval prefix key; Dependencies/integration: named counter lookup as map value; Risks/study: object naming/quoting in map values.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0073flat_interval_set.nft`
- Purpose: text counterpart for flat interval map->counter; Symbols/config: `192.168.0.0/24 : "TEST"`; Dependencies/integration: map value as named object reference; Risks/study: ensure quoted counter name survives restores.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0074nested_interval_set.json-nft`
- Purpose: same structure as 0073, likely nested-generation path check; Symbols/config: identical counter/map objects; Dependencies/integration: validates alternate code path yields same dump; Risks/study: duplicate fixtures can hide subtle provenance differences.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0074nested_interval_set.nft`
- Purpose: nft mirror of nested interval map case; Symbols/config: identical to 0073 `.nft`; Dependencies/integration: compare determinism across internal construction paths; Risks/study: equality of outputs is expected assertion.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0075tunnel_0.json-nft`
- Purpose: named tunnel objects (geneve/vxlan/erspan) mapped by source IP in netdev ingress chain; Symbols/config: four tunnel defs with per-type option payloads, rule `tunnel.map`; Dependencies/integration: tunnel object subsystem + map lookups + counter action; Risks/study: type-specific option schema complexity and name resolution.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/0075tunnel_0.nft`
- Purpose: textual tunnel configuration and dispatch mapping; Symbols/config: `tunnel <name> { ... }`, `tunnel name ip saddr map { ... }`; Dependencies/integration: ingress hook on device `lo`; Risks/study: erspan v1/v2 field naming differences (`index` vs `id/direction`).

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/automerge_0.nodump`
- Purpose: no-dump marker for automerge behavior test; Symbols/config: empty; Dependencies/integration: expected validation via command result, not dump content; Risks/study: cannot infer success from artifact.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/collapse_elem_0.json-nft`
- Purpose: element collapse/compaction across two families with same table/set names; Symbols/config: `ip a/x` has many service elems; `ip6 a/x` has one; Dependencies/integration: per-family namespace isolation; Risks/study: cross-family collisions must not merge states.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/collapse_elem_0.nft`
- Purpose: text output for collapse element testcase; Symbols/config: two tables same names different families; Dependencies/integration: printer scope includes family prefix; Risks/study: easy human confusion due identical table/set labels.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/concat_interval_0.json-nft`
- Purpose: concat interval set declarations including set-level counter stmt and concat mark elements; Symbols/config: set `s` (type triple, interval, counter stmt), set `s2` with elems `ip . mark`; Dependencies/integration: concat typing + interval support with statements; Risks/study: mark numeric base and tuple ordering.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/concat_interval_0.nft`
- Purpose: textual counterpart for concat interval fixtures; Symbols/config: `flags interval`, `counter`, hex mark values; Dependencies/integration: parser for concat literals and typed marks; Risks/study: hex normalization differences are expected.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/concat_nlmsg_overrun.json-nft`
- Purpose: regression fixture for netlink message size handling on concat element with long comment; Symbols/config: set `test_set` type triple (`iface_index`,`ether_addr`,`ipv4_addr`), interval, long comment text; Dependencies/integration: netlink attribute packing limits; Risks/study: overrun bugs can cause kernel/userspace instability.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/concat_nlmsg_overrun.nft`
- Purpose: nft text for concat-overrun test; Symbols/config: element `"lo" . mac . ip comment "..."`; Dependencies/integration: comment preservation with concat tuple; Risks/study: long comments near buffer limits.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/dynset_missing.json-nft`
- Purpose: dynamic update rule using existing dynamic set, validating no “missing dynset” error path; Symbols/config: set `dlist`, output rule `udp dport 1234 update @dlist { ip daddr }`; Dependencies/integration: dynset lookup and update during packet path; Risks/study: if set creation fails, rule becomes invalid runtime dependency.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/dynset_missing.nft`
- Purpose: textual form of dynset update case; Symbols/config: `flags dynamic`, `size 65535`; Dependencies/integration: output hook chain with update+counter; Risks/study: high cardinality dynamic set can grow quickly.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/elem_limit_0.json-nft`
- Purpose: element-level limit statements with inverse rate (`over`) and mbytes unit; Symbols/config: set `test123` `typeof ip saddr`, set-level `stmt limit`, element replicates same; Dependencies/integration: rate-unit serialization and inversion flag; Risks/study: uncommon units/inversion paths are frequent bug sources.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/elem_limit_0.nft`
- Purpose: nft syntax for per-element/set-level limit over threshold; Symbols/config: `limit rate over 1 mbytes/second`; Dependencies/integration: parser unit dictionary and `over` semantics; Risks/study: burst omitted (0) behavior should be explicit in logic.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/elem_opts_compat_0.nodump`
- Purpose: no-dump compatibility test marker for element options; Symbols/config: empty; Dependencies/integration: probably exercises backward-compat parser behavior; Risks/study: outcome not observable from file alone.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/errors_0.json-nft`
- Purpose: generic error-path fixture with no objects emitted; Symbols/config: metainfo only; Dependencies/integration: confirms transaction rollback on errors; Risks/study: requires stderr/exit-code correlation.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/errors_0.nft`
- Purpose: blank artifact paired with generic error tests; Symbols/config: empty; Dependencies/integration: ensures no partial textual dump produced; Risks/study: can look like missing generation bug.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/exact_overlap_0.json-nft`
- Purpose: interval set with numerous prefixes to test exact-overlap detection without unwanted coalescing; Symbols/config: many IPv4 prefixes of varying lengths; Dependencies/integration: interval insertion and overlap-check algorithms; Risks/study: prefix containment math correctness is critical.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/exact_overlap_0.nft`
- Purpose: text output of exact-overlap prefix corpus; Symbols/config: compact list of `/24..../19` prefixes; Dependencies/integration: deterministic order for overlap regression checks; Risks/study: manual reasoning about overlaps is error-prone.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/inner_0.json-nft`
- Purpose: tests `inner`/tunnel payload selectors (`vxlan ip saddr/daddr`) in sets, matches, and dynamic updates; Symbols/config: netdev table `x`, sets `x` and dynamic `y`, three UDP 4789 rules; Dependencies/integration: inner-header extractor with set engine; Risks/study: tunnel decapsulation context must exist for fields to be valid.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/inner_0.nft`
- Purpose: textual inner-header selector fixture; Symbols/config: `typeof vxlan ip saddr . vxlan ip daddr`, update rule on `@y`; Dependencies/integration: parser support for tunnel-qualified payload keys; Risks/study: rule semantics differ on non-VXLAN traffic.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/interval_size.json-nft`
- Purpose: size-constrained interval sets (with and without auto-merge); Symbols/config: sets `x` and `y`, each `size 1`, `x` has `auto-merge`; Dependencies/integration: capacity checks under interval semantics; Risks/study: merged interval counting may not equal element count intuition.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/interval_size.nft`
- Purpose: nft view of interval-size constraints with count comments; Symbols/config: `size 1 # count 1`; Dependencies/integration: occupancy tracking for interval objects; Risks/study: comment count may reflect segments, not logical ranges, in some implementations.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/interval_size_random.nodump`
- Purpose: no-dump randomized interval-size stress marker; Symbols/config: empty; Dependencies/integration: behavior checked by runtime assertions; Risks/study: randomized tests can be flaky without fixed seeds.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/meter_0.json-nft`
- Purpose: meter-style dynamic timeout sets with concatenated keys and counters across ip6/ip families; Symbols/config: sets `acct_out`, `acct_out2`, `xyz`, update rules with per-element timeouts; Dependencies/integration: dynamic tuple-key accounting and counter statement inside update; Risks/study: key order changes (`iif . saddr` vs `saddr . iif`) create distinct sets.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/meter_0.nft`
- Purpose: text counterpart for multi-family meter updates; Symbols/config: `update @... { ... timeout ... counter }`; Dependencies/integration: timeout unit conversion (`600` -> `10m`); Risks/study: per-family table separation required for key type validity.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/meter_set_reuse.json-nft`
- Purpose: dynamic set reuse as meter key store with over-limit drop; Symbols/config: set `http1` type `inet_service . ipv4_addr`, input rule adds key tuple with `limit rate over 200/s`; Dependencies/integration: same set used repeatedly by packet path updates; Risks/study: growth and eviction strategy not visible in dump.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/meter_set_reuse.nft`
- Purpose: readable meter reuse rule; Symbols/config: `tcp dport 80 add @http1 { tcp dport . ip saddr ... } ... drop`; Dependencies/integration: limit semantics as gating side effect; Risks/study: set reuse across rules could couple unrelated traffic classes.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/open-interval_0.json-nft`
- Purpose: interval range near address-space end with element counters; Symbols/config: set `y`, interval range `255.255.255.0-...254`, set-level counter stmt; Dependencies/integration: upper-bound handling and counter on range element; Risks/study: endpoint inclusivity and overflow at `255.255.255.255`.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/open-interval_0.nft`
- Purpose: textual open-interval edge case; Symbols/config: range + counter metadata; Dependencies/integration: output-chain membership check against interval set; Risks/study: “open interval” naming implies prior off-by-one bug coverage.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/range_with_same_start_end.json-nft`
- Purpose: ensures degenerate ranges collapse to scalar values in interval sets; Symbols/config: set `X` with elements `10,30,35`; Dependencies/integration: parser normalization from range syntax to scalar dump; Risks/study: equality handling in range constructor.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/range_with_same_start_end.nft`
- Purpose: textual collapsed representation for same-start/end case; Symbols/config: no explicit `a-a` range printed; Dependencies/integration: canonical printer behavior; Risks/study: test catches accidental retention of redundant range tokens.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/rbtree_timeout_no_commit.json-nft`
- Purpose: interval+timeout set fixture for no-commit code path (likely rollback test); Symbols/config: set `s` flags `interval,timeout`, one element; Dependencies/integration: rbtree backend + transactional commit handling; Risks/study: stale pending elements if abort path is broken.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/rbtree_timeout_no_commit.nft`
- Purpose: text mirror for rbtree timeout case; Symbols/config: combined flags and singleton; Dependencies/integration: canonical flag ordering in printer; Risks/study: transactional semantics not visible from static dump.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/recursive_merge.json-nft`
- Purpose: anonymous set reuse/merge regression across multiple similar rules; Symbols/config: four rules with overlapping inline IP sets; Dependencies/integration: internal anonymous set dedup/merge optimizer; Risks/study: over-aggressive merge can change rule identity or ordering.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/recursive_merge.nft`
- Purpose: readable recursive-merge rule corpus; Symbols/config: repeated `ip saddr { ... }` patterns; Dependencies/integration: parser likely interns literals; Risks/study: shared internal objects can cause unintended side effects on updates.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/reset_command_0.nodump`
- Purpose: no-dump marker for reset-command semantics; Symbols/config: empty; Dependencies/integration: behavior checked outside dump artifacts; Risks/study: reset effects may be transient and hard to verify post-hoc.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_element_timeout_updates.json-nft`
- Purpose: baseline for element timeout update logic with timeout-capable set and base chain; Symbols/config: set `s` `typeof ip saddr`, `flags timeout`, `timeout 60`; Dependencies/integration: timeout infrastructure without immediate elements; Risks/study: default timeout only validated when updates occur in companion commands.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_element_timeout_updates.nft`
- Purpose: nft form of timeout-update baseline; Symbols/config: `timeout 1m`, empty base chain; Dependencies/integration: ensures object creation before runtime updates; Risks/study: missing update rule in dump means behavior inferred from test script.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_eval_0.json-nft`
- Purpose: evaluation-order testcase with interval set declaration present but rule using anonymous proto set for NAT; Symbols/config: set `set_with_interval` unused in shown rule, `meta l4proto {tcp,udp} th dport 443 dnat`; Dependencies/integration: parser/evaluator should handle coexistence of unused named sets; Risks/study: dead config objects may indicate script fragments.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_eval_0.nft`
- Purpose: textual equivalent showing unused interval set + NAT rule; Symbols/config: `set_with_interval` declared only; Dependencies/integration: useful for checking no accidental optimizer removal; Risks/study: unused objects can confuse policy audits.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_stmt.json-nft`
- Purpose: exhaustive coverage of per-set default statements (`counter`, `limit`, `ct count`, `last`, `quota`) and per-element overrides; Symbols/config: sets `y0..y4`, chains `y0..y4` each matching corresponding set; Dependencies/integration: statement serialization/deserialization across diverse stateful features; Risks/study: high complexity, mutable runtime fields (`last used`, counters, quota used) make regressions subtle.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/set_stmt.nft`
- Purpose: readable canonical form of all set-statement types; Symbols/config: defaults at set scope and explicit element-level values; Dependencies/integration: parser for each statement grammar variant; Risks/study: statement precedence (default vs element override) must be validated carefully.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/sets_with_ifnames.json-nft`
- Purpose: broad interface-name set/map testing including wildcard entries and concat with IPv4; Symbols/config: sets `simple/simple_wild/concat/concat_wild`, verdict map `map_wild`, chains `v4icmp/v4icmpc/input`; Dependencies/integration: `ifname` datatype, wildcard-as-interval semantics, concat matching, `vmap` verdict dispatch; Risks/study: wildcard matching precedence and exact-vs-pattern ambiguity.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/sets_with_ifnames.nft`
- Purpose: nft script for ifname/wildcard/concat behaviors; Symbols/config: explicit wildcard strings like `"abcdef*"`, jump/goto chains; Dependencies/integration: demonstrates both named and anonymous sets using ifname keys; Risks/study: interface names are environment-dependent in live tests.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/type_set_symbol.json-nft`
- Purpose: typed concat dynamic set referenced by symbol in update and match rules; Symbols/config: set `s1` type `ipv4_addr . ipv4_addr . inet_service`, timeout/dynamic, chains `c1/c2`; Dependencies/integration: type-symbol resolution for concat expression with mixed literals/payload; Risks/study: concat field order mismatch leads silent non-matches.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/type_set_symbol.nft`
- Purpose: text counterpart for type-symbol set operations; Symbols/config: `update @s1 { ip saddr . 10.180.0.4 . 80 }`, match rule in `c2`; Dependencies/integration: goto flow between chains after set match; Risks/study: timeout default applies to dynamic updates if not overridden.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_raw_0.json-nft`
- Purpose: `typeof` with raw payload slices (`@ih`, `@nh`-style) combined with IP fields in concat sets/rules; Symbols/config: set `y` type from `ip daddr` + raw 32-bit slice, inline anonymous set and named set match; Dependencies/integration: raw payload extractor typing in concat contexts; Risks/study: base/offset differences (`ih` vs `nh`) easy to misuse.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_raw_0.nft`
- Purpose: nft syntax for raw-slice `typeof` and concat matching; Symbols/config: `typeof ip daddr . @ih,32,32`; Dependencies/integration: parser support for raw selectors in set keys; Risks/study: endian interpretation of raw fields may differ from symbolic fields.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_0.json-nft`
- Purpose: extensive `typeof` coverage across osf/meta/payload/exthdr/options/sctp/ipsec/mptcp and concatenations; Symbols/config: sets `s1..s14`, chains `c1..c14` each matching one type; Dependencies/integration: type inference engine breadth test; Risks/study: feature availability varies by kernel build (osf, mptcp, ipsec metadata).

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_0.nft`
- Purpose: human-readable matrix for `typeof` capabilities; Symbols/config: many `typeof ...` forms and corresponding accept rules; Dependencies/integration: parser grammar coverage for advanced selectors; Risks/study: easiest source for studying less-common selectors and concat typing patterns.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_1.json-nft`
- Purpose: bridge-family `typeof vlan id` set and inequality matches against named/anonymous sets; Symbols/config: set `nodhcpvlan`, chain `c1` rules for arp/ip/ip6 with jump `c2`; Dependencies/integration: bridge payload typing and set negation semantics; Risks/study: negated set matches with VLAN tags can be subtle with untagged traffic.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_1.nft`
- Purpose: textual bridge-family `typeof` example; Symbols/config: `vlan id != @nodhcpvlan` and anonymous `{1,2}`; Dependencies/integration: chain jump sequencing in bridge table; Risks/study: ensure ethertype/VLAN assumptions hold on ingress path.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_concat.json-nft`
- Purpose: `typeof` concat sets in netdev and ip families with dynamic timeout updates and interval set on ipsec/iif tuple; Symbols/config: netdev set `s` (`ether saddr . vlan id`), ip set `s` (`ipsec reqid . iif`), add/update rules; Dependencies/integration: concat type inference plus dynamic element timeout; Risks/study: shared set name `s` across families is valid but potentially confusing.

### `sources/base-system/nftables/tests/shell/testcases/sets/dumps/typeof_sets_concat.nft`
- Purpose: nft representation of concat `typeof` dynamic and interval cases; Symbols/config: add/update blocks with timeout, rule `ipsec in reqid . "lo" @s`; Dependencies/integration: family-specific selector semantics and timeout parsing; Risks/study: interface index/name typing in concat keys must match inferred type exactly.

