# Research: sources/base-system/nftables/tests/shell/features/netdev_chain_without_device.nft

Source group: `group-004204-9b0f968948cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/nftables/tests/shell/features/bitshift.nft`
- **Purpose / integration role:** Feature probe for kernel support of bitwise shift expressions in rules (`meta mark << 2`).
- **Key symbols/config:** `table ip t`, `chain c`, statement `meta mark set meta mark << 2`.
- **Dependencies:** nft parser + kernel nf_tables bitwise shift support (comment references v5.6-era commit).
- **Risks / study notes:** Pure load-time syntax/feature gate; no runtime packet-path validation.

### FILE: `sources/base-system/nftables/tests/shell/features/bitwise_multireg.nft`
- **Purpose / integration role:** Confirms bitwise ops can combine two register-sourced values (`ct mark | meta mark`).
- **Key symbols/config:** `ct mark set ct mark | meta mark` inside `inet` family chain.
- **Dependencies:** conntrack (`ct`) and metadata expression support.
- **Risks / study notes:** Minimal probe; does not verify resulting mark value correctness.

### FILE: `sources/base-system/nftables/tests/shell/features/catchall_element.nft`
- **Purpose / integration role:** Tests catch-all set/map element (`*`) acceptance.
- **Key symbols/config:** map `inet_service : inet_service`, `elements = { * : 42 }`.
- **Dependencies:** kernel/userspace support for catch-all element encoding.
- **Risks / study notes:** Checks declaration acceptance only; not lookup behavior precedence with specific keys.

### FILE: `sources/base-system/nftables/tests/shell/features/cgroupsv2.nft`
- **Purpose / integration role:** Feature gate for socket cgroupv2 matching in rules.
- **Key symbols/config:** `socket cgroupv2 level 1 "user.slice" counter`.
- **Dependencies:** nft `socket` expression + cgroupv2-aware kernel support.
- **Risks / study notes:** Probe may be environment-sensitive if cgroup hierarchy naming differs; still mainly parse/load check.

### FILE: `sources/base-system/nftables/tests/shell/features/chain_binding.nft`
- **Purpose / integration role:** Tests support for chain binding/jump-to-anonymous block semantics.
- **Key symbols/config:** `jump { counter; }`.
- **Dependencies:** nf_tables chain binding feature.
- **Risks / study notes:** Very narrow syntax probe; no control-flow/runtime packet checks.

### FILE: `sources/base-system/nftables/tests/shell/features/comment.sh`
- **Purpose / integration role:** Verifies chain `comment` userdata round-trips through `list ruleset`.
- **Key symbols/config:** `EXPECTED` ruleset with `comment "test"`; `diff -u` against listed ruleset.
- **Dependencies:** `$NFT` CLI, process substitution, stable textual output formatting.
- **Risks / study notes:** String formatting differences can fail test despite semantic equivalence.

### FILE: `sources/base-system/nftables/tests/shell/features/ctexpect.nft`
- **Purpose / integration role:** Feature probe for `ct expectation` stateful object support.
- **Key symbols/config:** `ct expectation ctexpect { protocol tcp; dport 5432; timeout 1h; size 12; }`.
- **Dependencies:** conntrack expectation object support in kernel + nft userspace syntax.
- **Risks / study notes:** No traffic-driven validation of expectation behavior.

### FILE: `sources/base-system/nftables/tests/shell/features/cttimeout.nft`
- **Purpose / integration role:** Tests `ct timeout` object definition support.
- **Key symbols/config:** `policy = { established: 120 }` for TCP timeout object.
- **Dependencies:** conntrack timeout object support.
- **Risks / study notes:** Only definition load is checked, not applied timeout effect.

### FILE: `sources/base-system/nftables/tests/shell/features/curl.sh`
- **Purpose / integration role:** Environment capability check for `curl` with FTP protocol support.
- **Key symbols/config:** `curl --version | grep "^Protocols: " | grep -q " ftp"`.
- **Dependencies:** `curl`, `grep`.
- **Risks / study notes:** Output-format dependent; distro-specific version text could change matching behavior.

### FILE: `sources/base-system/nftables/tests/shell/features/destroy.nft`
- **Purpose / integration role:** Probes support for `destroy` operation in nft grammar/ABI.
- **Key symbols/config:** `destroy table t`.
- **Dependencies:** userspace and kernel support for destroy netlink op.
- **Risks / study notes:** Single-command capability check; assumes non-existing/clean state handling by harness.

