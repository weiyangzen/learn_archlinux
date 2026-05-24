# Research: sources/base-system/iproute2/man/man8/tipc-nametable.8

Source group: `group-003349-df46fb299429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/man/man8/tc-skbmod.8`
- **Purpose:** Documents `tc action skbmod`, a higher-level packet edit action for common Ethernet/IP header edits versus low-level `pedit`.
- **Important symbols/config:** Modes are `set`, `swap`, `ecn`; `set` supports `dmac`, `smac`, `etype`; `swap mac`; control flow keywords (`pipe`, `reclassify`, `drop/shot`, `continue`, `pass`); optional `index`.
- **Dependencies:** Used inside `tc filter` action chains; closely related to `tc-pedit(8)` and selectors like `tc-u32(8)`.
- **Integration role:** Simplifies L2/L3 mutation in policy pipelines, typically combined with classifiers and other actions.
- **Risks:** `set|swap` are Ethernet-only, `ecn` is IP-only; combining more than one mode in one command is explicitly undefined; wrong control action can alter classifier traversal unexpectedly.
- **Study notes:** Treat as “semantic pedit” for common fields; when multiple edits are needed across modes, chain multiple actions with `pipe`.

## FILE: `sources/base-system/iproute2/man/man8/tc-skbprio.8`
- **Purpose:** Defines `skbprio` qdisc for priority-aware drop behavior under congestion/DoS.
- **Important symbols/config:** `limit` (global queue cap, default 64 packets); priorities are `skb->priority` clamped to 0..63.
- **Dependencies:** Commonly paired with `tc-skbedit(8)` to map DS field into `skb->priority`.
- **Integration role:** Enforces a single global queue limit across all priorities while preserving per-priority servicing semantics.
- **Risks:** Mis-prioritization policy can starve low-priority traffic; incorrect `skb->priority` assignment undermines intended fairness/protection.
- **Study notes:** Algorithm is 64 FIFO lists: enqueue at list tail, dequeue from highest non-empty head, and on overflow evict from lowest-priority tail when ingress packet is higher priority.

## FILE: `sources/base-system/iproute2/man/man8/tc-stab.8`
- **Purpose:** Describes size table (`stab`) adjustments used by schedulers for accounting/shaping calculations.
- **Important symbols/config:** `mtu`, `tsize`, `mpu`, `overhead`, `linklayer {ethernet|atm|adsl}`; table slot derivation and overflow safeguards.
- **Dependencies:** Applied at qdisc enqueue time and shared across qdisc hierarchy state; referenced by shapers needing accurate L1/L2 size models.
- **Integration role:** Corrects packet “effective size” for media overhead (especially ATM/ADSL), improving shaping realism.
- **Risks:** Last qdisc in chain with `stab` overrides prior adjusted lengths (“wins”), which can invalidate parent scheduler assumptions; offload features (`tso/gso`) can distort shaping behavior.
- **Study notes:** For ATM, cell rounding dominates; for Ethernet, `mpu`/`overhead` matter most. Usually safest on root qdisc unless deliberately overriding downstream.

## FILE: `sources/base-system/iproute2/man/man8/tc-taprio.8`
- **Purpose:** Documents time-aware priority scheduling (`taprio`) aligned with IEEE 802.1Q gate control concepts.
- **Important symbols/config:** `num_tc`, `map`, `queues`, `base-time`, repeated `sched-entry <cmd> <gatemask> <interval>`, optional `max-sdu`, `fp`, `flags`, `txtime-delay`, `clockid`.
- **Dependencies:** Queue mapping model mirrors `mqprio`; txtime-assist mode depends on `etf(8)`; full-offload depends on NIC/PTP hardware clock.
- **Integration role:** Core TSN-style egress scheduling primitive for deterministic traffic windows.
- **Risks:** Time base mistakes (`base-time`, clock domain mismatch) break schedule intent; `flags 0x1` and `0x2` are mutually exclusive; queue mapping overlap is invalid.
- **Study notes:** `cycle-time` is implicit sum of intervals; past `base-time` is advanced to next valid cycle boundary.

