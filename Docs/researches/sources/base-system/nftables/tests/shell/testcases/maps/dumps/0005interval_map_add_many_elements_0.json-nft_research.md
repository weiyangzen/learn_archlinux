# Research: sources/base-system/nftables/tests/shell/testcases/maps/dumps/0005interval_map_add_many_elements_0.json-nft

Source group: `group-004227-21df6547edf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0003map_add_many_elements_0.json-nft`
- **Purpose:** JSON dump baseline for a very large named map (`ip x/y`) with many IPv4→IPv4 entries.
- **Key symbols/config:** `map y`, `type ipv4_addr`, value type `ipv4_addr`, massive `elem` list.
- **Dependencies/integration:** Consumed by nftables JSON parser/dumper round-trip tests.
- **Risks/study notes:** Stresses serializer stability/performance and ordering with high element count.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0003map_add_many_elements_0.nft`
- **Purpose:** Native syntax equivalent of the large map fixture above.
- **Key symbols/config:** `table ip x`, `map y`, dense `elements = { ... }`.
- **Dependencies/integration:** Text parser ↔ JSON dump parity check with sibling `.json-nft`.
- **Risks/study notes:** Good for diff-based regressions in pretty-printing/line wrapping.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0004interval_map_create_once_0.nodump`
- **Purpose:** Declares no expected dump output for this case.
- **Key symbols/config:** Empty file by design.
- **Dependencies/integration:** Harness likely interprets `.nodump` as “state should not be dumped/compared”.
- **Risks/study notes:** Important sentinel for negative/one-shot creation paths.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0005interval_map_add_many_elements_0.json-nft`
- **Purpose:** JSON fixture for interval map entries using CIDR prefixes.
- **Key symbols/config:** `flags: ["interval"]`, prefixed keys (`10.x.x.0/24`) mapping to IPv4 values.
- **Dependencies/integration:** Validates JSON representation of interval map elements.
- **Risks/study notes:** Confirms prefix encoding (`prefix.addr/len`) rather than flat scalar keys.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0005interval_map_add_many_elements_0.nft`
- **Purpose:** Native syntax for interval prefix map.
- **Key symbols/config:** `flags interval`, CIDR keys in `elements`.
- **Dependencies/integration:** Parser/printer parity against `.json-nft`.
- **Risks/study notes:** Baseline for interval map pretty-print fidelity.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0006interval_map_overlap_0.json-nft`
- **Purpose:** JSON expected state for interval map overlap scenario.
- **Key symbols/config:** Two adjacent `/24` entries under `flags interval`.
- **Dependencies/integration:** Used to ensure overlap handling yields canonical non-conflicting dump.
- **Risks/study notes:** Interval semantics are bug-prone around overlap/adjacency normalization.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0006interval_map_overlap_0.nft`
- **Purpose:** Native expected dump for overlap test.
- **Key symbols/config:** `10.0.1.0/24`, `10.0.2.0/24`.
- **Dependencies/integration:** Cross-format round-trip with JSON form.
- **Risks/study notes:** Useful minimal reproduction for interval collision logic.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0007named_ifname_dtype_0.json-nft`
- **Purpose:** Tests map with `ifname` key type used via `iifname/oifname` in rules.
- **Key symbols/config:** `map m1` (`ifname -> ipv4_addr`), `mangle` sets `ip daddr` from map lookups.
- **Dependencies/integration:** Depends on meta keys (`iifname`, `oifname`) and map dereference.
- **Risks/study notes:** Type compatibility between interface-name keys and payload value assignment.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0007named_ifname_dtype_0.nft`
- **Purpose:** Native representation of named `ifname` map usage.
- **Key symbols/config:** `ip daddr set iifname map @m1`, same for `oifname`.
- **Dependencies/integration:** Exercises rule expression lowering for meta-keyed maps.
- **Risks/study notes:** Good check for string quoting and key-type inference.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0008interval_map_delete_0.json-nft`
- **Purpose:** Interval map to mark packets, then branch by mark.
- **Key symbols/config:** `map m` (`ipv4_addr -> mark`, interval), input chain with `meta mark set ...`.
- **Dependencies/integration:** Map lookup + match + counters + accept flow.
- **Risks/study notes:** Deletion behavior indirectly validated by final persisted elements and rule set.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0008interval_map_delete_0.nft`
- **Purpose:** Native equivalent for interval map mark-routing policy.
- **Key symbols/config:** Hex mark literals, chained mark checks.
- **Dependencies/integration:** Verifies printer formats marks and counters correctly.
- **Risks/study notes:** Mark value formatting (`0x...`) is a common round-trip mismatch spot.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0009vmap_0.json-nft`
- **Purpose:** Anonymous `vmap` usage in rules (port→jump, interface→jump).
- **Key symbols/config:** `vmap` with inline `set` and per-element `counter` payload.
- **Dependencies/integration:** Chain control-flow integration (`jump ssh_input`, `jump wan_input`).
- **Risks/study notes:** Verdict-map JSON shape differs from named map objects; parser must preserve nested structure.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0009vmap_0.nft`
- **Purpose:** Native syntax for inline verdict maps.
- **Key symbols/config:** `tcp dport vmap { 22 : jump ssh_input }`, `iif vmap {...}` with counter.
- **Dependencies/integration:** Tests inline map rendering in chain context.
- **Risks/study notes:** Counter attachment to map key can be fragile in formatting/output.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0010concat_map_0.json-nft`
- **Purpose:** Concat-key map used for DNAT to concat value (addr+port).
- **Key symbols/config:** Key type `[ipv4_addr, inet_proto, inet_service]`, value `[ipv4_addr, inet_service]`.
- **Dependencies/integration:** NAT expression uses `map @z` with concatenated packet fields.
- **Risks/study notes:** Multi-field typing and concat serialization are high-regression zones.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0010concat_map_0.nft`
- **Purpose:** Native concat map/NAT rule equivalent.
- **Key symbols/config:** `type a . b . c : d . e`, `dnat ip to ... map @z`.
- **Dependencies/integration:** Ensures textual concat grammar maps to JSON concat AST.
- **Risks/study notes:** Priority symbolic name (`dstnat`) must align with numeric JSON `prio`.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0011vmap_0.json-nft`
- **Purpose:** Named verdict map with per-element counters and wildcard entry.
- **Key symbols/config:** `map portmap` (`inet_service -> verdict`), `stmt: counter`, key `*`.
- **Dependencies/integration:** `tcp dport vmap @portmap` + prerouting jump chain.
- **Risks/study notes:** Catch-all (`*`) semantics and embedded counters are subtle.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0011vmap_0.nft`
- **Purpose:** Native dump for named vmap with wildcard.
- **Key symbols/config:** `counter` map attribute and element-level counter stats.
- **Dependencies/integration:** Named map dereference in `wan_input`.
- **Risks/study notes:** Confirms wildcard survives normalization in printer.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0012map_0.json-nft`
- **Purpose:** Map of interface names to verdicts; also inline vmap equivalent rule.
- **Key symbols/config:** `map z` (`ifname -> verdict`) with `eth0/eth1/lo`.
- **Dependencies/integration:** Validates both named map object and inline rule map encoding.
- **Risks/study notes:** Consistency between named and anonymous encodings of same policy.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0012map_0.nft`
- **Purpose:** Native counterpart of ifname verdict mapping.
- **Key symbols/config:** `elements = { "eth0": drop, ... }`, inline `iifname vmap`.
- **Dependencies/integration:** Tests parser canonicalization of quoted ifnames.
- **Risks/study notes:** Duplicate logic intentionally compares object-map and inline-map paths.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0012map_concat_0.json-nft`
- **Purpose:** `typeof` concat map (ip saddr + mark) to verdict, with interval range keys and counters.
- **Key symbols/config:** `flags interval`, `stmt counter`, range-on-concat key.
- **Dependencies/integration:** Rule sets mark then performs concat-key vmap.
- **Risks/study notes:** Complex typed range concat is a known parser/validator edge.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0012map_concat_0.nft`
- **Purpose:** Native form of concat-interval verdict map with counter.
- **Key symbols/config:** `typeof ip saddr . meta mark : verdict`, hex range bounds.
- **Dependencies/integration:** Input hook rule path with `filter + 1` priority.
- **Risks/study notes:** Priority arithmetic and concat interval formatting can regress independently.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0013map_0.json-nft`
- **Purpose:** Interval concat map in FORWARD chain for conditional accept.
- **Key symbols/config:** `forwport` type `[ipv4, proto, service] -> verdict`, countered element.
- **Dependencies/integration:** Chain policy `drop`, selective accept via `vmap`.
- **Risks/study notes:** Compound match path (`iifname` + concat-vmap + counter) tests evaluation order persistence.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0013map_0.nft`
- **Purpose:** Native equivalent of forwarding concat vmap policy.
- **Key symbols/config:** `iifname "enp0s8" ip daddr . ip protocol . th dport vmap @forwport`.
- **Dependencies/integration:** Map + counter chaining in one rule.
- **Risks/study notes:** Good canonical example for verdict maps in forwarding filter path.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0014destroy_0.json-nft`
- **Purpose:** Post-destroy baseline showing only empty table remains.
- **Key symbols/config:** Only `table ip x`.
- **Dependencies/integration:** Used for object teardown verification.
- **Risks/study notes:** Detects stale object leakage if extra nodes appear.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0014destroy_0.nft`
- **Purpose:** Native empty-table counterpart for destroy test.
- **Key symbols/config:** `table ip x {}`.
- **Dependencies/integration:** Printer minimal-output behavior.
- **Risks/study notes:** Ensures cleanup doesn’t remove table unexpectedly.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0016map_leak_0.json-nft`
- **Purpose:** Leak-regression baseline with only metainfo.
- **Key symbols/config:** No tables/maps/chains.
- **Dependencies/integration:** Harness expects complete cleanup after test actions.
- **Risks/study notes:** Any residual object indicates leak/reference bug.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0016map_leak_0.nft`
- **Purpose:** Native empty expected dump for leak test.
- **Key symbols/config:** Empty file.
- **Dependencies/integration:** Pairs with metainfo-only JSON expectation.
- **Risks/study notes:** Distinguishes “nothing configured” from parser failure.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0017_map_variable_0.json-nft`
- **Purpose:** Two `typeof ip saddr -> mark` maps with explicit and catch-all keys.
- **Key symbols/config:** Maps `y`, `z`; elements `1.1.1.1` and `*`.
- **Dependencies/integration:** Validates duplication and variable-like wildcard behavior.
- **Risks/study notes:** Catch-all in typed map can trigger normalization/refcount bugs.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0017_map_variable_0.nft`
- **Purpose:** Native format for duplicated wildcard-capable maps.
- **Key symbols/config:** `typeof ip saddr : meta mark`, `* : 0x...`.
- **Dependencies/integration:** Ensures printer keeps both maps distinct.
- **Risks/study notes:** Useful for verifying object identity vs textual sameness.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0018map_leak_timeout_0.json-nft`
- **Purpose:** Timeout-map leak regression expected-clean state.
- **Key symbols/config:** Metainfo only.
- **Dependencies/integration:** End-state assertion after timeout-related operations.
- **Risks/study notes:** Catches GC/refcount leaks for timeout-enabled maps.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0018map_leak_timeout_0.nft`
- **Purpose:** Native empty dump for timeout leak case.
- **Key symbols/config:** Empty file.
- **Dependencies/integration:** Supports no-state expectation in harness.
- **Risks/study notes:** Any emitted config implies teardown failure.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0024named_objects_0.json-nft`
- **Purpose:** Named counter/quota objects referenced through maps.
- **Key symbols/config:** Counters `user123/user321`, quotas `user123/user124`, map `test` (`ipv4->quota`), rule-level `counter/quota name ... map`.
- **Dependencies/integration:** Object namespace resolution across maps, sets, and chain rules.
- **Risks/study notes:** Cross-object references are sensitive to ordering and serialization fidelity.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0024named_objects_0.nft`
- **Purpose:** Native rendering of named object maps and references.
- **Key symbols/config:** `type ipv4_addr : quota`, quoted object names in elements.
- **Dependencies/integration:** Tests named object lookup in execution-time rule ops.
- **Risks/study notes:** String-vs-identifier handling (`"user124"`) is important.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0024named_objects_1.json-nft`
- **Purpose:** Variant where quota mapping is inline in rule, without standalone map/set object.
- **Key symbols/config:** Same named counters/quotas; inline `data.set` under `quota map`.
- **Dependencies/integration:** Compares inline object-map semantics with named map object variant.
- **Risks/study notes:** Helps detect discrepancies between inline and named map code paths.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0024named_objects_1.nft`
- **Purpose:** Native form of inline named-object mapping variant.
- **Key symbols/config:** `quota name ip saddr map { ... }`.
- **Dependencies/integration:** Parser/printer support for inline map of object names.
- **Risks/study notes:** Regression guard for mixed literal/object map entries.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/0024named_objects_2.nodump`
- **Purpose:** No-dump sentinel for another named-object scenario.
- **Key symbols/config:** Empty.
- **Dependencies/integration:** Harness-level expected absence of dump.
- **Risks/study notes:** Likely used for failure/rollback path validation.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anon_objmap_concat.json-nft`
- **Purpose:** Anonymous concat map assigning CT helpers by `(L4 proto, dport range)`.
- **Key symbols/config:** CT helpers `sip-5060u/t`; inline map with concat keys and port ranges.
- **Dependencies/integration:** CT helper named object binding via anonymous map in rule.
- **Risks/study notes:** Exercises object-map + concat-range serialization together.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anon_objmap_concat.nft`
- **Purpose:** Native syntax for anonymous object map to ct helpers.
- **Key symbols/config:** `ct helper set ip protocol . th dport map { ... }`.
- **Dependencies/integration:** Verifies helper declaration + map assignment integration.
- **Risks/study notes:** String helper names and concat intervals must remain stable.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anonymous_snat_map_0.json-nft`
- **Purpose:** SNAT using inline anonymous source-address map.
- **Key symbols/config:** `snat.addr.map` with inline one-entry set.
- **Dependencies/integration:** NAT expression supports anonymous map as translation source.
- **Risks/study notes:** Confirms anonymous map is preserved in dump rather than promoted unexpectedly.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anonymous_snat_map_0.nft`
- **Purpose:** Native equivalent SNAT anonymous map rule.
- **Key symbols/config:** `snat to ip saddr map { 1.1.1.1 : 2.2.2.2 }`.
- **Dependencies/integration:** Parser/printer for inline SNAT mapping.
- **Risks/study notes:** Minimal NAT-map round-trip fixture.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anonymous_snat_map_1.json-nft`
- **Purpose:** Duplicate/second-phase expected JSON for same anonymous SNAT config.
- **Key symbols/config:** Same as `_0`.
- **Dependencies/integration:** Likely validates idempotency across repeated operations.
- **Risks/study notes:** Good for detecting duplicate-state artifacts.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anonymous_snat_map_1.nft`
- **Purpose:** Native duplicate/second-phase state for anonymous SNAT map.
- **Key symbols/config:** Same rule as `_0`.
- **Dependencies/integration:** Verifies stable printer output across reruns.
- **Risks/study notes:** Useful for non-determinism checks.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/anonymous_snat_map_2.nodump`
- **Purpose:** No-dump marker for cleanup/error phase of anonymous SNAT tests.
- **Key symbols/config:** Empty.
- **Dependencies/integration:** Harness ensures no persisted config.
- **Risks/study notes:** Detects leftovers after delete/rollback.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/delete_element.json-nft`
- **Purpose:** Interval map over `ct bytes` to `classid`, used in mangle.
- **Key symbols/config:** `typeof ct bytes : classid`, range `2048001-4000000 -> 1:2`.
- **Dependencies/integration:** Rule sets `meta priority` via map lookup.
- **Risks/study notes:** Interval deletion tests often rely on this persisted post-delete shape.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/delete_element.nft`
- **Purpose:** Native form of ct-bytes interval classid mapping.
- **Key symbols/config:** `meta priority set ct bytes map @m`.
- **Dependencies/integration:** Output-chain filter hook with map assignment.
- **Risks/study notes:** Classid textual format (`1:2`) vs JSON string is important.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/delete_element_catchall.json-nft`
- **Purpose:** Catch-all element variant for delete tests.
- **Key symbols/config:** `elements = { * : "1:3" }` in interval map.
- **Dependencies/integration:** Uses same ct-bytes→classid rule path.
- **Risks/study notes:** Catch-all deletion path is a frequent corner case.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/delete_element_catchall.nft`
- **Purpose:** Native catch-all map element variant.
- **Key symbols/config:** `* : 1:3`.
- **Dependencies/integration:** Same hook/rule as base delete test.
- **Risks/study notes:** Good guard for wildcard element lifecycle bugs.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/different_map_types_1.json-nft`
- **Purpose:** Expected state with only table+chain after mixed-type map operations.
- **Key symbols/config:** `table ip filter`, `chain output`.
- **Dependencies/integration:** Suggests maps were removed or rejected in scenario.
- **Risks/study notes:** Baseline for cleanup after type-mismatch tests.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/different_map_types_1.nft`
- **Purpose:** Native empty-chain counterpart of above.
- **Key symbols/config:** Output hook chain only.
- **Dependencies/integration:** Printer sanity for minimal surviving config.
- **Risks/study notes:** Detects hidden state from failed map transitions.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_delete_undo.json-nft`
- **Purpose:** Map with catch-all verdict (`goto t`) referenced by chain `c`.
- **Key symbols/config:** `map m` (`typeof ip daddr : verdict`, `* -> goto t`).
- **Dependencies/integration:** Tests catch-all deletion/undo behavior with live reference.
- **Risks/study notes:** Undo paths with verdict refs can mismanage refcounts.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_delete_undo.nft`
- **Purpose:** Native equivalent of catch-all goto map scenario.
- **Key symbols/config:** `ip daddr vmap @m`.
- **Dependencies/integration:** Chain target and map object dependency graph.
- **Risks/study notes:** Chain existence (`t`) required for verdict validity.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_double_deactivate.json-nft`
- **Purpose:** Post-test baseline likely after double-deactivate path.
- **Key symbols/config:** Only table `test` and chain `testchain`.
- **Dependencies/integration:** Indicates map object should be gone.
- **Risks/study notes:** Designed to catch stale map refs after repeated deactivation.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_double_deactivate.nft`
- **Purpose:** Native minimal state for double-deactivate scenario.
- **Key symbols/config:** Empty `testchain`.
- **Dependencies/integration:** Ensures chain remains while map removed.
- **Risks/study notes:** Verifies selective teardown.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_double_free.nodump`
- **Purpose:** No-dump sentinel for double-free regression path.
- **Key symbols/config:** Empty.
- **Dependencies/integration:** Harness expects no stable state output.
- **Risks/study notes:** Used to ensure crash-prone path does not emit partial config.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_double_free_2.json-nft`
- **Purpose:** Variant retaining catch-all verdict map to chain jump.
- **Key symbols/config:** `testmap` with `* : jump testchain`.
- **Dependencies/integration:** Keeps target chain and map coexisting.
- **Risks/study notes:** Refcount correctness around catch-all verdict entries.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_double_free_2.nft`
- **Purpose:** Native mirror of catch-all jump map.
- **Key symbols/config:** `type ipv4_addr : verdict`, `* : jump testchain`.
- **Dependencies/integration:** Chain-target resolution in printer/parser.
- **Risks/study notes:** Guards against double-free during map destruction.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_catchall_refcount_underflow.nodump`
- **Purpose:** No-dump marker for refcount-underflow regression test.
- **Key symbols/config:** Empty.
- **Dependencies/integration:** Harness-level failure/cleanup expectation.
- **Risks/study notes:** Specifically tracks underflow safety in catch-all map internals.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_with_flags_0.json-nft`
- **Purpose:** Minimal map definition with explicit `timeout` flag.
- **Key symbols/config:** `map y` (`ipv4_addr -> ipv4_addr`), `flags: ["timeout"]`.
- **Dependencies/integration:** Tests map flags serialization without elements.
- **Risks/study notes:** Empty timeout maps can expose default-timeout handling bugs.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/map_with_flags_0.nft`
- **Purpose:** Native flag-only map declaration.
- **Key symbols/config:** `flags timeout`.
- **Dependencies/integration:** Parser round-trip for bare flagged map.
- **Risks/study notes:** Ensures flags retained even when map has no entries.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_ct_objects.json-nft`
- **Purpose:** Comprehensive named conntrack object mapping test.
- **Key symbols/config:** `ct expectation/helper/timeout` objects, maps to those object types, inline and named map usage, concat keys, ranges/prefixes.
- **Dependencies/integration:** Deep integration across ct object namespaces, map typing, vmap-like assignment statements, and set membership (`ct helper @helpname`).
- **Risks/study notes:** High-complexity fixture; ideal for regression triage in typed-object resolution and family-specific address handling.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_ct_objects.nft`
- **Purpose:** Native canonical rendering of the CT-object matrix above.
- **Key symbols/config:** Time units normalized (`1m`, `3s`), policies, mixed named/inline maps.
- **Dependencies/integration:** Demonstrates all ct object assignment syntaxes in one chain.
- **Risks/study notes:** Excellent reference for expected nft syntax of ct object maps.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_limits.json-nft`
- **Purpose:** Named limit objects mapped from complex keys (concat, intervals, ipv6 ranges).
- **Key symbols/config:** Limits (`pps/bps/mbytes`), dynamic timeout sets, maps to `limit` type, rule `limit map`.
- **Dependencies/integration:** Ties rate-limiting named objects to packet classifiers via maps.
- **Risks/study notes:** Mixed units and interval concat keys are common normalization pain points.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_limits.nft`
- **Purpose:** Native syntax for named limit maps and selectors.
- **Key symbols/config:** `limit name ... map @...`, interval map elements with ranges/prefixes.
- **Dependencies/integration:** Validates both IPv4 concat and IPv6 single-key map usage.
- **Risks/study notes:** Unit rendering (`kbytes/second`, `mbytes/second`) must round-trip exactly.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_snat_map_0.json-nft`
- **Purpose:** SNAT via named map object.
- **Key symbols/config:** Map `m` (`ipv4_addr->ipv4_addr`), rule `snat.addr.map ... @m`.
- **Dependencies/integration:** NAT chain references named map instead of inline set.
- **Risks/study notes:** Baseline for named-vs-anonymous SNAT map parity.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/named_snat_map_0.nft`
- **Purpose:** Native counterpart of named SNAT map.
- **Key symbols/config:** `snat to ip saddr map @m`.
- **Dependencies/integration:** Tests straightforward NAT map dereference rendering.
- **Risks/study notes:** Minimal, useful for targeted parser regressions.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/nat_addr_port.json-nft`
- **Purpose:** Large NAT matrix covering ip/ip6/inet families, map-based addr and addr+port DNAT, concat keys, `numgen`-typed maps.
- **Key symbols/config:** Maps `t1/t2/x/y/z` per family, mixed `type` and `typeof`, both direct and mapped DNAT forms.
- **Dependencies/integration:** Stress test for NAT expression typing across families and key/value arities.
- **Risks/study notes:** Very broad fixture; excellent for catching family coercion and concat mapping bugs.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/nat_addr_port.nft`
- **Purpose:** Native canonical form of the full NAT map matrix.
- **Key symbols/config:** Three tables (`ip`, `ip6`, `inet`) with parallel rule sets.
- **Dependencies/integration:** Serves as reference syntax for all mapped DNAT variants.
- **Risks/study notes:** High-value study file for understanding NAT map grammar breadth.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/open-interval-anonymous_0.json-nft`
- **Purpose:** Anonymous map rules with prefix/range boundaries near upper IPv4 end.
- **Key symbols/config:** Multiple `meta mark set ... map { ... }` variants; open/closed interval-like edge cases.
- **Dependencies/integration:** Inline map parser and interval normalization logic.
- **Risks/study notes:** Boundary-heavy (`255.255.255.x`) keys target interval edge correctness.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/open-interval-anonymous_0.nft`
- **Purpose:** Native equivalent of boundary anonymous interval rules.
- **Key symbols/config:** CIDR + range combinations with differing marks.
- **Dependencies/integration:** Multi-rule comparison of equivalent/near-equivalent interval decompositions.
- **Risks/study notes:** Good reference for interval splitting strategy in textual form.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/pipapo_double_flush.json-nft`
- **Purpose:** Minimal interval concat verdict map using PIPAPO-relevant key shape.
- **Key symbols/config:** `type ipv4_addr . ipv4_addr : verdict`, `flags interval`, empty map.
- **Dependencies/integration:** Likely targets backend flush lifecycle behavior.
- **Risks/study notes:** Empty-but-typed interval map can expose double-flush state bugs.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/pipapo_double_flush.nft`
- **Purpose:** Native minimal fixture for same PIPAPO double-flush path.
- **Key symbols/config:** Map `m` and empty chain `c`.
- **Dependencies/integration:** Ensures object survives/prints after flush operations.
- **Risks/study notes:** Small state aids deterministic regression reproduction.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_integer_0.json-nft`
- **Purpose:** `typeof` maps with integer/raw payload concat keys and verdict values.
- **Key symbols/config:** `typeof udp length . payload@...`, one interval map (`m1`) and one exact map (`m2`), inline vmap with long raw scalar.
- **Dependencies/integration:** Validates integer width/encoding and raw payload extraction in map keys.
- **Risks/study notes:** Bit-width/base (`ih/nh/th`) mismatches are subtle; critical for parser correctness.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_integer_0.nft`
- **Purpose:** Native render of integer/raw concat typed maps.
- **Key symbols/config:** `@ih,32,32`, `@nh,32,32`, `@th,160,128`; hex integer constants.
- **Dependencies/integration:** Ensures consistent symbolic-to-raw payload notation across rules/maps.
- **Risks/study notes:** Valuable reference for nft raw payload syntax in map contexts.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_0.json-nft`
- **Purpose:** Broad `typeof` coverage: OS fingerprint name, VLAN ID, IP concat, interface/proto/port concat, IPsec reqid concat.
- **Key symbols/config:** Maps `m1..m5`; rule-level `mangle` and `vmap` using named and inline sets.
- **Dependencies/integration:** Exercises expression-derived typing across multiple subsystems.
- **Risks/study notes:** High coverage for type inference consistency and concat serialization.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_0.nft`
- **Purpose:** Native canonical syntax for multi-source `typeof` maps.
- **Key symbols/config:** `typeof osf name`, `typeof vlan id`, `typeof ipsec in reqid . iifname`.
- **Dependencies/integration:** Shows how inferred types map to target domains (`ct mark`, `verdict`).
- **Risks/study notes:** Useful cheat-sheet file for `typeof` syntax combinations.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_add_delete.json-nft`
- **Purpose:** Dynamic timeout `typeof` map add/delete/update behavior under rules.
- **Key symbols/config:** `map dynmark` (`typeof ip daddr -> mark`, `size 64`, timeout, counter stmt), `op add/delete`.
- **Dependencies/integration:** Chain flow tests membership checks, map mutations, timeout-GC insertion.
- **Risks/study notes:** Mutation + lookup race/ordering and memory-pressure delete semantics are explicitly targeted.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_add_delete.nft`
- **Purpose:** Native dynamic map mutation scenario.
- **Key symbols/config:** `add @dynmark {...}`, `delete @dynmark {...}`, comments documenting expected counter behavior.
- **Dependencies/integration:** Demonstrates runtime map updates from packet path.
- **Risks/study notes:** Strong regression test for dynamic map semantics and immediate visibility.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_concat.json-nft`
- **Purpose:** Netdev-family dynamic timeout map keyed by concat (ether daddr + vlan id).
- **Key symbols/config:** `typeof ether saddr . vlan id`, `update` op with timeout element metadata.
- **Dependencies/integration:** Layer2/L2.5 payload fields plus map mutation in one rule.
- **Risks/study notes:** Netdev context and dynamic updates are a less common, high-risk path.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_concat.nft`
- **Purpose:** Native counterpart for netdev concat dynamic update.
- **Key symbols/config:** `flags dynamic,timeout`, `update @m { ... timeout 1m : ... }`.
- **Dependencies/integration:** Rule includes match, update, counter, return in one pipeline.
- **Risks/study notes:** Good exemplar for action ordering in netdev chains.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_concat_update_0.json-nft`
- **Purpose:** Repeated `update` into dynamic timeout concat map with CT tuple in key and addr+port in value.
- **Key symbols/config:** Map `pinned`, key `ip saddr + ct original proto-dst`, value `ip daddr + tcp dport`, timeout override on element.
- **Dependencies/integration:** Runtime sticky mapping pattern (likely session pinning).
- **Risks/study notes:** Duplicate updates verify idempotent/stateful update path behavior.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_concat_update_0.nft`
- **Purpose:** Native form of repeated concat updates.
- **Key symbols/config:** Two identical `update @pinned { ... }` rules.
- **Dependencies/integration:** Confirms textual output retains duplicate operations.
- **Risks/study notes:** Useful for reproducing update-path regressions without extra noise.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_update_0.json-nft`
- **Purpose:** Update operations on named timeout maps (one explicit type, one `typeof`) in kube-style chains.
- **Key symbols/config:** `sticky-set-*` maps, `op update`, timeout maps with size 65535.
- **Dependencies/integration:** Packet-path writes into sticky session maps.
- **Risks/study notes:** Tests compatibility of `update` op across typed and `typeof` map declarations.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_maps_update_0.nft`
- **Purpose:** Native kube-like sticky map update example.
- **Key symbols/config:** `update @map { ip saddr : mark }` in endpoint chains.
- **Dependencies/integration:** Reflects practical orchestration-generated nft usage.
- **Risks/study notes:** Valuable real-world pattern for regression validation.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_raw_0.json-nft`
- **Purpose:** Map keys combining ip saddr with raw payload extraction, producing verdict.
- **Key symbols/config:** `typeof ip saddr . payload@ih,32,32`, named and inline vmap usages.
- **Dependencies/integration:** Raw field reads in concat maps with verdict dispatch.
- **Risks/study notes:** Raw payload base differences (`ih` vs `nh`) are easy to mishandle.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/typeof_raw_0.nft`
- **Purpose:** Native representation of raw-concat verdict maps.
- **Key symbols/config:** Hex constants (`0x14`, etc.), dual vmap rules.
- **Dependencies/integration:** Confirms pretty-printer for raw payload expressions.
- **Risks/study notes:** Compact test for raw value encoding in elements.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_mark_bitwise_0.json-nft`
- **Purpose:** Bitwise-derived map keys for verdict dispatch and named-counter mapping.
- **Key symbols/config:** Key expression `meta mark >> 8 & 0xf`; map to verdict (`sctm_o0`) and to counter object (`sctm_o1`).
- **Dependencies/integration:** Integrates arithmetic expressions with vmap/counter-name lookup.
- **Risks/study notes:** Expression AST precedence/serialization is critical here.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_mark_bitwise_0.nft`
- **Purpose:** Native bitwise-key mapping scenario.
- **Key symbols/config:** `meta mark >> 8 & 0xf vmap @sctm_o0`, `counter name ... map @sctm_o1`.
- **Dependencies/integration:** Chain-based control and accounting using derived mark nibble.
- **Risks/study notes:** Good reference for bitwise expressions as map keys.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_timeout.json-nft`
- **Purpose:** Timeout-enabled verdict maps (simple and concat) used in chain jumps.
- **Key symbols/config:** `flags timeout`, `gc-interval 10`, maps `portmap` and `portaddrmap`.
- **Dependencies/integration:** `wan_input` applies both maps; prerouting selects chain by interface.
- **Risks/study notes:** Timeout verdict entries and GC interval handling can affect stale-control-flow behavior.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_timeout.nft`
- **Purpose:** Native form for timeout verdict map usage.
- **Key symbols/config:** `gc-interval 10s`, `ip daddr . tcp dport vmap @portaddrmap`.
- **Dependencies/integration:** Multi-chain flow (`prerouting -> wan_input -> ssh_input/log_and_drop`).
- **Risks/study notes:** Demonstrates timeout map syntax for both scalar and concat keys.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_timeout_2.json-nft`
- **Purpose:** Minimal IPv6 verdict map combining `interval` and `timeout` flags.
- **Key symbols/config:** `map imap` (`ipv6_addr -> verdict`), element `2000::dead : accept`.
- **Dependencies/integration:** Validates dual-flag compatibility on verdict maps.
- **Risks/study notes:** Small but important for flag combination edge cases.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_timeout_2.nft`
- **Purpose:** Native counterpart of interval+timeout verdict map.
- **Key symbols/config:** `flags interval,timeout`.
- **Dependencies/integration:** Straight parser/printer check.
- **Risks/study notes:** Confirms flag ordering normalization in output.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_unary.json-nft`
- **Purpose:** Unary-ish concat key (`ipsec reqid`, `iif`) vmap to verdict.
- **Key symbols/config:** `map ipsec_in`, `typeof concat(ipsec reqid in, iif) : verdict`, `flags interval`.
- **Dependencies/integration:** Uses IPsec metadata extractor in filter input path.
- **Risks/study notes:** IPsec key handling plus concat typing is niche and regression-prone.

### `sources/base-system/nftables/tests/shell/testcases/maps/dumps/vmap_unary.nft`
- **Purpose:** Native syntax for IPsec reqid/interface verdict map.
- **Key symbols/config:** `ipsec in reqid . iif vmap @ipsec_in`.
- **Dependencies/integration:** Hooked `INPUT` chain with policy drop, so map outcomes are policy-critical.
- **Risks/study notes:** Useful study artifact for IPsec-aware vmap grammar.

