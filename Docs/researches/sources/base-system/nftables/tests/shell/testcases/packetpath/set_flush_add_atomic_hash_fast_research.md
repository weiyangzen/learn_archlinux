# Research: sources/base-system/nftables/tests/shell/testcases/packetpath/set_flush_add_atomic_hash_fast

Source group: `group-004240-a562c5b01d78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### bitwise_with_map
- Purpose: validates `bitwise` (`^`) result feeding a `map` lookup to set `meta mark`, then verifies per-mark counters.
- Important symbols/configuration: `table ip test-binop`; output rule `meta mark set ip saddr ^ ip daddr map {...}`; input chain has jump map for marks `0..3`.
- Dependencies: nft support flags `NFT_TEST_HAVE_bitwise_multireg`, `NFT_TEST_HAVE_bitshift`; loopback + `ping`.
- Integration role: packetpath regression for expression composition (`bitwise` + `map`) and counter routing.
- Risks: relies on exact `nft list chain` text/format and packet counts; fragile if output formatting changes.
- Study notes: ping to `127.0.0.1` expects mark `1`, ping to `127.1.2.3` expects mark `2`; zero-counters are validated by external dump logic.

### bridge_pass_up
- Purpose: checks bridge packet path behavior when packet is rewritten to host (`meta pkttype set host`) and should pass bridge input + IPv4 forward, not bridge forward.
- Important symbols/configuration: three namespaces + bridge in middle namespace; bridge PREROUTING sets `ether daddr` from `meta ibrhwaddr` and `meta mark 1`; counters in bridge `INPUT`, bridge `FORWARD`, and ip `FORWARD`.
- Dependencies: `NFT_TEST_HAVE_meta_ibrhwaddr`, netns/veth/bridge, `sysctl ip_forward`.
- Integration role: verifies cross-family hook traversal (bridge + ip) after L2 rewrite.
- Risks: `ping ... || true` suppresses traffic failure root cause; grep-based zero/non-zero checks are brittle.
- Study notes: expected outcome is packets seen in bridge input and ip forward, but not in bridge forward.

### cgroupv2
- Purpose: validates `socket cgroupv2` matching across cgroup levels and across changed cgroup root mount.
- Important symbols/configuration: `table inet testcgrpv2` with named counters and `socket cgroupv2 level {1,2} "path"` rules; self-migration into cgroups before `socat` connect.
- Dependencies: `NFT_TEST_HAVE_socat`, `NFT_TEST_HAVE_cgroupsv2`, writable `/sys/fs/cgroup`, `unshare`, bind-mount.
- Integration role: regression for cgroup pathname resolution and rule matching stability when mount root changes.
- Risks: cleanup/mount path bug likely (`umount /sys/fs/group/`); heavy dependence on host cgroup permissions/layout.
- Study notes: positive matches expected for `nft-test1a`/`nft-test1a/nft-test2a`, all dummy branches must stay at 0.

### dup
- Purpose: tests bridge/netdev `dup to` behavior on ingress and egress, plus dup-to-self safety.
- Important symbols/configuration: 4 namespaces with bridge in `ns2`; rules `dup to "veth3"` and later `dup to "veth4"`; per-receiver netdev counters.
- Dependencies: netns/veth/bridge, `ping`, `arping`, nft netdev ingress/egress.
- Integration role: packet duplication correctness and non-crash behavior in bridge path.
- Risks: packet timing/race around counters and promisc mode; assumes one packet exactly.
- Study notes: for `dup to veth3`, both `ns3` and `ns4` should observe ICMP; dup-to-self only checks kernel stability (no crash).

### dup_ip
- Purpose: tests IP-family `dup to <addr> device <if>` in routed topology for prerouting and postrouting.
- Important symbols/configuration: router namespace with `ip_forward=1`; prerouting rule on `veth1`, then postrouting rule on `veth4`; counters in receiver namespaces.
- Dependencies: netns/veth, routing setup, nft ip hooks, `ping`.
- Integration role: validates L3 duplication semantics in routing path.
- Risks: ruleset defines `counter rxc` twice in same table (likely parse/name conflict risk); `set -x` noise; strict packet-count assumptions.
- Study notes: `ns3` gets alias `10.0.4.1/32` so duplicated packets to `.4.1` are accepted locally.

### flowtables
- Purpose: verifies TCP flowtable offload lifecycle and timeout handoff back to conntrack path.
- Important symbols/configuration: `table ip6 filter` with `flowtable f1` on ingress devices; forward rule `ct state established,related ... flow add @f1`; timeout tunables set via sysctl.
- Dependencies: `NFT_TEST_HAVE_socat`, conntrack visibility (`/proc/net/nf_conntrack`), IPv6 routing, `ethtool`.
- Integration role: regression for flow offload timeout behavior (`OFFLOAD` tag removal/reentry).
- Risks: timing-sensitive sleeps (5s/6s windows); environment must expose conntrack and flowtable features.
- Study notes: after `nf_flowtable_tcp_timeout=5`, OFFLOAD should disappear after idle then reappear on new packet.

### fwd
- Purpose: tests bridge/netdev `fwd to` redirection on ingress and egress, including fwd-to-self safety.
- Important symbols/configuration: bridge topology; ingress rule redirects ICMP destined to `10.0.1.4` toward `veth3`; receiver counters assert ns3 gets packets and ns4 does not.
- Dependencies: netns/veth/bridge, `ping`, `arping`, nft netdev hooks.
- Integration role: validates forwarding override (single-destination redirection) semantics.
- Risks: assumes exact packet counts and no background traffic; relies on promisc behavior on ns3.
- Study notes: final phase with `fwd to "veth4"` is a non-crash assertion and expects zero increments in receiver counters.

### fwd_ip
- Purpose: tests `fwd ip to <addr> device <if>` on netdev ingress and egress in routed setup.
- Important symbols/configuration: ingress rule on `veth1` and later egress rule on `veth4`; ns3 counter should become `2`, ns4 `0`.
- Dependencies: netns/veth, IPv4 forwarding, route setup, nft netdev fwd-ip support.
- Integration role: L3 redirect behavior for packetpath fast hooks.
- Risks: strict count checks can be flaky with retransmissions; `set -x` may obscure logs in harness output.
- Study notes: adds `10.0.4.1/32` to ns3 so traffic originally for ns4 can terminate at ns3 after forwarding rewrite.

### last
- Purpose: validates `last` expression annotation state transitions (`never` -> elapsed seconds since match).
- Important symbols/configuration: `inet filter input` rule `icmp type echo-request last`; checks output text for `last used ...`.
- Dependencies: loopback ICMP/ping, nft human-readable listing.
- Integration role: metadata/reporting correctness test for `last` tracking.
- Risks: time-window regex (`[1-3]s`, `[4-6]s`) can be flaky on loaded systems.
- Study notes: explicitly checks timestamp is not continuously refreshed without new packets.

### match_l4proto
- Purpose: compares direct L4 match (`udp dport`) vs `meta l4proto udp` in netdev ingress/egress and bridge input/output.
- Important symbols/configuration: two-phase test (netdev then bridge), counters `ingress/_2`, `egress/_2`, `input/_2`, `output/_2`; IPv4 then IPv6.
- Dependencies: `NFT_TEST_HAVE_netdev_egress`, `NFT_TEST_HAVE_socat`, netns/veth/bridge.
- Integration role: parser/runtime equivalence check for protocol matching across hook families.
- Risks: repeated sleeps and packet timing assumptions; cleanup/recreate namespace sequence must stay consistent.
- Study notes: sends exactly five UDP messages each direction and expects paired counters to equal `5`.

### meta_time
- Purpose: validates `meta hour/day/time` range matching and invalid time-format rejection.
- Important symbols/configuration: generated in-range/out-of-range windows via `date`; counters `matched` and `unmatch`; invalid rule insertions for `24:00` and negative time.
- Dependencies: `NFT_TEST_HAVE_meta_time`, `NFT_TEST_LIBRARY_FILE` (`assert_pass/assert_fail`), loopback ping.
- Integration role: temporal match expression correctness + input validation.
- Risks: depends on local clock/timezone and GNU `date -d` behavior.
- Study notes: one ping should increment only in-range rules, yielding `matched=4`, `unmatch=0`.

### nat_ftp
- Purpose: end-to-end FTP helper NAT regression (IPv6) across passive/active, DNAT-only, SNAT-only, and combined NAT.
- Important symbols/configuration: router/client/server netns; `ct helper ftp-standard`; NAT chains `PRE-dnat` and `POST-srcnat`; data integrity via `cmp`.
- Dependencies: `tcpdump`, `curl`, `vsftpd`, `conntrack`, `nf_nat_ftp` module, real root (`NFT_TEST_HAS_REALROOT=y`), helper asserts library.
- Integration role: validates helper-assisted control/data channel NAT rewriting and protocol correctness.
- Risks: environment-heavy and flaky under missing kernel modules/capabilities; relies on packet capture and conntrack tooling.
- Study notes: asserts both successful transfer and observed NATed FTP control traffic source/destination tuple.

### payload
- Purpose: broad payload mangling/matching test for TCP/UDP/UDP-zero-checksum across netdev + inet + bridge families (IPv4/IPv6).
- Important symbols/configuration: rules set and re-match L4 destination ports (`set 7779`, `set 8889`, etc.); optional `udp checksum set 0`; many counters for pre/post-mangle.
- Dependencies: `NFT_TEST_HAVE_netdev_egress`, `NFT_TEST_HAVE_socat`, netns/veth/bridge.
- Integration role: packet rewrite pipeline correctness and checksum handling.
- Risks: very timing-sensitive with repeated setup/teardown and sleeps; extensive counter assumptions can fail under retries/retransmits.
- Study notes: every scenario validates all relevant counters are non-zero, then repeats after moving ns1 to bridge mode.

### policy
- Purpose: checks base-chain policy behavior including `goto` underflow handling.
- Important symbols/configuration: `inet filter input` with policy `accept` then later policy `drop`; traffic probes to `127.0.0.2` and `127.0.0.1`.
- Dependencies: loopback + ping, nft reload.
- Integration role: simple policy regression for default verdict behavior.
- Risks: no explicit `set -e`; a few pings are not strictly asserted until later lines.
- Study notes: expects underflow path to inherit policy; first ruleset should allow, second should block unmatched loopback ping.

### rate_limit
- Purpose: tests dynamic-set based rate limiting for ICMP and TCP new connections.
- Important symbols/configuration: sets `icmp1` (dynamic+timeout) and `http1`; `limit rate ... burst ...` in `update`/`add` expressions; chain rewrite mid-test.
- Dependencies: `NFT_TEST_HAVE_socat`, nft test library assertions, netns/veth.
- Integration role: validates per-key token-bucket behavior, element timeout reset, and reject behavior.
- Risks: timing-dependent sleeps and flood ping behavior; test outcome can vary with scheduler jitter.
- Study notes: exercises two client source IPs independently and reconfigures TCP rule from `1/min burst 5` to `1/sec burst 1`.

### reject_loopback
- Purpose: validates reject behavior on loopback for IPv4/IPv6 ICMP and TCP, including no reject-on-reject loops.
- Important symbols/configuration: multiple ruleset loaders (`inet`, `netdev`, and `_loop` variants) with counters `tcprstc/icmp4c/icmp6c`; `test_all` probes ping + TCP connects.
- Dependencies: `NFT_TEST_HAVE_socat`, loopback, timeout binary.
- Integration role: regression against recursive reset/unreachable generation and packet-path handling in prerouting/ingress.
- Risks: tolerant counter windows (`max_packetcount`) indicate retransmission variability; minor message typo in IPv6 ping label.
- Study notes: `_loop` rulesets intentionally nonsensical to stress anti-loop safeguards; counters confirm bounded behavior.

### set_flush_add_atomic_bitmap
- Purpose: wrapper test for atomic `flush set` + `add element` semantics using bitmap backend.
- Important symbols/configuration: sources helper `set_flush_add_atomic_helpers`; calls `set_flush_add_create_topo "bitmap"` and `set_flush_add_atomic_run_test`.
- Dependencies: helper script under `$NFT_TEST_BASEDIR/helpers`.
- Integration role: backend-specific coverage with shared orchestration logic.
- Risks: behavior opaque here; correctness depends on helper implementation.
- Study notes: element domain tested is `icmp_type` with echo request/reply values.

### set_flush_add_atomic_hash
- Purpose: same atomic flush/add test pattern for hash backend with tuple keys.
- Important symbols/configuration: type `ipv4_addr . ipv4_addr`, set option `size 2`, selector `ip saddr . ip daddr`.
- Dependencies: shared atomic helper script + topology variables from helper.
- Integration role: verifies tuple-hash backend update atomicity.
- Risks: tiny set size may be intentionally tight; helper must serialize operations correctly.
- Study notes: test data uses bidirectional client/server IP tuple elements.

### set_flush_add_atomic_hash_fast
- Purpose: atomic flush/add coverage for `hash_fast` backend.
- Important symbols/configuration: type `ipv4_addr`, `size 2`, selector `ip saddr`.
- Dependencies: shared atomic helper.
- Integration role: fast-hash backend parity with other set implementations.
- Risks: same helper opacity; low element count may not catch scaling edge cases.
- Study notes: focuses on single-dimension lookup instead of tuple/interval behavior.

### set_flush_add_atomic_pipapo
- Purpose: atomic flush/add test for pipapo backend.
- Important symbols/configuration: requires `NFT_TEST_HAVE_pipapo`; tuple type `ipv4_addr . ipv4_addr` with `flags interval`.
- Dependencies: pipapo kernel/userland support + shared helper.
- Integration role: ensures interval-capable pipapo backend honors atomic replacement.
- Risks: feature-gated and unsupported environments skip; interval semantics depend on backend correctness.
- Study notes: mirrors hash tuple traffic selector for cross-backend comparison.

### set_flush_add_atomic_rbtree
- Purpose: atomic flush/add test for interval `rbtree` backend.
- Important symbols/configuration: type `ipv4_addr`, `flags interval`, two complementary ranges around a small gap.
- Dependencies: shared helper and interval set support.
- Integration role: checks interval set rebuild atomics.
- Risks: boundary-inclusive interval parsing is critical; helper must validate no transient mismatch.
- Study notes: chosen ranges likely ensure only specific source window misses during match checks.

### set_flush_add_atomic_rhash
- Purpose: atomic flush/add test for dynamic `rhash` backend.
- Important symbols/configuration: type `ipv4_addr`, `flags dynamic`, selector `ip saddr`.
- Dependencies: shared helper.
- Integration role: covers resizable-hash backend behavior during atomic set replacement.
- Risks: dynamic behavior may vary by kernel version; script itself provides little direct diagnostics.
- Study notes: structure is intentionally minimal because helper centralizes assertions.

### set_lookups
- Purpose: tests set lookup typing/`typeof` with concatenations, iface index/name coercion, and interval/non-interval combinations.
- Important symbols/configuration: sets `s/s2/s3/s4` plus negative sets `nomatch/nomatch2`; chain mixes `meta iif`, literal `1`, and `"lo"` in lookups.
- Dependencies: nft concat/set support, loopback ping; pipapo requirement marker.
- Integration role: parser + runtime lookup coercion regression across key representations.
- Risks: mostly relies on external dump validation; script doesn’t assert counters directly.
- Study notes: adds elements post-create (`add element`) to validate runtime mutability with typed/typeof sets.

### set_match_nomatch_bitmap
- Purpose: validates match/nomatch split for bitmap-like DSCP set lookup.
- Important symbols/configuration: set `s` (`typeof ip dscp`), counters `match` and `nomatch`, loop over QoS values `1..7`.
- Dependencies: loopback ping with `-Q`, nft output chain rules.
- Integration role: basic set membership behavior for DSCP key space.
- Risks: no explicit final assertion in script; relies on harness dump validation.
- Study notes: inserts `{0x1,0x2,0x4,0x7}`, so expected mixed hits and misses across the 1..7 sweep.

### set_match_nomatch_hash
- Purpose: helper-driven set match/nomatch test for `hash` backend.
- Important symbols/configuration: key type `ifname . ipv4_addr`, selector `meta iifname . ip daddr`, option `size 16536`.
- Dependencies: `set_match_nomatch_helpers`.
- Integration role: backend-specific wrapper around common match/nomatch scenario.
- Risks: assertions and topology details are hidden in helper.
- Study notes: large size likely avoids collisions/resizing artifacts during deterministic checks.

### set_match_nomatch_hash_fast
- Purpose: helper-driven match/nomatch test for `hash_fast`.
- Important symbols/configuration: key type `ipv4_addr`, selector `ip daddr`, option `size 16536`.
- Dependencies: same helper framework.
- Integration role: parity testing across hash backend variants.
- Risks: thin wrapper gives limited local diagnostics.
- Study notes: contrasts with tuple-based hash test by using single-field destination key.

### set_match_nomatch_rbtree
- Purpose: helper-driven match/nomatch test for interval `rbtree`.
- Important symbols/configuration: key type `ipv4_addr`, option `flags interval`, selector `ip daddr`.
- Dependencies: common helper.
- Integration role: interval-tree backend coverage for membership/non-membership path.
- Risks: interval boundary bugs would surface only through helper assertions.
- Study notes: same orchestration as hash tests, differing only backend/type flags.

### set_match_nomatch_rhash
- Purpose: helper-driven match/nomatch test for `rhash`.
- Important symbols/configuration: key type `ipv4_addr`, no extra flags, selector `ip daddr`.
- Dependencies: common helper.
- Integration role: resizable hash backend membership behavior validation.
- Risks: opaque helper assertions; backend-specific resize behavior may add nondeterminism.
- Study notes: simplest backend wrapper in this family.

### socket
- Purpose: exercises `socket transparent 0` expression in prerouting/input/output on SYN packets.
- Important symbols/configuration: loopback listener on random port; identical SYN match rule in three base chains with counters.
- Dependencies: `NFT_TEST_HAVE_socat`, loopback, timeout.
- Integration role: smoke test for socket lookup expression on local TCP connect path.
- Risks: script intentionally does not assert counters; relies on external dump/harness validation.
- Study notes: one connect attempt is enough to hit SYN path and ensure no runtime error.

### stateless_nat
- Purpose: validates stateless header rewrite NAT via filter prerouting (no conntrack/NAT chain) for IPv4/IPv6 TCP/UDP.
- Important symbols/configuration: 4-namespace topology with two servers; prerouting rewrites `ip daddr` client->s1 and `ip saddr` s1->client to s2 identity; response string checks.
- Dependencies: `NFT_TEST_HAVE_socat`, chain binding support marker, nft test library.
- Integration role: demonstrates route-preserving bidirectional stateless translation correctness.
- Risks: asymmetric rewrite logic depends on topology/interface names; no conntrack means limited realism vs stateful NAT.
- Study notes: phase-based assertions prove baseline (`server 2`) then translated behavior (`server 1` when targeting server2 address).

### tcp_options
- Purpose: tests TCP option matching/reset actions on SYN and confirms expected option counters.
- Important symbols/configuration: output-chain rules for option kinds (`fastopen`, `sack-perm`, `maxseg`, `nop`), `reset tcp option fastopen`, and final drop.
- Dependencies: `NFT_TEST_HAVE_reset_tcp_options`, `NFT_TEST_HAVE_socat`, loopback connect attempt.
- Integration role: parser/runtime correctness for TCP option predicates and rewrite side effects.
- Risks: SYN retransmissions can inflate counters (noted in comments); test guards only zero/non-zero.
- Study notes: `nomatchc` must remain `0`; `sackpermc`, `maxsegc`, `nopc` must be non-zero.

### tcp_reset
- Purpose: regression for kernel warning path when rejecting with TCP reset on loopback (historical flow dissector issue).
- Important symbols/configuration: input rejects for `127.0.0.1:5555` and `::1:5555`, `meta nftrace set 1`; final rule `tcp dport 5555 counter`.
- Dependencies: `NFT_TEST_HAVE_socat`, loopback.
- Integration role: ensures reset handling doesn’t crash/warn and does not reach trailing counter rule.
- Risks: no explicit dmesg/WARN check in script; infers success from rule counters and command completion.
- Study notes: expects ruleset grep to find `counter packets 0 bytes 0`, proving reject consumed traffic before trailing counter.

### type_route_chain
- Purpose: validates `type route hook output` modifications (DSCP/mark) affecting policy routing for IPv4/IPv6.
- Important symbols/configuration: multi-namespace dual-router + dual-bridge topology; output route chain sets `ip/ip6 dscp` or `meta mark`; `ip rule`/table `100` reroutes via router2.
- Dependencies: `NFT_TEST_HAVE_tcpdump`, nft test library, advanced netns/bridge routing.
- Integration role: confirms route-type chain updates packet metadata early enough to influence route lookup.
- Risks: complex topology and pcap timing increase flake probability; typo in cleanup messages not functional.
- Study notes: `check_icmp_in_r1` expects no echo-request on router1 ingress (`r1_br0`) but does see echo-reply, proving outbound reroute path.

### vlan_8021ad_tag
- Purpose: tests matching of single 802.1ad VLAN-tagged traffic at netdev ingress.
- Important symbols/configuration: vlan subinterfaces with `proto 802.1ad` and id `123`; rule matches source MAC, ether type `8021ad`, vlan id, IP dst, ICMP type.
- Dependencies: netns/veth/vlan, ping, nft netdev.
- Integration role: validates provider-bridge tag parsing in matcher pipeline.
- Risks: fixed expected byte count (`84`) may vary with ICMP payload/stack behavior.
- Study notes: success condition is chain counter showing exactly one matched ping packet.

### vlan_mangling
- Purpose: validates VLAN ID and PCP rewriting on ingress and egress in netdev hooks.
- Important symbols/configuration: ns1 uses VLAN 123, ns2 uses VLAN 321; ingress chain rewrites `vlan id set 321`; egress rewrites back to `123` and sets `vlan pcp 6`.
- Dependencies: `NFT_TEST_HAVE_netdev_egress`, netns/veth/vlan.
- Integration role: confirms bidirectional VLAN tag mangling keeps end-to-end connectivity.
- Risks: verification logic is indirect (`grep counter packets 0` should find none); could miss partial failures.
- Study notes: includes ARP and ICMP paths in rewrite chains to keep neighbor discovery + ping functional.

### vlan_qinq
- Purpose: tests QinQ parsing across stacked VLAN devices and at raw parent ingress.
- Important symbols/configuration: outer `802.1ad` id `10`, inner `802.1q` id `100`; three netdev chains on `veth0`, `vlan10`, and `vlan10.100`.
- Dependencies: netns/veth, nested VLAN support, ping.
- Integration role: validates multi-tag visibility at different device layers.
- Risks: pass/fail uses absence of `packets 0`; assumes clean environment without extra traffic.
- Study notes: c1 checks full tag stack at raw device, c2 checks inner tag on outer VLAN device, c3 checks plain IP on fully decapsulated subinterface.