### FILE: `sources/base-system/nftables/tests/shell/features/dynset_op_delete.nft`
- **Purpose / integration role:** Tests dynamic set element deletion operation in rule context.
- **Key symbols/config:** dynamic set `s`, rule `delete @s { tcp dport }`.
- **Dependencies:** dynset delete support, TCP payload expression.
- **Risks / study notes:** No packet-driven insertion/deletion lifecycle verification.

### FILE: `sources/base-system/nftables/tests/shell/features/elem_timeout_update.sh`
- **Purpose / integration role:** Validates timeout-update semantics for existing set element expiry handling.
- **Key symbols/config:** add element with `expires 1ms`, sleep, `get element`; expects failure (`exit 111` if still present).
- **Dependencies:** `$NFT`, timing/sleep granularity.
- **Risks / study notes:** Timing-sensitive and potentially flaky on slow/loaded systems.

### FILE: `sources/base-system/nftables/tests/shell/features/empty_netdev_chains.sh`
- **Purpose / integration role:** Checks netdev chain persistence when referenced device is deleted.
- **Key symbols/config:** namespace via `unshare -n`; create dummy `d0`, bind chain `devices = { d0 }`, delete link, list chain.
- **Dependencies:** `unshare`, `ip`, `$NFT`.
- **Risks / study notes:** Requires privileges/network namespace support; validates survivability, not packet handling afterward.

### FILE: `sources/base-system/nftables/tests/shell/features/flowtable_counter.sh`
- **Purpose / integration role:** Verifies `counter` attribute support in flowtable definition and output round-trip.
- **Key symbols/config:** `flowtable main_ft2 { hook ingress ... devices = { "lo" } counter }`, `diff` against listed ruleset.
- **Dependencies:** flowtable support + loopback interface present.
- **Risks / study notes:** Textual diff can be brittle to formatting changes.

### FILE: `sources/base-system/nftables/tests/shell/features/flowtable_no_devices.nft`
- **Purpose / integration role:** Feature probe for registering flowtable without explicit `devices`.
- **Key symbols/config:** flowtable with `hook ingress priority filter` and `counter`, no device list.
- **Dependencies:** kernel/userspace support for no-device flowtable registration.
- **Risks / study notes:** Acceptance check only; does not test functional offload/path behavior.

### FILE: `sources/base-system/nftables/tests/shell/features/ifname_based_hooks.sh`
- **Purpose / integration role:** Confirms acceptance/rejection behavior for netdev hook chain on non-existent interface name.
- **Key symbols/config:** chain `devices = { foobar123 }` executed inside isolated netns.
- **Dependencies:** `unshare`, `$NFT`.
- **Risks / study notes:** Result depends on intended kernel policy/version; script asserts by command exit behavior only.

### FILE: `sources/base-system/nftables/tests/shell/features/inet_ingress.nft`
- **Purpose / integration role:** Probe for `inet` family ingress hook support.
- **Key symbols/config:** `type filter hook ingress device "lo" priority filter; policy accept;`.
- **Dependencies:** kernel support for inet ingress chain hooks.
- **Risks / study notes:** Device-specific (`lo`) but mostly syntax/registration capability gate.

### FILE: `sources/base-system/nftables/tests/shell/features/inet_nat.nft`
- **Purpose / integration role:** Tests `nat` chain support in `inet` family.
- **Key symbols/config:** `type nat hook prerouting priority dstnat`.
- **Dependencies:** inet-family NAT support in kernel/userspace.
- **Risks / study notes:** No SNAT/DNAT action included; only chain type/hook acceptance.

### FILE: `sources/base-system/nftables/tests/shell/features/inner_matching.nft`
- **Purpose / integration role:** Probes tunnel inner-header matching expressions.
- **Key symbols/config:** `udp dport 4789 vxlan ip saddr 1.2.3.4`.
- **Dependencies:** nft `inner`/vxlan expression support.
- **Risks / study notes:** Pure expression acceptance; no encapsulated traffic test.

### FILE: `sources/base-system/nftables/tests/shell/features/ip_options.nft`
- **Purpose / integration role:** Feature check for IPv4 option matching.
- **Key symbols/config:** `ip option ra value 255`.
- **Dependencies:** nf_tables IPv4 option matcher.
- **Risks / study notes:** Does not verify matcher semantics against crafted packets.

### FILE: `sources/base-system/nftables/tests/shell/features/ipsec.nft`
- **Purpose / integration role:** Probes xfrm/ipsec expression availability.
- **Key symbols/config:** `ipsec in reqid 23`.
- **Dependencies:** xfrm expression support in nf_tables.
- **Risks / study notes:** No real SA/policy setup; only rule acceptance.

