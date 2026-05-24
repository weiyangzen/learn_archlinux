# Research: sources/base-system/iproute2/man/man8/ip-tcp_metrics.8

Source group: `group-003347-8dfc048938aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/man/man8/ip-link.8.in`
- **Purpose:** Canonical reference for `ip link` lifecycle and per-link-type configuration (create/change/delete/show, XDP, VF, bridge/bond slave, namespace moves).
- **Important symbols/config:** Massive grammar around `TYPE`, `ETYPE`, `VFVLAN`; key knobs include `netns`, `master/nomaster`, `xdp*`, `protodown_reason`, offload sizes (`gso/gro*`), and many type-specific blocks (VXLAN/GENEVE/GRE/SRv6-adjacent link types, etc.).
- **Dependencies:** Kernel rtnetlink support per device type/feature; external tools mentioned (`ethtool`, `iptables`, `iw`); config files like `@SYSCONF_USR_DIR@/group`, `protodown_reasons.d`.
- **Integration role:** Central manpage for interface orchestration used by higher-level docs (`ip.8`, `ip-route.8`, `ip-vrf.8`) and operational scripts.
- **Risks:** `ip link set` multi-parameter partial failure warning; many options are mutually exclusive or hardware/driver dependent; namespace moves can fail for netns-local devices.

### `sources/base-system/iproute2/man/man8/ip-macsec.8`
- **Purpose:** Configures MACsec secure channels/associations (`ip macsec ...`) on devices created via `ip link type macsec`.
- **Important symbols/config:** `tx/rx sa`, `pn` vs `xpn`, `salt`, `ssci`, ciphers (`gcm-aes-*` incl. XPN), `offload {off|phy|mac}`.
- **Dependencies:** MACsec link creation path in `ip link`; key management expectations via 802.1X/wpa_supplicant.
- **Integration role:** Specialized operational layer on top of `ip link` MACsec device.
- **Risks:** Explicit warning against static long-lived keys due to IV reuse risk; XPN mode requires strict option set (`xpn` + `salt` + `ssci`).

### `sources/base-system/iproute2/man/man8/ip-maddress.8`
- **Purpose:** Manage static link-layer multicast MAC subscriptions.
- **Important symbols/config:** `ip maddress add|del MULTIADDR dev NAME`, `show`.
- **Dependencies:** Device-level multicast reception behavior in kernel.
- **Integration role:** Narrow utility under `ip` umbrella for L2 multicast address lists.
- **Risks:** Cannot statically join protocol multicast groups; only link-layer address attachment.

### `sources/base-system/iproute2/man/man8/ip-monitor.8`
- **Purpose:** Live or replay monitoring of rtnetlink object changes.
- **Important symbols/config:** Object list (`link/address/route/.../nexthop`), `file`, `label`, `all-nsid`, `dev`, `-t/-ts`.
- **Dependencies:** RTNETLINK socket; binary log files from `rtmon`.
- **Integration role:** Observability tool for all `ip` configuration events and namespace-aware debugging.
- **Risks:** Event interpretation depends on object filters; replay files must be binary netlink format.

### `sources/base-system/iproute2/man/man8/ip-mptcp.8`
- **Purpose:** Configure MPTCP path manager (`endpoint`, `limits`, `monitor`).
- **Important symbols/config:** Endpoint flags (`signal`, `subflow`, `laminar`, `backup`, `fullmesh`, `implicit`), IDs (0 reserved), limits (`subflow`, `add_addr_accepted`).
- **Dependencies:** Kernel MPTCP PM behavior and routing/interface binding.
- **Integration role:** Control plane for subflow discovery/topology strategy.
- **Risks:** Complex flag interactions (`fullmesh` precedence), route/interface misbinding if `dev` omitted in multi-homed setups.

### `sources/base-system/iproute2/man/man8/ip-mroute.8`
- **Purpose:** Show multicast routing cache entries.
- **Important symbols/config:** `show` filters by `to`, `from`, `iif`, `table`.
- **Dependencies:** User-space mrouting daemon (`pimd`, `mrouted`) populates cache.
- **Integration role:** Read-only inspection of multicast forwarding state.
- **Risks:** Administrative mutation not supported via current interface (explicit limitation).

