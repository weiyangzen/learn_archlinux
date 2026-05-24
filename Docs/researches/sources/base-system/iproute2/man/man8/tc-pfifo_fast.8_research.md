# Research: sources/base-system/iproute2/man/man8/tc-pfifo_fast.8

Source group: `group-003348-25c1a6340c37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `tc-actions.8`
- **Purpose:** Defines the shared `tc actions` object lifecycle (`add/change/replace/get/delete/list/flush`) independent of any specific classifier.
- **Important symbols/config:** `action ACTNAME`, `index`, `cookie` (128-bit opaque), `hw_stats {immediate|delayed|disabled}`, `CONTROL` (`pipe/drop/reclassify/continue/pass`), `skip_sw/skip_hw`, `since MSTIME`.
- **Dependencies:** Core `tc(8)` plus action-specific manpages (`tc-bpf`, `tc-mirred`, `tc-police`, etc.).
- **Integration role:** Common action table model used by all action modules; enables reuse of actions across filters.
- **Risks:** Wrong `CONTROL` alters pipeline semantics; `skip_sw`/`skip_hw` can fail installs; misunderstanding `index` uniqueness scope (per action type).
- **Study notes:** This page is the semantic baseline for action chaining and offload behavior.

### `tc-basic.8`
- **Purpose:** Documents the `basic` classifier using the extended match subsystem.
- **Important symbols/config:** `match EMATCH_TREE`, optional `action ACTION_SPEC`, optional `classid`.
- **Dependencies:** `tc-ematch(8)` for expression syntax.
- **Integration role:** Generic entry point when matching logic is expressed via ematch modules.
- **Risks:** Complex ematch trees become hard to reason about; mis-specified class/action can silently misroute traffic.
- **Study notes:** Minimal wrapper around ematch; most complexity lives in `tc-ematch.8`.

### `tc-bfifo.8`
- **Purpose:** Describes `pfifo` (packet-limited FIFO) and `bfifo` (byte-limited FIFO).
- **Important symbols/config:** `limit` (packets for `pfifo`, bytes for `bfifo`), tail-drop behavior.
- **Dependencies:** Interface `txqueuelen` and MTU defaults via `ip(8)`.
- **Integration role:** Baseline non-shaping qdisc; default child under many classful qdiscs.
- **Risks:** Pure FIFO can induce bufferbloat if limits are large; no fairness/AQM.
- **Study notes:** Useful as simple queue with stats when default implicit queue behavior is insufficient.

### `tc-bpf.8`
- **Purpose:** Covers eBPF/cBPF classifiers and actions in `tc`.
- **Important symbols/config:** eBPF `object-file`, `section`, `export`; `direct-action`; offload flags `skip_hw/skip_sw`; cBPF `bytecode`/`bytecode-file`; return-code semantics.
- **Dependencies:** Kernel BPF support (`bpf(2)`), `cls_bpf`/`act_bpf`, LLVM/clang tooling, optional userspace BPF agent.
- **Integration role:** Programmable high-performance match/action layer for ingress/egress pipelines.
- **Risks:** Verifier rejects, license/helper constraints, offload incompatibility, difficult debugging if JIT/verifier logs ignored.
- **Study notes:** Key for advanced tc deployments; map sharing and `tc exec` fd handoff are major operational patterns.

### `tc-cake.8`
- **Purpose:** Documents CAKE/cake_mq shaping + AQM + fairness qdisc.
- **Important symbols/config:** `bandwidth`, RTT presets, diffserv presets, flow isolation modes, NAT lookup toggle, `wash`, overhead keywords (`atm/ptm/ethernet/...`), `ack-filter`, `split-gso`, `memlimit`, `fwmark`, ingress/egress mode.
- **Dependencies:** Diffserv semantics, classifier/actions for overrides, hardware multiqueue for `cake_mq`.
- **Integration role:** End-user “all-in-one” smart shaper for low-latency Internet links.
- **Risks:** Wrong overhead/RTT causes under/over-shaping; `cake_mq` loses strict global fairness across queues.
- **Study notes:** Most deployments need only `bandwidth` + correct overhead profile; defaults are intentionally opinionated.

### `tc-cbs.8`
- **Purpose:** Credit-Based Shaper qdisc for TSN traffic classes.
- **Important symbols/config:** `idleslope`, `sendslope`, `hicredit`, `locredit`, optional `offload`.
- **Dependencies:** IEEE 802.1Q equations; typically under `mqprio`.
- **Integration role:** Deterministic rate/latency shaping per traffic class in TSN stacks.
- **Risks:** Incorrect slope/credit calculations directly break latency and guaranteed bandwidth.
- **Study notes:** Parameter derivation must include full L2/L1 frame overhead.

### `tc-cgroup.8`
- **Purpose:** Classifies locally generated packets using `net_cls` cgroup classid.
- **Important symbols/config:** `cgroup` filter, optional `match EMATCH_TREE`, optional `action`.
- **Dependencies:** `cls_cgroup` module, cgroup net_cls filesystem setup.
- **Integration role:** Bridges process/cgroup identity into tc classification.
- **Risks:** Applies only to locally-originated traffic; cgroup/net_cls misconfiguration yields no effect.
- **Study notes:** Useful when policy is app/process-centric rather than packet-header-centric.

### `tc-choke.8`
- **Purpose:** CHOKe AQM/scheduler to penalize unresponsive flows.
- **Important symbols/config:** RED-like params (`limit/min/max/avpkt/burst/probability`, optional `ecn`, `bandwidth`).
- **Dependencies:** RED parameter model and marking logic.
- **Integration role:** Alternative AQM with built-in anti-monopolization behavior.
- **Risks:** Poor parameter tuning harms throughput/latency; largely superseded by newer AQMs in many deployments.
- **Study notes:** Conceptually RED + random in-queue flow competition.

### `tc-codel.8`
- **Purpose:** Controlled Delay AQM (`codel`) for queueing latency control.
- **Important symbols/config:** `limit`, `target`, `interval`, `ecn/noecn`, `ce_threshold`.
- **Dependencies:** None beyond `tc`; ECN-capable endpoints benefit most.
- **Integration role:** Standalone low-latency AQM and building block for FQ-CoDel/CAKE ideas.
- **Risks:** Aggressive `target/interval` mismatch vs path RTT can reduce throughput.
- **Study notes:** “No-knobs” design; defaults are usually sane.

### `tc-connmark.8`
- **Purpose:** Action to restore conntrack mark into packet fwmark.
- **Important symbols/config:** `zone`, `CONTROL`, `index`.
- **Dependencies:** Netfilter conntrack state.
- **Integration role:** Reuses conntrack metadata inside tc classification/action chains.
- **Risks:** Wrong zone -> lookup misses; CONTROL misuse changes chain behavior.
- **Study notes:** Functional overlap with `ctinfo cpmark` mode.

### `tc-csum.8`
- **Purpose:** Recompute checksums after packet edits.
- **Important symbols/config:** targets like `ip4h`, `tcp`, `udp`, `icmp`, etc.; syntactic sugar tokens (`and/or/+`) ignored internally.
- **Dependencies:** Commonly paired with `pedit`.
- **Integration role:** Correctness repair stage after header mutation.
- **Risks:** Forgetting `csum` after edits causes downstream drops due to invalid checksums.
- **Study notes:** Essential in NAT/mangle pipelines that alter L3/L4 fields.

### `tc-ct.8`
- **Purpose:** tc conntrack action for tracking, commit, mark/label, NAT restore/config, and state clear.
- **Important symbols/config:** `commit`, `force`, `zone`, `mark`, `label`, `nat {src|dst ...}`, `clear`.
- **Dependencies:** Netfilter conntrack/NAT, often `flower` + `mirred` chains.
- **Integration role:** Stateful firewall/NAT logic embedded in tc datapath.
- **Risks:** Chain/state logic errors can bypass or break policy; zone mismatch fragments state.
- **Study notes:** Enables OVS-like tc pipelines with explicit ct_state matching.

### `tc-ctinfo.8`
- **Purpose:** Pulls conntrack mark bits into DSCP and/or packet mark.
- **Important symbols/config:** `dscp MASK [STATEMASK]`, `cpmark [MASK]`, `zone`, `CONTROL`, `index`.
- **Dependencies:** Conntrack marks and optional CAKE/other DSCP-aware qdiscs.
- **Integration role:** Restores classification metadata across domains that bleach/rewrite DSCP.
- **Risks:** Overlapping DSCP mask/statemask or wrong bit layout yields incorrect restoration.
- **Study notes:** Good ingress companion with IFB + CAKE.

### `tc-drr.8`
- **Purpose:** Classful Deficit Round Robin scheduler.
- **Important symbols/config:** root qdisc `drr [quantum]`; per-class child qdiscs/filters required.
- **Dependencies:** Requires explicit classes and classification filters.
- **Integration role:** Fair scheduler core, often nested under shaping qdiscs.
- **Risks:** No default class means unclassified packets drop; non-work-conserving children can stall active list fairness.
- **Study notes:** Scheduler only, not shaper.

### `tc-dualpi2.8`
- **Purpose:** DualQ PI2 AQM supporting L4S + Classic traffic coupling.
- **Important symbols/config:** `limit/memlimit`, `coupling_factor`, `step_thresh`, overload mode (`drop_on_overload|overflow`), `l4s_ect|any_ect`, `classic_protection`, RTT helpers (`max_rtt/typical_rtt`), PI params (`target/tupdate/alpha/beta`), `split_gso`.
- **Dependencies:** ECN/L4S semantics (RFC9332), endpoint CC behavior (Prague/Cubic/Reno/DCTCP).
- **Integration role:** Advanced low-latency mixed-traffic AQM for modern ECN deployments.
- **Risks:** Manual PI tuning is fragile; using `any_ect` outside intended environments can misclassify legacy ECN traffic.
- **Study notes:** Prefer RTT helper parameters over hand-tuning alpha/beta.

### `tc-ematch.8`
- **Purpose:** Defines extended match expression language for `basic/cgroup/flow`.
- **Important symbols/config:** Boolean expression grammar over modules (`cmp/meta/nbyte/u32/ipset/ipt/canid`).
- **Dependencies:** Shell escaping, module-specific backends (`ipset`, xtables).
- **Integration role:** Shared matching DSL for classifiers that delegate match logic.
- **Risks:** Quoting/escaping errors are common; semantic complexity makes policies hard to audit.
- **Study notes:** `meta(list)` discovery is useful for available metadata keys.

### `tc-etf.8`
- **Purpose:** Earliest TxTime First qdisc for time-based transmission scheduling (TSN).
- **Important symbols/config:** `clockid`, `delta`, `deadline_mode`, `offload`, `skip_sock_check`.
- **Dependencies:** `SO_TXTIME`/`SCM_TXTIME`, suitable NIC support for launch-time offload, usually under `mqprio`.
- **Integration role:** Time-aware dequeue gate between software queue and NIC.
- **Risks:** Clock mismatch or stale txtime causes packet drops; offload expectations may not match hardware capability.
- **Study notes:** `delta` is a scheduler-latency compensation knob.

### `tc-ets.8`
- **Purpose:** Enhanced Transmission Selection qdisc combining strict-priority and DRR bands.
- **Important symbols/config:** `bands`, `strict`, `quanta`, `priomap`; per-band class quantum updates via `tc class`.
- **Dependencies:** Priority setting (`skb->priority`), filters, child qdiscs.
- **Integration role:** Software realization of 802.1Qaz-style transmission selection.
- **Risks:** Strict bands can starve sharing bands; non-work-conserving children under sharing bands harm scheduler behavior.
- **Study notes:** Useful hybrid when PRIO-only or DRR-only is insufficient.

### `tc-flow.8`
- **Purpose:** Hash/map classifier for deterministic or hashed key-to-class mapping.
- **Important symbols/config:** `map key ... [ops]`, `hash keys ... [perturb]`, `divisor`, `baseclass`, optional ematch/action.
- **Dependencies:** Key sources include packet headers, conntrack fields, socket uid/gid, routing realm, rxhash.
- **Integration role:** Generalized SFQ-style hashing and direct class mapping primitive.
- **Risks:** Key choice plus NAT interaction can cause unfairness unless conntrack-aware keys used.
- **Study notes:** `baseclass` and bitwise ops make compact class ID derivation possible.

### `tc-flower.8`
- **Purpose:** Rich multi-protocol flow classifier with optional hardware offload.
- **Important symbols/config:** Extensive `MATCH_LIST` (L2/L3/L4, VLAN/QinQ, MPLS, tunnels, CT state/mark/label, ARP, flags, CFM, etc.), `skip_sw/skip_hw`, `verbose`, `classid`, `action`, `hw_tc`.
- **Dependencies:** Protocol-specific parsing, CT integration, driver offload capabilities.
- **Integration role:** Primary modern classifier for tc pipelines and NIC offload.
- **Risks:** Field dependencies (e.g., `dst_port` requires `ip_proto`) and mask constraints can cause unexpected failures/matches.
- **Study notes:** Often paired with `ct`, `pedit`, `mirred`, policing, and hw steering.

### `tc-fq.8`
- **Purpose:** Fair Queue scheduler with per-flow pacing for mostly local traffic.
- **Important symbols/config:** `limit`, `flow_limit`, `quantum`, `initial_quantum`, `maxrate`, `buckets`, `orphan_mask`, `[no]pacing`, `ce_threshold`.
- **Dependencies:** Socket pacing (`SO_MAX_PACING_RATE`), TCP EDT behavior.
- **Integration role:** Host egress pacing/fairness qdisc.
- **Risks:** Router/transit workloads with many orphan packets may need careful `orphan_mask`; disabling pacing changes behavior significantly.
- **Study notes:** Distinct from `fq_codel`: FQ emphasizes pacing, not AQM latency control.

### `tc-fq_codel.8`
- **Purpose:** Combines stochastic flow queuing with per-flow CoDel AQM.
- **Important symbols/config:** `limit`, `memory_limit`, `flows`, `target`, `interval`, `quantum`, `ecn/noecn` (ECN default on), `ce_threshold`, `ce_threshold_selector`, `drop_batch`.
- **Dependencies:** CoDel semantics + hashing classifier.
- **Integration role:** Widely used default-like qdisc for low latency + fairness.
- **Risks:** Too-small `flows` increases collisions; memory/packet limits may trigger drop behavior that looks like random loss.
- **Study notes:** Practical middle ground between plain FQ and more opinionated CAKE.

### `tc-fq_pie.8`
- **Purpose:** Flow-queueing plus PIE AQM per bucket.
- **Important symbols/config:** `limit`, `flows`, `target`, `tupdate`, `alpha/beta`, `quantum`, `memory_limit`, `ecn_prob`, `[no]ecn`, `[no]bytemode`, `[no_]dq_rate_estimator`.
- **Dependencies:** PIE control loop and flow hashing.
- **Integration role:** Alternative to FQ-CoDel with PIE dynamics.
- **Risks:** Poor alpha/beta/tupdate tuning can destabilize drop probability behavior.
- **Study notes:** Scheduler side dominates complexity; PIE per-flow interaction is straightforward.

### `tc-fw.8`
- **Purpose:** Classifier matching packet `fwmark` (typically from iptables/nftables).
- **Important symbols/config:** `handle[/mask] fw`, optional `classid`, optional `action`.
- **Dependencies:** Prior mark-setting (MARK/CONNMARK or `skbedit mark`).
- **Integration role:** Lightweight bridge between firewall marking and tc QoS path.
- **Risks:** Bitmask design mistakes cause unintended matches.
- **Study notes:** Good for splitting classification responsibilities (firewall decides, tc enforces).

### `tc-gact.8`
- **Purpose:** Generic simple action for pipeline control, including probabilistic behavior.
- **Important symbols/config:** `CONTROL` (`drop/pass/pipe/reclassify/continue/goto chain/jump`), optional `random {netrand|determ} CONTROL VAL`, optional `index`.
- **Dependencies:** General action framework semantics from `tc-actions`.
- **Integration role:** Utility action for flow-control decisions and test logic.
- **Risks:** `jump`/`goto` misuse can create hard-to-read action flows.
- **Study notes:** Useful as a minimal policy action without packet mutation.

### `tc-gate.8`
- **Purpose:** Stream gate action for time-slot based pass/drop control.
- **Important symbols/config:** `base-time`, optional `clockid`, repeated `sched-entry <open|close> <interval> [priority max_octets]`.
- **Dependencies:** Time reference; offload mode constraints.
- **Integration role:** TSN-style cyclic gate control at action level.
- **Risks:** Incorrect cycle/base-time alignment causes unexpected blocking or leakage.
- **Study notes:** Close-state entries ignore priority/octets (all drop).

### `tc-hfsc.8`
- **Purpose:** Hierarchical Fair Service Curve classful scheduler.
- **Important symbols/config:** qdisc `default`; class curves `rt`, `ls`, `sc`, optional `ul`; service curve forms (`m1/d/m2` or `umax/dmax/rate`).
- **Dependencies:** HFSC theory (`tc-hfsc(7)`).
- **Integration role:** Advanced hierarchy where latency and bandwidth guarantees are modeled via curves.
- **Risks:** Mis-specified curves can violate expected guarantees; steep learning curve.
- **Study notes:** Powerful but configuration is mathematically dense.

### `tc-htb.8`
- **Purpose:** Hierarchy Token Bucket classful shaper.
- **Important symbols/config:** qdisc `default`, `r2q`, `offload`; class `rate`, `ceil`, `burst`, `cburst`, `prio`, `quantum`.
- **Dependencies:** Token bucket mechanics; filters/class hierarchy.
- **Integration role:** Canonical Linux hierarchical shaping/qos tree.
- **Risks:** Burst/quantum mis-sizing leads to jitter or underutilization; unclassified traffic behavior depends on `default`.
- **Study notes:** Most common foundation for classful traffic shaping.

### `tc-ife.8`
- **Purpose:** Encodes/decodes metadata in packets between sender/receiver.
- **Important symbols/config:** `encode|decode`, `allow|use` for attrs (`mark/prio/tcindex`), optional `src/dst` MAC, `type` ethertype, `CONTROL`, `index`.
- **Dependencies:** Matching ethertype and coordinated config on both ends.
- **Integration role:** Metadata transport across hops for downstream tc policy.
- **Risks:** Type mismatch or missing decode path breaks metadata recovery.
- **Study notes:** Niche but useful when out-of-band metadata propagation is required.

### `tc-matchall.8`
- **Purpose:** Classifier that matches every packet.
- **Important symbols/config:** optional `skip_sw/skip_hw`, `action`, `classid`.
- **Dependencies:** Often paired with `clsact` and actions (`mirred`, `sample`, etc.).
- **Integration role:** Catch-all hook for global policy, mirror, sampling, policing.
- **Risks:** Broad scope can create accidental high-cost processing on all traffic.
- **Study notes:** Simplest way to attach a single action to all ingress/egress packets.

### `tc-mirred.8`
- **Purpose:** Mirror or redirect packets to interface or tc block.
- **Important symbols/config:** `ingress|egress` + `mirror|redirect` + target `dev` or `blockid`, optional `index`.
- **Dependencies:** Target interface/block presence; action nesting limits.
- **Integration role:** Core steering primitive (SPAN, IFB redirection, service chaining).
- **Risks:** Redirect loops, IFB-to-IFB caveat, and nesting depth limit (4).
- **Study notes:** Central action in ingress shaping via IFB and observability pipelines.

### `tc-mpls.8`
- **Purpose:** MPLS push/pop/modify/dec_ttl action.
- **Important symbols/config:** modes `pop`, `push`, `mac_push`, `modify`, `dec_ttl`; fields `label`, `protocol`, `tc`, `ttl`, `bos`; `CONTROL`.
- **Dependencies:** MPLS-aware packet paths and often `flower` + `mirred`/`vlan`.
- **Integration role:** MPLS encapsulation/decapsulation in tc action chain.
- **Risks:** Wrong next-header protocol/bos/ttl handling breaks forwarding semantics.
- **Study notes:** `mac_push` handles Ethernet-over-MPLS style encapsulation workflows.

### `tc-mqprio.8`
- **Purpose:** Maps priorities to traffic classes/queue ranges, optionally offloaded.
- **Important symbols/config:** `num_tc`, `map`, `queues count@offset`, `hw`, `mode {dcb|channel}`, `shaper {dcb|bw_rlimit}`, `min_rate/max_rate`, `fp` (express/preemptible).
- **Dependencies:** NIC driver QoS/offload support, packet priority assignment methods.
- **Integration role:** Hardware queue steering/QoS foundation for TSN and multiqueue shaping stacks.
- **Risks:** Unsupported offload settings fail; inconsistent map/queues/fp constraints rejected.
- **Study notes:** Common parent for ETF/CBS deployments.

### `tc-nat.8`
- **Purpose:** Stateless IPv4 NAT action (SNAT/DNAT) without conntrack overhead.
- **Important symbols/config:** `ingress|egress OLD NEW` with flexible CIDR/netmask/all/default forms.
- **Dependencies:** Typically paired with efficient classifiers like `u32`.
- **Integration role:** High-scale stateless address translation in tc pipeline.
- **Risks:** Stateless behavior lacks conntrack semantics; only rudimentary L4 handling.
- **Study notes:** Good for deterministic one-to-one mapping at scale.

### `tc-netem.8`
- **Purpose:** Network emulation qdisc for delay/loss/corruption/dup/reorder/rate/slot impairments.
- **Important symbols/config:** `delay` (+ jitter/correlation/distribution), loss models (`random/state/gemodel` + `ecn`), `reorder`/`gap`, `rate` with overhead/cells, `slot`, `seed`, `limit`.
- **Dependencies:** Timer granularity; often combined with classful qdiscs/filters.
- **Integration role:** Test harness for protocol behavior under adverse network conditions.
- **Risks:** Kernel timing limits can distort intended models; combined impairments can be non-intuitive.
- **Study notes:** Place carefully (often receiver ingress for realistic TCP behavior).

### `tc-pedit.8`
- **Purpose:** Generic packet header/data editor action.
- **Important symbols/config:** `munge` raw offset mode and layered modes (`eth/ip/ip6/tcp/udp`), extended mode `ex`, ops (`set/add/decrement/clear/invert/preserve`), optional `retain`, `CONTROL`.
- **Dependencies:** Usually paired with `csum`; protocol awareness needed.
- **Integration role:** Core packet rewrite primitive in tc.
- **Risks:** Offset assumptions (non-extended IP-beyond-header fields) can corrupt packets; forgetting checksum fixups.
- **Study notes:** `retain` is critical for partial-field updates (e.g., DSCP vs ECN bits).

### `tc-pfifo.8`
- **Purpose:** Alias include to `tc-bfifo.8` (`.so man8/tc-bfifo.8`).
- **Important symbols/config:** No independent parameters; inherits `pfifo/bfifo` doc.
- **Dependencies:** Manpage include mechanism.
- **Integration role:** Documentation indirection for `pfifo`.
- **Risks:** None beyond reader confusion if expecting separate behavior.
- **Study notes:** Treat as same content as `tc-bfifo.8`.

### `tc-pfifo_fast.8`
- **Purpose:** Documents legacy default 3-band FIFO qdisc.
- **Important symbols/config:** Band mapping via TOS/priority; each band length from `txqueuelen`.
- **Dependencies:** Similar semantics to `prio` with fixed behavior.
- **Integration role:** Implicit fallback qdisc when no explicit qdisc configured.
- **Risks:** No stats visibility in normal `tc` output; starvation of lower-priority bands possible.
- **Study notes:** “Magic default” behavior is historically important when diagnosing unmanaged hosts.

### `tc-pie.8`
- **Purpose:** PIE AQM qdisc for delay control via PI controller.
- **Important symbols/config:** `limit`, `target`, `tupdate`, `alpha/beta`, `ecn/noecn`, `bytemode`, `dq_rate_estimator`.
- **Dependencies:** Control-loop assumptions about RTT and queue dynamics.
- **Integration role:** Standalone AQM alternative to CoDel/RED.
- **Risks:** Poor parameter selection can destabilize drop probability and throughput.
- **Study notes:** Basis for `fq_pie`; RFC 8033 reference.

### `tc-police.8`
- **Purpose:** Action-level rate policing (byte and/or packet rates).
- **Important symbols/config:** token-bucket params (`rate`, `burst`, `mtu`, `peakrate`, `overhead`, `linklayer`), packet-rate params (`pkts_rate`, `pkts_burst`), estimator mode (`avrate` + `estimator`), `conform-exceed` actions.
- **Dependencies:** Attached to filters; optional estimator subsystem.
- **Integration role:** Enforces limits inline without queueing/shaping.
- **Risks:** Policing drops excess rather than smoothing; mis-sized burst/mtu creates false drops.
- **Study notes:** Common ingress control primitive; differs fundamentally from shapers.

### `tc-prio.8`
- **Purpose:** Classful strict-priority scheduler with multiple bands.
- **Important symbols/config:** `bands`, `priomap`, optional `estimator`.
- **Dependencies:** Packet priority/TOS mapping, optional filters and child qdiscs.
- **Integration role:** Low-latency prioritization when shaping not required.
- **Risks:** Lower bands can starve higher-numbered bands under load.
- **Study notes:** Very lightweight; often combined with per-band shapers to avoid starvation.

### `tc-red.8`
- **Purpose:** Random Early Detection AQM.
- **Important symbols/config:** `limit`, `min`, `max`, `avpkt`, `burst`, `probability`, `ecn/harddrop/nodrop`, `bandwidth`, `adaptive`, qevents (`early_drop`, `mark`).
- **Dependencies:** EWMA queue averaging; ECN support for marking path.
- **Integration role:** Classic probabilistic AQM and ancestor to many newer schemes.
- **Risks:** Sensitive tuning; bad `min/max/probability` can underutilize link or keep delay high.
- **Study notes:** `adaptive` mode helps auto-adjust marking probability.

### `tc-route.8`
- **Purpose:** Classifier matching route realms from routing lookups.
- **Important symbols/config:** `from REALM|fromif TAG`, `to REALM`, optional `classid`, optional `action`.
- **Dependencies:** Routes must carry `realm` metadata (`ip route ... realm`).
- **Integration role:** Policy based on routing-domain metadata instead of packet header content.
- **Risks:** Realm range limitations (0-255) and missing realm assignment reduce usefulness.
- **Study notes:** Specialized but elegant when route metadata already encodes policy.

### `tc-sample.8`
- **Purpose:** Sampling action that exports packets via `psample` netlink.
- **Important symbols/config:** `rate`, `group`, optional `trunc`, optional `index` reuse.
- **Dependencies:** `psample` consumer in userspace.
- **Integration role:** Lightweight observability/telemetry hook from tc path.
- **Risks:** High sample rates increase overhead; group coordination required for multi-rule consumers.
- **Study notes:** Supports reusable action instances by `index`.

### `tc-sfb.8`
- **Purpose:** Stochastic Fair Blue qdisc targeting non-responsive flow isolation.
- **Important symbols/config:** `rehash`, `db` (double-buffer warmup), `limit`, `max`, `target`, `increment`, `decrement`, `penalty_rate`, `penalty_burst`.
- **Dependencies:** Internal multi-level hash/bin probability model; optional external classifier.
- **Integration role:** AQM/fairness hybrid with anti-unresponsive-flow logic.
- **Risks:** Hash collision misclassification (mitigated by rehash); defaults (e.g., penalty rate) may be too conservative.
- **Study notes:** Exposes rich stats (`ratedrop`, `maxprob`, etc.) for diagnosis.

### `tc-sfq.8`
- **Purpose:** Stochastic Fairness Queueing scheduler.
- **Important symbols/config:** `divisor`, `limit`, `perturb`, `quantum`, `flows`, `depth`, `headdrop`, optional per-flow RED params (`redflowlimit/min/max/avpkt/burst/probability/ecn/harddrop`).
- **Dependencies:** Internal/external hashing classifier; works best when it owns bottleneck queue.
- **Integration role:** Classic fairness scheduler for many-flow workloads.
- **Risks:** Hash collisions, perturb side effects, and non-bottleneck placement reduce fairness gains.
- **Study notes:** Post-3.3 behavior differs materially (larger limits, no classic reordering issue).

### `tc-simple.8`
- **Purpose:** Pedagogical example action that logs a string on packet hits.
- **Important symbols/config:** `sdata`, optional `index`, `CONTROL`.
- **Dependencies:** Action framework only.
- **Integration role:** Demonstration/testing action, not production policy tool.
- **Risks:** Logging in datapath can be noisy and expensive.
- **Study notes:** Good starter for understanding action plumbing and stats increments.

### `tc-skbedit.8`
- **Purpose:** Edits skb metadata (not packet payload).
- **Important symbols/config:** `queue_mapping`, `priority`, `mark[/mask]`, `ptype`, `inheritdsfield`.
- **Dependencies:** MQ interfaces for queue steering; upstream classification for meaningful priority usage.
- **Integration role:** Metadata control plane glue between classifier decisions and qdisc/NIC behavior.
- **Risks:** Incorrect queue or priority overrides can defeat intended QoS policy.
- **Study notes:** Complements `pedit` (data mutation) and is frequently used in offload/pipeline steering.