### FILE: `sources/base-system/nftables/tests/shell/features/json.sh`
- **Purpose / integration role:** Detects whether active `$NFT` binary supports JSON mode.
- **Key symbols/config:** `$NFT -j list ruleset`.
- **Dependencies:** nft userspace built with JSON support.
- **Risks / study notes:** Simple command exit probe; does not validate JSON schema completeness.

### FILE: `sources/base-system/nftables/tests/shell/features/list_hooks_flowtable_info.sh`
- **Purpose / integration role:** Verifies `list hooks` output includes flowtable references.
- **Key symbols/config:** create inet flowtable on `lo`, then `list hooks netdev device lo | grep flowtable inet t ft`.
- **Dependencies:** `unshare`, `$NFT`, `grep`, flowtable+hook listing support.
- **Risks / study notes:** Output string matching may break with wording/format updates.

### FILE: `sources/base-system/nftables/tests/shell/features/map_lookup.nft`
- **Purpose / integration role:** Tests relaxed map validation allowing lookup-style usage from expression context.
- **Key symbols/config:** map `typeof ip daddr : meta mark`; rule `ip saddr @m`.
- **Dependencies:** set/map validation changes in nf_tables.
- **Risks / study notes:** Unusual key/value types; probe checks acceptance, not logical lookup correctness.

### FILE: `sources/base-system/nftables/tests/shell/features/meta_ibrhwaddr.nft`
- **Purpose / integration role:** Feature probe for bridge input interface hardware-address metadata exposure.
- **Key symbols/config:** `ether daddr set meta ibrhwaddr` in bridge prerouting chain.
- **Dependencies:** bridge-family meta extension support.
- **Risks / study notes:** Kernel-version-sensitive feature; runtime behavior not validated.

### FILE: `sources/base-system/nftables/tests/shell/features/meta_time.nft`
- **Purpose / integration role:** Tests time-based `meta` matcher syntax.
- **Key symbols/config:** `meta time "1970-05-23 21:07:14"`.
- **Dependencies:** nft time matching expression support.
- **Risks / study notes:** Static timestamp parse check; no clock/timezone behavior testing.

### FILE: `sources/base-system/nftables/tests/shell/features/netdev_chain_multidevice.sh`
- **Purpose / integration role:** Verifies netdev ingress chain can bind multiple devices.
- **Key symbols/config:** dummy links `d0/d1`; chain `devices = { "d0", "d1" }`; expected ruleset load.
- **Dependencies:** `ip`, `$NFT`, privileges for link creation.
- **Risks / study notes:** No explicit post-load diff/check in script; success relies on `$NFT -f` exit code.

### FILE: `sources/base-system/nftables/tests/shell/features/netdev_chain_without_device.nft`
- **Purpose / integration role:** Probe for creating netdev hook chain without `device(s)` clause.
- **Key symbols/config:** netdev chain with `hook ingress` and policy, no devices set.
- **Dependencies:** kernel/userspace support for device-less netdev chain declaration.
- **Risks / study notes:** Acceptance-only; runtime applicability unspecified.

### FILE: `sources/base-system/nftables/tests/shell/features/netdev_egress.nft`
- **Purpose / integration role:** Tests availability of netdev egress hook support.
- **Key symbols/config:** `type filter hook egress devices = { lo } priority 0`.
- **Dependencies:** egress hook support in netfilter/nftables.
- **Risks / study notes:** No traffic validation; just declaration gating.

### FILE: `sources/base-system/nftables/tests/shell/features/netmap.nft`
- **Purpose / integration role:** Feature probe for `snat ... map` netmap/prefix translation syntax.
- **Key symbols/config:** NAT postrouting chain, `snat ip prefix to ip saddr map { ... }`.
- **Dependencies:** nft NAT expression with netmap support.
- **Risks / study notes:** Complex transform accepted at parse/load only; translation correctness untested.

### FILE: `sources/base-system/nftables/tests/shell/features/osf.nft`
- **Purpose / integration role:** Tests passive OS fingerprint (`osf`) expression availability.
- **Key symbols/config:** `osf name "Linux"`.
- **Dependencies:** nft_osf module support.
- **Risks / study notes:** Needs signature DB/module for real usefulness; test is only syntax/capability gate.