### `sources/base-system/iproute2/man/man8/ip-neighbour.8`
- **Purpose:** Manage ARP/ND neighbor entries and proxy entries.
- **Important symbols/config:** `add/del/change/replace/show/flush/get`, NUD states, flags (`managed`, `extern_learn`, `extern_valid`, `proxy`, `router`).
- **Dependencies:** Kernel neighbor tables and NUD state machine.
- **Integration role:** Core L2/L3 adjacency control for routing and reachability.
- **Risks:** Warning about modifying kernel-created `noarp` entries; state/GC semantics can surprise controllers.

### `sources/base-system/iproute2/man/man8/ip-netconf.8`
- **Purpose:** Show IPv4/IPv6 per-interface networking sysctl-like parameters.
- **Important symbols/config:** `ip netconf show [dev NAME]`.
- **Dependencies:** `/proc/sys/net/ipv[4|6]/conf/*`.
- **Integration role:** Lightweight visibility into forwarding/rp_filter/proxy knobs.
- **Risks:** Documentation says “monitor” but interface shown is effectively display-oriented; avoid assuming active watch mode from this page alone.

### `sources/base-system/iproute2/man/man8/ip-netns.8.in`
- **Purpose:** Create/manage named network namespaces and execute commands within them.
- **Important symbols/config:** `add/attach/del/set/identify/pids/exec/monitor/list-id`; placeholders `@NETNS_RUN_DIR@`, `@NETNS_ETC_DIR@`.
- **Dependencies:** `setns(2)`, mount namespaces, `/proc`, namespace naming conventions.
- **Integration role:** Foundation primitive for isolation used by many `ip`/`rdma` workflows.
- **Risks:** Deleting netns with running processes can “strand” moved physical devices until process exit; nsid mapping is per-namespace and immutable once assigned.

### `sources/base-system/iproute2/man/man8/ip-nexthop.8`
- **Purpose:** Manage reusable nexthop objects and groups (incl. resilient hashing).
- **Important symbols/config:** `id`, `via/dev/onlink`, `group`, `type {mpath|resilient}`, `buckets`, `idle_timer`, `unbalanced_timer`, `fdb`, bucket introspection commands.
- **Dependencies:** Kernel nexthop tables; route entries may reference `nhid`.
- **Integration role:** Decouples route entries from next-hop definitions for reuse and dynamic updates.
- **Risks:** Group constraints (e.g., fdb groups require fdb nexthops); resilient parameters have behavior impact (flow churn/rebalancing).

### `sources/base-system/iproute2/man/man8/ip-ntable.8`
- **Purpose:** Tune neighbor table behavior (thresholds, timers, probing, queue sizes).
- **Important symbols/config:** `change name ...` with many timing/queue knobs; `show`.
- **Dependencies:** Kernel ARP/ND table internals.
- **Integration role:** Performance/scaling control for neighbor subsystem.
- **Risks:** Aggressive tuning can trigger resolution storms, drops, or excessive GC.

### `sources/base-system/iproute2/man/man8/ip-route.8.in`
- **Purpose:** Full routing table management, lookup, save/restore, flush, advanced encapsulations.
- **Important symbols/config:** `ROUTE/NH/ENCAP` grammars; route types/scopes/tables/protos; `nhid`; SRv6 (`seg6`, `seg6local` flavors), IOAM6, MPLS, BPF, XFRM encap.
- **Dependencies:** Kernel FIB + policy routing + per-feature kernel support; config maps in `@SYSCONF_*` (`rt_tables`, `rt_scopes`, etc.).
- **Integration role:** Core dataplane control endpoint consumed by nearly all higher-level network automation.
- **Risks:** Very feature-dense with many mode-specific constraints; behavior differs by kernel version (e.g., IPv4 route cache removal note).