## FILE: `sources/base-system/iproute2/man/man8/tc-tbf.8`
- **Purpose:** Defines Token Bucket Filter (`tbf`) shaping qdisc for precise rate limiting.
- **Important symbols/config:** `rate`, `burst`/`buffer`/`maxburst`, `limit` or `latency` (mutually exclusive), optional `mpu`, optional `peakrate` with `mtu`/`minburst`.
- **Dependencies:** Can host inner qdisc (otherwise behaves as bfifo queue); relies on kernel timer granularity (`HZ`/jiffy).
- **Integration role:** Fundamental egress shaper in classful/classless setups.
- **Risks:** Too-small `burst` causes drops and under-rate behavior; perfect peak shaping is timer-limited (historically near ~1 mbit/s idealized case); inner qdisc can change limit/latency implications.
- **Study notes:** Start sizing with `burst >= rate/HZ` and then tune latency/limit per queueing tolerance.

## FILE: `sources/base-system/iproute2/man/man8/tc-tunnel_key.8`
- **Purpose:** Describes action to set/unset tunnel metadata consumed by tunnel devices.
- **Important symbols/config:** `set` requires `src_ip`, `dst_ip`; optional `id`, `dst_port`, `tos`, `ttl`, `geneve_opts`, `vxlan_opts`, `erspan_opts`, `[no]csum`, `nofrag`; `unset` clears metadata.
- **Dependencies:** Intended with `mirred redirect` to shared tunnel devices that perform encapsulation/decapsulation.
- **Integration role:** Metadata bridge between `tc` classification/actions and tunnel endpoint behavior.
- **Risks:** IPv6 `nocsum` reduces corruption protection and requires peer support (e.g., VXLAN `udp6zerocsumrx`); wrong metadata can misroute or break decap chains.
- **Study notes:** `unset` is often optional because metadata is released at processing end, but useful in tunnel-to-tunnel forwarding pipelines.

## FILE: `sources/base-system/iproute2/man/man8/tc-u32.8`
- **Purpose:** Documents the generic `u32` classifier for arbitrary bit/field matching.
- **Important symbols/config:** Handles, `match` selectors (`u32/u16/u8`, `ip/ip6`, `tcp/udp`, `icmp`, `mark`, `ether`), `offset`, `hashkey`, `divisor`, `link`, `ht`, `sample`, `classid`, `skip_sw`, `skip_hw`.
- **Dependencies:** Works within classful qdisc filter chains and can invoke actions/classification; hash-table mode depends on `divisor`/bucket logic.
- **Integration role:** Low-level “escape hatch” classifier when higher-level classifiers are insufficient.
- **Risks:** Offset/header assumptions are easy to misuse (IPv4 options, IPv6 extension headers, non-Ethernet L2); hash-table setup complexity can cause silent misclassification.
- **Study notes:** Use higher-level selector aliases whenever possible; reserve raw offsets and hash hierarchies for scale/perf-sensitive rule sets.

## FILE: `sources/base-system/iproute2/man/man8/tc-vlan.8`
- **Purpose:** Documents VLAN and Ethernet header manipulation action in `tc`.
- **Important symbols/config:** Modes `pop`, `push`, `modify`, `pop_eth`, `push_eth`; fields `id`, `protocol` (`802.1Q`/`802.1ad`), `priority`, `dst_mac`, `src_mac`; control flow (`reclassify`, `pipe`, `drop`, `continue`, `pass`, `goto chain` in synopsis).
- **Dependencies:** Used in action chains under classifiers (`u32`, etc.); cross-ref to `tc-mpls(8)` for header push/pop interplay examples.
- **Integration role:** Implements L2 tag/header transforms in ingress/egress policy pipelines.
- **Risks:** `pop_eth` requires VLANs removed first; `push_eth` requires no existing MAC header; misuse can produce invalid frame structure.
- **Study notes:** Prefer explicit reclassification after `pop` when subsequent filters depend on decapsulated protocol view.