### FILE: `sources/base-system/nftables/tests/shell/features/pipapo.nft`
- **Purpose / integration role:** Probes set backend support for concatenated interval ranges (pipapo-related capability).
- **Key symbols/config:** set type `ipv4_addr . inet_service`, `flags interval`, range concatenation element.
- **Dependencies:** kernel set backend support for arbitrary concatenation of ranges.
- **Risks / study notes:** No lookup/perf tests; only declaration acceptance.

### FILE: `sources/base-system/nftables/tests/shell/features/position_id.sh`
- **Purpose / integration role:** Validates rule insertion by index/reference ordering behavior.
- **Key symbols/config:** build chain via `add/insert rule ... index 1`, compare full ruleset to `EXPECTED`.
- **Dependencies:** `$NFT`, deterministic rule listing order.
- **Risks / study notes:** Text diff sensitive; good for ordering semantics but not packet behavior.

### FILE: `sources/base-system/nftables/tests/shell/features/prerouting_reject.nft`
- **Purpose / integration role:** Feature check for `reject` support in prerouting-stage filter chain.
- **Key symbols/config:** inet chain on `hook prerouting`, action `reject with icmpx type host-unreachable`.
- **Dependencies:** kernel support for prerouting reject path.
- **Risks / study notes:** No packet-level reject verification.

### FILE: `sources/base-system/nftables/tests/shell/features/rbtree_size_limit.nft`
- **Purpose / integration role:** Regression-style probe around set `size` handling with interval/rbtree backend.
- **Key symbols/config:** interval set, `size 1`, one CIDR element.
- **Dependencies:** correct set backend size accounting behavior.
- **Risks / study notes:** Static declaration; does not attempt overflowing inserts.

### FILE: `sources/base-system/nftables/tests/shell/features/reset_rule.sh`
- **Purpose / integration role:** Tests rule counter reset API/message path.
- **Key symbols/config:** add counter rule, `reset rules chain t c`, then grep for `packets 0 bytes 0`.
- **Dependencies:** `unshare`, `$NFT`, grep, reset-rule support.
- **Risks / study notes:** Output-format dependent; validates reset visibility via CLI text.

### FILE: `sources/base-system/nftables/tests/shell/features/reset_set.sh`
- **Purpose / integration role:** Verifies reset operation for set element counters.
- **Key symbols/config:** set with element counter values, `reset set t s`, grep zeroed counters.
- **Dependencies:** `$NFT`, `unshare`, counter-enabled sets.
- **Risks / study notes:** Same string-format fragility as other grep-based checks.

### FILE: `sources/base-system/nftables/tests/shell/features/reset_tcp_options.nft`
- **Purpose / integration role:** Probe for TCP option reset expression support.
- **Key symbols/config:** `reset tcp option fastopen`.
- **Dependencies:** nft `reset` TCP option feature in parser/kernel.
- **Risks / study notes:** No packet rewrite/normalization behavior verification.

### FILE: `sources/base-system/nftables/tests/shell/features/sctp_chunks.nft`
- **Purpose / integration role:** Tests SCTP chunk matching support.
- **Key symbols/config:** `sctp chunk init 0`.
- **Dependencies:** nft exthdr SCTP chunk support.
- **Risks / study notes:** Acceptance-only, no SCTP traffic test.

### FILE: `sources/base-system/nftables/tests/shell/features/secmark.nft`
- **Purpose / integration role:** Feature gate for `secmark` object definition.
- **Key symbols/config:** secmark label object with SELinux context string.
- **Dependencies:** secmark support in nf_tables/userspace.
- **Risks / study notes:** Environment may lack SELinux relevance; test only validates object declaration.

### FILE: `sources/base-system/nftables/tests/shell/features/set_expr.sh`
- **Purpose / integration role:** Checks ability to define stateful expression (`counter`) inside set definition and round-trip list output.
- **Key symbols/config:** set `typeof ip saddr`, `counter`; compare `list ruleset` to expected text.
- **Dependencies:** set expression support in kernel/userspace.
- **Risks / study notes:** Version nuance noted in comments; textual diff brittleness remains.

### FILE: `sources/base-system/nftables/tests/shell/features/set_with_two_expressions.nft`
- **Purpose / integration role:** Probe for multiple set element expressions in one set (`counter` + `quota`).
- **Key symbols/config:** set `type ipv4_addr`, `counter quota 500 bytes`.
- **Dependencies:** netlink/userspace support for several set expressions.
- **Risks / study notes:** No insertion/use path tested; declaration-only capability check.