### `sources/base-system/iproute2/man/man8/ip-rule.8.in`
- **Purpose:** Manage RPDB policy-routing rules.
- **Important symbols/config:** Selectors (`from/to/fwmark/iif/oif/uidrange/ipproto/sport/dport/flowlabel/dscp`), actions (`table`, `nat`, `goto`, suppressors), priorities.
- **Dependencies:** Routing tables and rule scan order semantics.
- **Integration role:** Traffic steering control plane above base route lookup.
- **Risks:** Priority inversion/misordering easily causes outages; doc warns changes may require route-cache flush semantics in scripted batches.

### `sources/base-system/iproute2/man/man8/ip-sr.8`
- **Purpose:** Configure SRv6 internal parameters (HMAC map and tunnel source address).
- **Important symbols/config:** `hmac set KEYID ALGO`, `tunsrc set ADDRESS`; algorithms `sha1/sha256`.
- **Dependencies:** SRv6-enabled kernel behavior and route encap features.
- **Integration role:** Complements `ip route encap seg6*` by setting shared SRv6 globals.
- **Risks:** Passphrase is used directly (not stretched); weak secrets are unsafe; dynamic tunsrc (`::`) may cost performance.

### `sources/base-system/iproute2/man/man8/ip-stats.8`
- **Purpose:** Manage/show grouped interface stats, including offload suites.
- **Important symbols/config:** `group/subgroup/suite`; `ip stats set dev DEV l3_stats on|off`; groups `link/offload/xstats/xstats_slave/afstats`.
- **Dependencies:** Driver support for HW stats suites.
- **Integration role:** Uniform stats query surface across standard and offloaded counters.
- **Risks:** “Enabled” does not guarantee “used on” (driver/object prerequisites); interpretation requires subgroup awareness.

### `sources/base-system/iproute2/man/man8/ip-tcp_metrics.8`
- **Purpose:** Inspect/flush per-destination TCP metrics cache.
- **Important symbols/config:** `show/flush` with address selector, `delete address ADDRESS`; fields like `rtt`, `cwnd`, `fo_cookie`.
- **Dependencies:** Kernel TCP metrics cache.
- **Integration role:** Debug/perf-tuning aid for TCP path memory.
- **Risks:** Cache is reused/evicted by kernel heuristics; flushing can perturb connection warm-start behavior.

### `sources/base-system/iproute2/man/man8/ip-token.8`
- **Purpose:** Manage IPv6 tokenized interface identifiers.
- **Important symbols/config:** `set TOKEN dev DEV`, `del`, `get`, `list`.
- **Dependencies:** SLAAC behavior with tokenized IID support.
- **Integration role:** Helps stable host-part addressing with changing prefixes.
- **Risks:** Draft-based concept reference; operational consistency depends on RA/SLAAC environment.

### `sources/base-system/iproute2/man/man8/ip-tunnel.8`
- **Purpose:** Configure classic IP tunnels (ipip/gre/sit/vti/ip6* variants).
- **Important symbols/config:** `mode`, `remote/local`, `ttl/hoplimit`, `tos/tclass`, keys/csum/seq, PMTU/DF knobs, PRL/6rd extras.
- **Dependencies:** Kernel tunnel drivers and encapsulation family support.
- **Integration role:** Legacy/low-level tunnel interface separate from newer `ip link type` tunnel flows.
- **Risks:** Explicit note that `seq` “doesn't work”; many options are mode/family-specific and easy to misapply.

### `sources/base-system/iproute2/man/man8/ip-vrf.8`
- **Purpose:** VRF helper for listing VRFs and running commands bound to VRF context.
- **Important symbols/config:** `show`, `exec`, `identify`, `pids`; capability requirements (`CAP_BPF`, `CAP_NET_ADMIN`, `CAP_DAC_OVERRIDE`).
- **Dependencies:** VRF devices, cgroup v2, libcap build behavior.
- **Integration role:** Operational bridge for VRF-unaware applications.
- **Risks:** Requires specific kernel/cgroup environment; capability handling nuances can affect security posture.