## FILE: `sources/base-system/iproute2/man/man8/tc.8`
- **Purpose:** Top-level manual for Linux traffic control objects, command model, and units.
- **Important symbols/config:** Objects `qdisc`, `class`, `filter`, `chain`, `monitor`; common options (`-n`, `-j`, `-s`, `-d`, `-g`, etc.); IDs (`major:minor`) and `root` semantics; command verbs (`add/change/replace/delete/get/show/link`).
- **Dependencies:** Hub page linking all qdisc/filter/action manpages.
- **Integration role:** Canonical entry point for understanding composition of shaping, scheduling, policing, dropping.
- **Risks:** ID/parent confusion and classful vs classless misunderstandings are frequent sources of misconfiguration.
- **Study notes:** Read this first, then specialized manpages; keep unit parsing rules in mind (rate/time/size/value formats).

## FILE: `sources/base-system/iproute2/man/man8/tipc-bearer.8`
- **Purpose:** Manages TIPC bearers across media (`eth`, `ib`, `udp`).
- **Important symbols/config:** `enable/disable/add/set/get/list`; bearer identity via `device` (eth/ib) or `name+localip` (udp); properties `domain`, `priority`, `tolerance`, `window`; UDP `localport/remoteip/remoteport`.
- **Dependencies:** Part of `tipc` command family; semantics tied to link behavior (`tipc-link`).
- **Integration role:** Defines transport substrates over which TIPC links are established.
- **Risks:** UDP mode semantics differ (multicast vs point-to-point vs replicast); adding remote IPs changes dissemination behavior.
- **Study notes:** Replicast auto-learns peer `remoteip` from discovery; a multicast bearer cannot accept explicit `remoteip`.

## FILE: `sources/base-system/iproute2/man/man8/tipc-link.8`
- **Purpose:** Shows/modifies TIPC link properties, statistics, and monitor settings.
- **Important symbols/config:** `set/get/list`, `statistics show/reset`, `monitor set/get/summary/list`; properties `priority`, `tolerance`, `window`; broadcast mode `BROADCAST|REPLICAST|AUTOSELECT [ratio]`.
- **Dependencies:** Operates on links created via bearers/media; JSON output options align with top-level `tipc`.
- **Integration role:** Runtime control/observability for link health, congestion, and neighbor supervision.
- **Risks:** Priority and broadcast-mode misconfiguration can degrade failover or multicast efficiency; monitor threshold affects cluster supervision behavior.
- **Study notes:** ACTIVE/STANDBY link state logic is priority-driven; monitoring algorithm switches between full-mesh and overlapping-ring.

## FILE: `sources/base-system/iproute2/man/man8/tipc-media.8`
- **Purpose:** Sets/gets/list default media-level parameters used by future bearers.
- **Important symbols/config:** `priority`, `tolerance`, `window` on `media`.
- **Dependencies:** Defaults propagate to subsequently enabled bearers, then links.
- **Integration role:** Global policy layer above per-bearer tuning.
- **Risks:** Assuming retroactive effect is unsafe; these are defaults for future bearer activation.
- **Study notes:** Use media defaults for baseline policy, then override on specific bearers when needed.

## FILE: `sources/base-system/iproute2/man/man8/tipc-nametable.8`
- **Purpose:** Displays TIPC publication/binding table.
- **Important symbols/config:** Fields include `Type`, `Lower`, `Upper`, `Port Identity`, `Publication`, `Scope`.
- **Dependencies:** Read-only inspection utility in TIPC suite; JSON/pretty options.
- **Integration role:** Primary introspection for service name publications and visibility domains.
- **Risks:** Misreading `[lower, upper]` ranges or scope semantics can cause service-discovery confusion.
- **Study notes:** Scope (`node|cluster|zone`) determines who can resolve/bind to advertised name ranges.

## FILE: `sources/base-system/iproute2/man/man8/tipc-node.8`
- **Purpose:** Sets/gets local TIPC node address and network ID; lists peer nodes.
- **Important symbols/config:** `address x.y.z`, `netid`.
- **Dependencies:** Core cluster identity used by all bearer/link/socket operations.
- **Integration role:** Foundational node-level config for joining and partitioning TIPC clusters.
- **Risks:** Incorrect `address` or `netid` isolates node or merges unintended clusters.
- **Study notes:** `netid` is a cluster partitioning knob on shared media.