### FILE: `sources/base-system/nftables/tests/shell/features/setcount.sh`
- **Purpose / integration role:** Verifies displayed element count metadata for sized set.
- **Key symbols/config:** set `size 2`, one element; grep for `size 2	# count 1`.
- **Dependencies:** `$NFT` textual output includes count comment in expected format.
- **Risks / study notes:** Highly output-format dependent (`tab`/spacing).

### FILE: `sources/base-system/nftables/tests/shell/features/setelem_expiration.sh`
- **Purpose / integration role:** Tests listing of per-element expiration after add with `timeout` + `expires`.
- **Key symbols/config:** dynamic timeout set; add element with `expires 15m59s`; grep `expires 15m`.
- **Dependencies:** element expiration support + `$NFT` rendering.
- **Risks / study notes:** Timing-sensitive; remaining time string may vary and can cause flaky grep windows.

### FILE: `sources/base-system/nftables/tests/shell/features/socat.sh`
- **Purpose / integration role:** Simple prerequisite check that `socat` is installed.
- **Key symbols/config:** `socat -h >/dev/null`.
- **Dependencies:** `socat` binary in PATH.
- **Risks / study notes:** Presence-only check; version/capability not validated.

### FILE: `sources/base-system/nftables/tests/shell/features/stateful_object_update.sh`
- **Purpose / integration role:** Validates stateful object update semantics (re-adding same quota name updates value).
- **Key symbols/config:** add quota twice (`25` then `50 mbytes`), compare full ruleset to expected.
- **Dependencies:** quota object support, deterministic list output.
- **Risks / study notes:** Strict string equality can fail on benign formatting differences.

### FILE: `sources/base-system/nftables/tests/shell/features/synproxy.nft`
- **Purpose / integration role:** Feature probe for `synproxy` object definition.
- **Key symbols/config:** object with `mss`, `wscale`, `timestamp sack-perm`.
- **Dependencies:** nft synproxy support.
- **Risks / study notes:** No handshake/runtime proxy behavior tested.

### FILE: `sources/base-system/nftables/tests/shell/features/table_flag_owner.nft`
- **Purpose / integration role:** Tests support for table ownership flag.
- **Key symbols/config:** `table t { flags owner; }`.
- **Dependencies:** kernel/userspace handling of table owner flag.
- **Risks / study notes:** Semantics (enforcement/permissions) not exercised here.

### FILE: `sources/base-system/nftables/tests/shell/features/table_flag_persist.nft`
- **Purpose / integration role:** Probe for table `persist` flag acceptance.
- **Key symbols/config:** `table t { flags persist; }`.
- **Dependencies:** table flag support in nf_tables stack.
- **Risks / study notes:** No restart/lifecycle persistence behavior verification.

### FILE: `sources/base-system/nftables/tests/shell/features/tcpdump.sh`
- **Purpose / integration role:** Environment prerequisite check for `tcpdump`.
- **Key symbols/config:** `tcpdump -h >/dev/null 2>&1`.
- **Dependencies:** `tcpdump` in PATH.
- **Risks / study notes:** Binary presence only; capture permissions/features untested.

### FILE: `sources/base-system/nftables/tests/shell/features/tunnel.nft`
- **Purpose / integration role:** Feature probe for `tunnel` object with Geneve option fields.
- **Key symbols/config:** `tunnel y` object includes ID, IPs, ports, TTL, multiple `geneve` option entries with class/type/data.
- **Dependencies:** nft tunnel expression/object support including Geneve options.
- **Risks / study notes:** Complex config parse/load check only; no encapsulation/decapsulation validation.

### FILE: `sources/base-system/nftables/tests/shell/features/vsftpd.sh`
- **Purpose / integration role:** Prerequisite check for `vsftpd` availability.
- **Key symbols/config:** `which vsftpd >/dev/null`.
- **Dependencies:** `which`, `vsftpd`.
- **Risks / study notes:** `which` behavior varies slightly across shells/distros; still a standard presence probe.

### FILE: `sources/base-system/nftables/tests/shell/features/xtables_xlate.sh`
- **Purpose / integration role:** Verifies compat-extension translation path from `iptables-nft` to nftables (comment match with userdata propagation).
- **Key symbols/config:** checks `iptables-nft --version` contains `nf_tables`; temporary netns; add FORWARD rule with `-m comment --comment foobar`; validate verbose output contains compat extension hint and nft chain listing contains `foobar`.
- **Dependencies:** `iptables-nft`, `ip netns`, `$NFT`, compat extension libs (libxtables), privileges for netns.
- **Risks / study notes:** Multi-tool integration test, environment-heavy; failures can stem from missing binaries/namespaces rather than nft core logic.