### `sources/base-system/iproute2/man/man8/ip-xfrm.8`
- **Purpose:** Full XFRM/IPsec state and policy management plus monitoring.
- **Important symbols/config:** `state`/`policy` grammars, `ALGO-LIST`, `MODE`, selectors, limits, marks, `if_id`, offload options, monitor object filters.
- **Dependencies:** Kernel XFRM subsystem, IPsec/Mobile IPv6 support, optional device offload.
- **Integration role:** Primary CLI for SAD/SPD lifecycle and observability.
- **Risks:** Extremely complex syntax; wrong selector/mark/direction can silently miss traffic or overmatch.

### `sources/base-system/iproute2/man/man8/ip.8`
- **Purpose:** Top-level command model for `ip`, objects, and global options.
- **Important symbols/config:** Object registry, option shortcuts (`-4/-6/-n/-j/-p/-br`), batch/force semantics, namespace switch option.
- **Dependencies:** All subcommand manpages and kernel netlink families.
- **Integration role:** Entry-point contract that ties all `ip-*` commands together.
- **Risks:** Ambiguous defaults/abbreviations can hide intent; batch mode error handling depends on `-force`.

### `sources/base-system/iproute2/man/man8/lnstat.8`
- **Purpose:** Periodic aggregation/delta display for `/proc/net/stat/*` counters.
- **Important symbols/config:** `-f` file, `-k` keys, interval/count/json/header controls.
- **Dependencies:** Kernel-exported proc stat files and per-CPU counters.
- **Integration role:** Generic network stat sampler replacing older `rtstat`.
- **Risks:** Some documented counters are deprecated/always zero on modern kernels; key lookup ambiguity if file not specified.

### `sources/base-system/iproute2/man/man8/netshaper.8`
- **Purpose:** Manage hardware rate-shaper objects on NIC scheduling trees.
- **Important symbols/config:** `set/show/delete`, `handle scope {netdev|queue|node}`, optional/required `id`, `bw-max` units.
- **Dependencies:** Driver/hardware support for shaping API.
- **Integration role:** New specialized control plane adjacent to `ip/tc` for HW shaping.
- **Risks:** Feature set is explicitly limited and evolving; scope/id rules differ and can cause command errors.

### `sources/base-system/iproute2/man/man8/nstat.8`
- **Purpose:** Alias shim.
- **Important symbols/config:** `.so man8/rtacct.8` include.
- **Dependencies:** `rtacct.8` content defines behavior.
- **Integration role:** Keeps `nstat` manpage path stable via indirection.
- **Risks:** Documentation maintenance split; readers must follow include.

### `sources/base-system/iproute2/man/man8/rdma-dev.8`
- **Purpose:** Manage RDMA devices (show/set/add/delete).
- **Important symbols/config:** Rename, netns move, adaptive-moderation, `type SMI` with parent device.
- **Dependencies:** RDMA subsystem and driver capabilities.
- **Integration role:** Device lifecycle surface under `rdma` CLI.
- **Risks:** Namespace moves and synthetic device creation depend on underlying HCA features/support.

### `sources/base-system/iproute2/man/man8/rdma-link.8`
- **Purpose:** Manage RDMA links/ports, including software transports (`rxe`, `siw`).
- **Important symbols/config:** `show`, `add NAME type TYPE netdev NETDEV`, `delete`.
- **Dependencies:** RDMA stack modules and bound netdevices.
- **Integration role:** Connects IP netdevices to RDMA link abstractions.
- **Risks:** Misbinding/deleting soft-RDMA links impacts dependent workloads.

### `sources/base-system/iproute2/man/man8/rdma-monitor.8`
- **Purpose:** Monitor RDMA netlink events.
- **Important symbols/config:** `rdma monitor`.
- **Dependencies:** RDMA netlink event support.
- **Integration role:** Observability for device register/unregister and netdev attach/detach.
- **Risks:** Event-only view; no persistence/replay mechanism documented here.

### `sources/base-system/iproute2/man/man8/rdma-resource.8`
- **Purpose:** Show RDMA resource tracking and configure FRMR pool tuning.
- **Important symbols/config:** `resource show`, `set frmr_pools dev DEV aging`, `pinned POOL_KEY VALUE`.
- **Dependencies:** Driver-exposed resource telemetry and FRMR pool implementation.
- **Integration role:** Capacity/diagnostic tooling for RDMA internals.
- **Risks:** Pool pinning/aging changes can affect memory pressure and registration latency.