## FILE: `sources/base-system/iproute2/man/man8/tipc-peer.8`
- **Purpose:** Provides peer maintenance command (`remove address`) for offline peers.
- **Important symbols/config:** `tipc peer remove address ADDRESS`.
- **Dependencies:** Works on local peer data structures maintained by TIPC.
- **Integration role:** Cleanup/repair tool for stale peer state.
- **Risks:** Removing wrong peer entry can disrupt expected reconnection behavior until rediscovery.
- **Study notes:** Intended for offline peer cleanup, not active link management.

## FILE: `sources/base-system/iproute2/man/man8/tipc-socket.8`
- **Purpose:** Lists TIPC socket/port information and state.
- **Important symbols/config:** `tipc socket list`; describes bound and connected states.
- **Dependencies:** Reflects data from TIPC socket layer and naming/connection semantics.
- **Integration role:** Endpoint-level observability to correlate app behavior with cluster transport state.
- **Risks:** Minimal command surface; interpretation risk is mostly around understanding “connected via logical name” output.
- **Study notes:** Connected state may display both peer identity and the logical name used to connect.

## FILE: `sources/base-system/iproute2/man/man8/tipc.8`
- **Purpose:** Top-level CLI manual for TIPC management.
- **Important symbols/config:** Commands `bearer|link|media|nametable|node|socket`; global options `-h`, `-j`, `-p`.
- **Dependencies:** Dispatches to command-specific manpages.
- **Integration role:** Entry point and command taxonomy for all TIPC administration tasks.
- **Risks:** Command list in this page omits `peer` from `COMMAND` synopsis while `SEE ALSO` includes `tipc-peer(8)`; users can miss that subcommand depending on version/docs.
- **Study notes:** Use this page for navigation; use subcommand pages for actual argument grammar and behavior.

## FILE: `sources/base-system/iproute2/man/man8/vdpa-dev.8`
- **Purpose:** Manages vDPA devices (create/delete/show/config/stats/set).
- **Important symbols/config:** `dev show`, `dev add name ... mgmtdev ... [device_features] [mac] [mtu] [max_vqp]`, `dev del`, `dev config show`, `dev vstats show DEV qidx`, `dev set name ... mac ...`.
- **Dependencies:** Requires a vDPA management device (`vdpa-mgmtdev`); feature bits map to kernel virtio headers.
- **Integration role:** Lifecycle and runtime configuration surface for vDPA instances consumed by virtualization/network stacks.
- **Risks:** Feature-bit mismatch with driver/hardware can create nonfunctional devices; network-specific params (`mac`, `mtu`) only apply to net-type devices.
- **Study notes:** `max_vqp` appears in synopsis/examples as scalability control for virtqueue pairs.

## FILE: `sources/base-system/iproute2/man/man8/vdpa-mgmtdev.8`
- **Purpose:** Lists attributes of available vDPA management devices.
- **Important symbols/config:** `vdpa mgmtdev show [MGMTDEV]`.
- **Dependencies:** Companion to `vdpa dev add`, which consumes management device names.
- **Integration role:** Discovery step before provisioning vDPA devices.
- **Risks:** Misidentifying management device leads to failed or mis-targeted `dev add`.
- **Study notes:** Keep as inventory/selection command in automation before create/delete flows.

## FILE: `sources/base-system/iproute2/man/man8/vdpa.8`
- **Purpose:** Top-level vDPA CLI manual.
- **Important symbols/config:** Objects `dev` and `mgmtdev`; global output/version flags `-V`, `-j`, `-p`; default command behavior usually `show`.
- **Dependencies:** Parent command for `vdpa-dev(8)` and `vdpa-mgmtdev(8)`.
- **Integration role:** Primary entry point for vDPA administration in iproute2.
- **Risks:** Assuming object supports full CRUD without checking object-specific subcommands can cause operator errors.
- **Study notes:** Treat as navigation/root grammar page; rely on object manpages for exact arguments and optional fields.

