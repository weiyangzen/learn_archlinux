# Research: sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_hash_fast.nodump

Source group: `group-004241-35df984cd759`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/bitwise_with_map.nft`
- **Purpose:** Snapshot of a packetpath test combining bitwise expression and `map` lookup to set `meta mark` in `output`, then validating mark-based branching in `input`.
- **Important symbols/config:** `table ip test-binop`; `chain out` rule `meta mark set ip saddr ^ ip daddr map {...}`; `chain in` `jump` block with per-mark counters.
- **Dependencies/integration:** Depends on ICMP echo-request traffic and nftables support for bitwise XOR + map expressions; integrates with test harness that compares counters.
- **Risks/study notes:** Map keys are specific XOR outcomes (`0.0.0.0`, `0.1.2.2`, `127.0.0.1`); missing key behavior is not shown here and should be checked in the test driver.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/bridge_pass_up.json-nft`
- **Purpose:** JSON dump placeholder containing only nftables metadata.
- **Important symbols/config:** `metainfo.version/release_name/json_schema_version`.
- **Dependencies/integration:** Likely baseline/empty expected JSON for `bridge_pass_up` scenario.
- **Risks/study notes:** No rules/chains/tables captured; behavior must be inferred from paired testcase files outside this dump.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/bridge_pass_up.nft`
- **Purpose:** Empty native dump file.
- **Dependencies/integration:** Likely indicates “no textual nft dump expected/generated” for this testcase.
- **Risks/study notes:** Cannot derive rule semantics from this artifact alone.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/cgroupv2.nodump`
- **Purpose:** Explicit no-dump marker.
- **Integration role:** Signals harness to skip/expect no dump artifact for `cgroupv2`.
- **Risks/study notes:** Test intent exists only in non-dump testcase definitions.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/dup.nodump`
- **Purpose:** No-dump marker for `dup` testcase.
- **Integration role:** Used by packetpath dump validation as an expected-empty artifact.
- **Risks/study notes:** No runtime counters/rules available here.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/dup_ip.nodump`
- **Purpose:** No-dump marker for IPv4 duplicate-packet scenario.
- **Integration role:** Indicates dump comparison is not applicable.
- **Risks/study notes:** Behavior verification must come from live test assertions, not dump content.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/flowtables.nodump`
- **Purpose:** No-dump marker for flowtable testcase.
- **Dependencies/integration:** Probably tied to kernel offload/flowtable behavior where stable dumps are not used.
- **Risks/study notes:** No direct visibility into configured flowtable objects in this artifact.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/fwd.nodump`
- **Purpose:** No-dump marker for forwarding testcase.
- **Integration role:** Expected-empty artifact in dump suite.
- **Risks/study notes:** Forwarding path policy cannot be inspected from this file.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/fwd_ip.nodump`
- **Purpose:** No-dump marker for IPv4 forwarding variant.
- **Integration role:** Suppresses dump expectation.
- **Risks/study notes:** No symbols/config exposed.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/last.nodump`
- **Purpose:** No-dump marker.
- **Integration role:** Placeholder in manifest ordering.
- **Risks/study notes:** Name suggests “last” semantic but file has no validating data.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/match_l4proto.nodump`
- **Purpose:** No-dump marker for L4 protocol match testcase.
- **Integration role:** Indicates non-dump-based validation.
- **Risks/study notes:** Cannot review protocol match expression details here.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/meta_time.nodump`
- **Purpose:** No-dump marker for time-based metadata matching.
- **Dependencies/integration:** Likely environment/time-dependent test where static dump is not tracked.
- **Risks/study notes:** Time matching semantics unavailable in this artifact.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/nat_ftp.nodump`
- **Purpose:** No-dump marker for NAT+FTP helper scenario.
- **Dependencies/integration:** Probably depends on conntrack/helper dynamics not represented as stable dump.
- **Risks/study notes:** High behavioral complexity with no local configuration snapshot.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/payload.nodump`
- **Purpose:** No-dump marker for payload testcase.
- **Integration role:** Harness expects empty dump.
- **Risks/study notes:** Payload extraction/mangling details absent.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/policy.json-nft`
- **Purpose:** JSON-form expected state for default policy and underflow/goto behavior.
- **Important symbols/config:** `table inet filter`; `chain input` with `policy: drop`; explicit accepts for ICMP echo-reply and loopback pair; final `goto underflow`.
- **Dependencies/integration:** Mirrors `policy.nft`; used to validate JSON serializer/parser roundtrip and runtime counters.
- **Risks/study notes:** `goto underflow` to empty chain relies on base-chain policy for final verdict; this is subtle and easy to misread as implicit accept.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/policy.nft`
- **Purpose:** Native syntax counterpart of policy default-drop test.
- **Important symbols/config:** `chain input ... policy drop`; targeted accepts; `goto underflow`.
- **Dependencies/integration:** Paired with `policy.json-nft` to verify equivalence across formats.
- **Risks/study notes:** Counter `packets 3 bytes 252` is traffic-dependent expected result; brittle if test packet shape changes.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/rate_limit.nodump`
- **Purpose:** No-dump marker for rate limiting testcase.
- **Dependencies/integration:** Dynamic timing/token bucket behaviors likely validated without static dump.
- **Risks/study notes:** No direct rule visibility.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/reject_loopback.nodump`
- **Purpose:** No-dump marker for loopback rejection test.
- **Integration role:** Expected-empty dump artifact.
- **Risks/study notes:** No reject type or matching criteria shown.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_bitmap.nodump`
- **Purpose:** No-dump marker for atomic set flush/add using bitmap backend.
- **Dependencies/integration:** Backend-specific set behavior likely verified procedurally.
- **Risks/study notes:** No state snapshot of set contents.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_hash.nodump`
- **Purpose:** No-dump marker for hash backend variant.
- **Integration role:** Keeps manifest parity across set backend tests.
- **Risks/study notes:** Backend differences cannot be inspected here.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_hash_fast.nodump`
- **Purpose:** No-dump marker for `hash_fast` backend variant.
- **Integration role:** Placeholder for backend-specific testcase.
- **Risks/study notes:** No data on flush/add atomicity outcomes.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_pipapo.nodump`
- **Purpose:** No-dump marker for pipapo backend atomic set update test.
- **Dependencies/integration:** Likely exercises interval/multi-field optimized backend.
- **Risks/study notes:** No dump to confirm element encoding.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_rbtree.nodump`
- **Purpose:** No-dump marker for rbtree backend atomic set update.
- **Integration role:** Test matrix placeholder.
- **Risks/study notes:** Ordering/interval semantics not observable.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_flush_add_atomic_rhash.nodump`
- **Purpose:** No-dump marker for rhash backend variant.
- **Integration role:** Completes backend coverage list.
- **Risks/study notes:** No direct evidence of expected resulting set.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_lookups.json-nft`
- **Purpose:** Rich JSON snapshot for set lookup semantics, including concatenations, `typeof`, interface index typing, interval flags, and negative matches.
- **Important symbols/config:** Sets `s/s2/s3/s4/nomatch/nomatch2`; concat keys (`ip saddr . iif` etc.); multiple ICMP rules with per-rule counters; terminal drop rules with zero counters.
- **Dependencies/integration:** Paired with `set_lookups.nft`; validates parser/serializer and runtime matching across typed/typeof sets.
- **Risks/study notes:** Includes intentionally odd element (`iface_index` as `90000`) and duplicate-looking rules; likely edge-case coverage for type coercion and parser normalization.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_lookups.nft`
- **Purpose:** Native syntax for complex set lookup behavior across concatenated keys and interface index forms.
- **Important symbols/config:** `type ipv4_addr . iface_index` vs `typeof ip saddr . iif`; interval flags; positive and negative lookup rules with counters/drop.
- **Dependencies/integration:** Functional twin of JSON file; used for dump equivalence and packetpath correctness.
- **Risks/study notes:** Repeated similar rules can hide subtle expression-shape differences; careful line-by-line mapping to JSON is needed during regression triage.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_bitmap.json-nft`
- **Purpose:** JSON snapshot for set membership match vs fallback path using named counters.
- **Important symbols/config:** Set `s` `typeof ip dscp` with elements `{lephb,2,4,7}`; rule1 `ip dscp @s -> counter "match" accept`; rule2 fallback `counter "nomatch"`.
- **Dependencies/integration:** Tests DSCP symbolic/numeric element handling and control flow short-circuiting.
- **Risks/study notes:** Counter totals are traffic-shape dependent; backend behavior here is bitmap-specific by filename.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_bitmap.nft`
- **Purpose:** Native syntax counterpart of bitmap set match/nomatch test.
- **Important symbols/config:** Named counters (`match`, `nomatch`), `set s { typeof ip dscp }`, accept on match then fallback counter.
- **Dependencies/integration:** Paired with JSON export for format parity.
- **Risks/study notes:** Using both symbolic (`lephb`) and hex numeric DSCP values checks parser normalization.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_hash.nodump`
- **Purpose:** No-dump marker for hash backend variant of match/nomatch set test.
- **Integration role:** Backend matrix placeholder.
- **Risks/study notes:** No counter/state visibility here.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_hash_fast.nodump`
- **Purpose:** No-dump marker for fast-hash backend variant.
- **Integration role:** Keeps testcase inventory complete.
- **Risks/study notes:** Backend-specific regressions must be diagnosed elsewhere.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_rbtree.nodump`
- **Purpose:** No-dump marker for rbtree backend variant.
- **Integration role:** Placeholder artifact.
- **Risks/study notes:** No static evidence of rule/set materialization.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/set_match_nomatch_rhash.nodump`
- **Purpose:** No-dump marker for rhash backend variant.
- **Integration role:** Completes set backend variants.
- **Risks/study notes:** Requires external logs/assertions for investigation.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/socket.json-nft`
- **Purpose:** JSON dump validating `socket transparent` expression across `prerouting`, `input`, and `output` chains.
- **Important symbols/config:** TCP flag mask expression `tcp flags & (syn|ack) == syn`; `socket key transparent == 0`; per-chain counters.
- **Dependencies/integration:** Depends on kernel socket lookup support and inet family hooks; mirrored by `socket.nft`.
- **Risks/study notes:** Socket-based matching can be environment-sensitive (local listeners, transparent proxy settings), so counters may be brittle outside controlled harness.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/socket.nft`
- **Purpose:** Native nft syntax for socket-transparent matching test in three hooks.
- **Important symbols/config:** Three base chains with identical match logic and counters.
- **Dependencies/integration:** Confirms same expression serializes to JSON form.
- **Risks/study notes:** Duplicate logic across chains is intentional for hook coverage; failures may isolate to specific hook path.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/stateless_nat.nodump`
- **Purpose:** No-dump marker for stateless NAT testcase.
- **Dependencies/integration:** NAT transformations may not be represented as expected static dump in this suite.
- **Risks/study notes:** NAT correctness must be checked in packet outcomes.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/tcp_options.nodump`
- **Purpose:** No-dump marker for TCP options testcase.
- **Integration role:** Expected-empty artifact.
- **Risks/study notes:** Option parsing/matching details unavailable.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/tcp_reset.json-nft`
- **Purpose:** JSON snapshot for TCP reset reject behavior on loopback IPv4/IPv6 destination port 5555.
- **Important symbols/config:** `meta nftrace set 1`; two reject rules (`ip daddr 127.0.0.1`, `ip6 daddr ::1`) with `reject type tcp reset`; trailing counter rule for `tcp dport 5555` expected 0 hits.
- **Dependencies/integration:** Paired with `tcp_reset.nft`; depends on reject-with-reset support in inet family.
- **Risks/study notes:** Order matters: reject rules must precede counter rule; `nftrace` enables tracing side effects that may influence debugging workflows.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/tcp_reset.nft`
- **Purpose:** Native syntax equivalent of TCP reset rejection test.
- **Important symbols/config:** `meta nftrace set 1`, IPv4/IPv6 loopback reject-with-reset, zero-hit verification counter.
- **Dependencies/integration:** Validates textual dump representation of reject action.
- **Risks/study notes:** If traffic source/destination differs from loopback predicates, zero-counter expectation may fail for reasons unrelated to reset logic.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/type_route_chain.nodump`
- **Purpose:** No-dump marker for route-type chain testcase.
- **Integration role:** Signals no static dump expectation.
- **Risks/study notes:** Route hook semantics not captured here.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/vlan_8021ad_tag.nodump`
- **Purpose:** No-dump marker for 802.1ad VLAN tag testcase.
- **Dependencies/integration:** Likely depends on crafted VLAN frames and parser behavior.
- **Risks/study notes:** No visibility into tag match/mangle expressions.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/vlan_mangling.nodump`
- **Purpose:** No-dump marker for VLAN mangling testcase.
- **Integration role:** Empty artifact expected by harness.
- **Risks/study notes:** Mangling actions cannot be audited from this file.

### `sources/base-system/nftables/tests/shell/testcases/packetpath/dumps/vlan_qinq.nodump`
- **Purpose:** No-dump marker for QinQ VLAN testcase.
- **Dependencies/integration:** Likely tests stacked VLAN handling not represented via fixed dump output.
- **Risks/study notes:** Any QinQ regression analysis requires non-dump testcase scripts/logs.