### `sources/base-system/iproute2/man/man8/rdma-statistic.8`
- **Purpose:** Show and configure RDMA counters (default, object-specific, optional counters, auto-bind modes).
- **Important symbols/config:** `qp/mr` objects, `auto {type|pid}`, `bind/unbind`, `mode supported`, optional counter sets.
- **Dependencies:** Driver-specific counter capabilities.
- **Integration role:** Fine-grained performance/telemetry surface for RDMA operations.
- **Risks:** Auto modes and manual binds can produce confusing counter ownership if mixed.

### `sources/base-system/iproute2/man/man8/rdma-system.8`
- **Purpose:** Configure global RDMA subsystem modes.
- **Important symbols/config:** `set netns {exclusive|shared}`, `set privileged-qkey on|off`, `show`.
- **Dependencies:** RDMA core, network namespaces.
- **Integration role:** Cluster/node-wide policy gate for RDMA isolation and privileged behavior.
- **Risks:** Switching shared/exclusive can fail (`EBUSY`) and is risky during live RDMA traffic.

### `sources/base-system/iproute2/man/man8/rdma.8`
- **Purpose:** Top-level `rdma` CLI object/option contract.
- **Important symbols/config:** Objects (`dev/link/resource/system/statistic/monitor`), JSON/oneline/details/batch/force options.
- **Dependencies:** Corresponding `rdma-*` subcommands.
- **Integration role:** RDMA counterpart to `ip.8`.
- **Risks:** Batch error semantics similar to `ip`; object abbreviations can reduce clarity in scripts.

### `sources/base-system/iproute2/man/man8/routel.8`
- **Purpose:** “Pretty” route listing wrapper/script.
- **Important symbols/config:** Family selection and pass-through route options.
- **Dependencies:** Underlying `ip route` output/semantics.
- **Integration role:** Human-friendly view layer over route data.
- **Risks:** It is a formatting helper, not a distinct control API.

### `sources/base-system/iproute2/man/man8/rtacct.8`
- **Purpose:** Documents `nstat`/`rtacct` SNMP and interface-stat monitoring tools.
- **Important symbols/config:** Counter filtering, wildcard patterns, interval/daemon/json/reset behavior.
- **Dependencies:** Kernel SNMP counters/stat files.
- **Integration role:** Base manpage also reused by `nstat.8`.
- **Risks:** Incremental-history semantics (`-r/-s/-n`) can mislead if operators do not track state.

### `sources/base-system/iproute2/man/man8/rtmon.8`
- **Purpose:** Record rtnetlink changes to file for later replay/inspection.
- **Important symbols/config:** `file FILE [all|OBJECTS]`, family filters.
- **Dependencies:** Netlink stream and compatible replay via `ip monitor file`.
- **Integration role:** Historical logging companion to `ip monitor`.
- **Risks:** Capture starts with snapshot-at-start, not full prehistory unless launched early.

### `sources/base-system/iproute2/man/man8/rtstat.8`
- **Purpose:** Alias shim.
- **Important symbols/config:** `.so man8/lnstat.8`.
- **Dependencies:** `lnstat.8` defines effective documentation.
- **Integration role:** Backward-compatible entrypoint.
- **Risks:** Same as other `.so` aliases: indirection can hide authoritative location.

### `sources/base-system/iproute2/man/man8/ss.8`
- **Purpose:** High-detail socket inspection and filtering tool (TCP/UDP/UNIX/netlink/vsock/xdp/etc.).
- **Important symbols/config:** Extensive flags for state, timers, memory, processes, security context, namespace, BPF, kill, summary, rich filter grammar.
- **Dependencies:** Kernel socket diagnostics per protocol family; optional SELinux/cgroup/BPF visibility.
- **Integration role:** Primary runtime socket forensics tool complementing `ip`.
- **Risks:** Powerful filters and `--kill` can be destructive if mis-scoped; mixed-family filter rules can produce unexpected matches.



