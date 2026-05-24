# Research: sources/base-system/iproute2/man/man8/devlink-resource.8

Source group: `group-003346-de21d6bd99b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iproute2/man/man8/.gitignore`
- **Purpose:** Ignores generated manpages (`ip-address.8`, `ip-link.8`, `ip-netns.8`, `ip-route.8`, `ip-rule.8`) so build artifacts are not committed.
- **Important symbols/configuration:** Static ignore list mirrors `TARGETS` in `man8/Makefile`.
- **Dependencies:** Tied to build process that renders `.8` files from `.8.in`.
- **Integration role:** Keeps source tree clean in doc build workflow.
- **Risks:** If `TARGETS` changes and `.gitignore` is not updated, generated files may appear as untracked noise.
- **Study notes:** Compare with `Makefile` `TARGETS` whenever adding/removing templated manpages.

### FILE: `sources/base-system/iproute2/man/man8/Makefile`
- **Purpose:** Builds/install/checks section-8 manpages in this directory.
- **Important symbols/configuration:** `TARGETS`; `MAN8PAGES`; pattern rule `%: %.in` using `sed` substitutions for `@NETNS_ETC_DIR@`, `@NETNS_RUN_DIR@`, `@SYSCONF_ETC_DIR@`, `@SYSCONF_USR_DIR@`; `check` runs `$(MAN_CHECK)`.
- **Dependencies:** External vars/tools (`sed`, `INSTALLDIR`, `INSTALLMAN`, `MAN_CHECK`, `MANDIR`, config dir vars).
- **Integration role:** Core doc generation hook for iproute2 man8 packaging/install and CI doc sanity checks.
- **Risks:** Missing/incorrect substitution variables can produce broken paths in docs; `clean` only removes `TARGETS`.
- **Study notes:** Template-based manpages (like `ip-address.8.in`) depend on this substitution pipeline.

### FILE: `sources/base-system/iproute2/man/man8/arpd.8`
- **Purpose:** Documents `arpd`, a userspace ARP cache/helper daemon.
- **Important symbols/configuration:** Options like `-a` (active probes), `-k` (kernel broadcast suppression), `-n` (negative cache timeout), `-b` DB path (`/var/lib/arpd/arpd.db` default), signal behavior (`SIGINT/SIGTERM/SIGHUP/SIGUSR1`).
- **Dependencies:** Kernel support (`CONFIG_ARPD`), neighbor sysctls (`app_solicit`), filesystem DB persistence.
- **Integration role:** Complements kernel ARP behavior to reduce broadcast pressure and cache misses.
- **Risks:** Misuse of signals can corrupt DB/leave sysctls altered; aggressive settings (`-k` without good tuning) can hurt resolution behavior.
- **Study notes:** Operationally important distinction: passive learning-only mode vs full kernel-helper mode.

### FILE: `sources/base-system/iproute2/man/man8/bridge.8`
- **Purpose:** Main CLI reference for `bridge` tool (link/FDB/MDB/VLAN/VNI/MST/monitor operations).
- **Important symbols/configuration:** Global flags (`-j`, `-p`, `-n`, `-com`, `-color`, `-s`, `-d`); high-impact knobs like `bridge link set` flags (`guard`, `learning`, `locked`, `mab`, `neigh_*`, `mcast_*`), FDB/MDB/VLAN command families, VXLAN-specific fields (`vni`, `dst`, `src_vni`, `nhid`).
- **Dependencies:** Linux bridge/netlink stack, STP/MST support, IGMP/MLD snooping behavior, VXLAN devices.
- **Integration role:** Primary userspace control surface for L2 switching/overlay behavior in Linux.
- **Risks:** Many options have security/traffic impact (e.g., `guard`, `locked`, flood controls, flush filters); `self` vs `master` semantics are easy to misuse.
- **Study notes:** Treat as protocol-level reference; map each object (`link`, `fdb`, `mdb`, `vlan`, `vni`, `mst`) to corresponding kernel subsystem before scripting.

### FILE: `sources/base-system/iproute2/man/man8/ctstat.8`
- **Purpose:** Alias/stub manpage.
- **Important symbols/configuration:** Single roff include: `.so man8/lnstat.8`.
- **Dependencies:** `lnstat.8` must exist and describe behavior.
- **Integration role:** Maintains compatibility naming (`ctstat` docs via `lnstat` content).
- **Risks:** If target manpage changes meaning or missing in packaging, this alias breaks.
- **Study notes:** Look at `lnstat.8` for actual semantics.

### FILE: `sources/base-system/iproute2/man/man8/dcb-app.8`
- **Purpose:** Documents DCB APP table management (`dcb app`).
- **Important symbols/configuration:** Selectors (`default-prio`, `ethtype-prio`, `stream-port-prio`, `dgram-port-prio`, `port-prio`, `dscp-prio`, `pcp-prio`); commands `show/flush/add/del/replace`; duplicate tuple behavior and `replace` reconciliation semantics.
- **Dependencies:** DCB kernel interfaces, selector symbol maps (e.g., `/etc/iproute2/rt_dsfield`), `dcb(8)` array syntax.
- **Integration role:** Policy mapping from protocol identifiers to traffic priority.
- **Risks:** Conflicting entries are valid and can surprise operators; symbolic DSCP translation may hide raw values unless `-N`.
- **Study notes:** `replace` is the safer idempotent operation for config management tools.

### FILE: `sources/base-system/iproute2/man/man8/dcb-apptrust.8`
- **Purpose:** Configures trusted APP selectors and precedence ordering.
- **Important symbols/configuration:** `order SEL-LIST` with selectors (`ethtype`, `stream-port`, `dgram-port`, `port`, `dscp`, `pcp`); `show` and `set`.
- **Dependencies:** Works with APP table semantics from `dcb-app(8)`.
- **Integration role:** Conflict-resolution/precedence layer for APP matching.
- **Risks:** Empty trust list disables effective trust; wrong selector order changes classification outcome.
- **Study notes:** Model as “policy precedence” separate from “policy entries”.

### FILE: `sources/base-system/iproute2/man/man8/dcb-buffer.8`
- **Purpose:** Manages DCB buffer assignment and buffer sizes.
- **Important symbols/configuration:** `prio-buffer PRIO:BUFFER`; `buffer-size BUFFER:SIZE`; read-only `total-size`.
- **Dependencies:** Driver/hardware support, `dcb(8)` array syntax, `tc(8)` size notation.
- **Integration role:** Queue/buffer provisioning for lossless/priority traffic plans.
- **Risks:** Driver may round/cap requested sizes; inconsistent prio mapping can starve classes.
- **Study notes:** Always verify post-set values with `show` due to hardware normalization.

### FILE: `sources/base-system/iproute2/man/man8/dcb-dcbx.8`
- **Purpose:** Controls DCBX mode/feature bitfield per port.
- **Important symbols/configuration:** Flags `host`, `lld-managed`, `cee`, `ieee`, `static`.
- **Dependencies:** LLDP/DCBX implementation location (host agent vs device firmware/driver).
- **Integration role:** Negotiation behavior selector for DCB capability exchange.
- **Risks:** Tool permits logically conflicting combinations; driver resolves (or rejects) behavior.
- **Study notes:** Treat output as effective capability/mode state, not strict input validation proof.

### FILE: `sources/base-system/iproute2/man/man8/dcb-ets.8`
- **Purpose:** Configures ETS (priority->TC mapping, TSA, bandwidth).
- **Important symbols/configuration:** `willing`, `prio-tc`, `tc-tsa`, `tc-bw`, recommendation-prefixed fields (`reco-*`), read-only `ets-cap` and `cbs`.
- **Dependencies:** DCB ETS TLVs, driver support for TSAs (`strict`, `ets`, `cbs`, `vendor`).
- **Integration role:** Core traffic-class scheduling policy for DCB environments.
- **Risks:** `tc-bw` sums must align with ETS-enabled TCs; inconsistent TSA/BW combos produce invalid policy.
- **Study notes:** Distinguish active config vs recommendation channels (`reco-*`).

### FILE: `sources/base-system/iproute2/man/man8/dcb-maxrate.8`
- **Purpose:** Sets per-TC egress max rate.
- **Important symbols/configuration:** `tc-maxrate TC:RATE`, supports SI/IEC interpretation and `-i` display toggle.
- **Dependencies:** Driver enforcement capability, `tc(8)` rate unit grammar.
- **Integration role:** Hard caps per class complement ETS share behavior.
- **Risks:** Unit confusion (`bit` vs `b`) can cause major misconfiguration.
- **Study notes:** Use explicit suffixes (`Gbit`, `Mbit`) in automation to avoid ambiguity.

### FILE: `sources/base-system/iproute2/man/man8/dcb-pfc.8`
- **Purpose:** Manages Priority-based Flow Control settings/counters.
- **Important symbols/configuration:** `prio-pfc`, `macsec-bypass`, `delay`; read-only `pfc-cap`, `requests`, `indications`.
- **Dependencies:** PFC-capable hardware/driver, statistics support.
- **Integration role:** Enables lossless behavior per priority and surfaces control-frame counters.
- **Risks:** Over-enabling PFC can propagate congestion/head-of-line blocking.
- **Study notes:** Pair configuration with `-s` counter monitoring to detect pathological pause behavior.

### FILE: `sources/base-system/iproute2/man/man8/dcb-rewr.8`
- **Purpose:** Configures DCB rewrite table (priority -> DSCP/PCP rewrite).
- **Important symbols/configuration:** `prio-dscp`, `prio-pcp`; commands `add/del/replace/flush/show`; allows multiple conflicting entries unless reconciled.
- **Dependencies:** DCB subsystem, DSCP symbolic map file (`rt_dsfield`), `dcb(8)` array syntax.
- **Integration role:** Egress marking rewrite policy layer.
- **Risks:** Conflicting rewrite tuples are valid and can produce non-obvious outcomes; symbolic display may mask raw values.
- **Study notes:** Prefer `replace` for deterministic configuration state.

### FILE: `sources/base-system/iproute2/man/man8/dcb.8`
- **Purpose:** Top-level `dcb` command reference and shared conventions.
- **Important symbols/configuration:** Global options (`-n`, `-b`, `-f`, `-i`, `-j`, `-N`, `-p`, `-s`); object list (`app`, `buffer`, `ets`, `maxrate`, `pfc`); generic array-parameter override semantics (`all`, left-to-right precedence).
- **Dependencies:** Subtool manpages and kernel DCB netlink support.
- **Integration role:** Entry point and grammar contract for DCB CLI.
- **Risks:** Batch mode with/without `--force` changes failure behavior in automation.
- **Study notes:** The array merge rule is critical for partial updates.

### FILE: `sources/base-system/iproute2/man/man8/devlink-dev.8`
- **Purpose:** Device-level `devlink` management (eswitch, params, reload, info, flash, selftests).
- **Important symbols/configuration:** `eswitch set/show`, `param set/show` with `cmode` (`runtime`, `driverinit`, `permanent`), `reload` actions/limits, firmware `flash`, `selftests`.
- **Dependencies:** Device driver devlink support; firmware loader paths.
- **Integration role:** Central lifecycle/configuration surface for smart NIC/switch ASIC devices.
- **Risks:** `reload`/`flash` operations can trigger resets/downtime; cmode misuse delays application of settings.
- **Study notes:** Distinguish “current value” vs “default” vs “requires reload/reset”.

### FILE: `sources/base-system/iproute2/man/man8/devlink-dpipe.8`
- **Purpose:** Datapath pipeline table/header inspection and control.
- **Important symbols/configuration:** `table show/set/dump`, `header show`, `name TABLE_NAME`.
- **Dependencies:** Driver-exposed dpipe schema/support.
- **Integration role:** Visibility into ASIC pipeline structures for debugging/offload introspection.
- **Risks:** Feature availability is driver-specific; examples mention params not fully spelled out in synopsis.
- **Study notes:** Expect highly vendor-specific table names/fields.

### FILE: `sources/base-system/iproute2/man/man8/devlink-health.8`
- **Purpose:** Health reporter status, diagnostics, dump, recovery, and tuning.
- **Important symbols/configuration:** `recover`, `diagnose`, `dump show/clear`, `test`, `set` (`grace_period`, `burst_period`, `auto_recover`, `auto_dump`), supports device or port scope.
- **Dependencies:** Reporter implementation in driver, optional dump/recover support.
- **Integration role:** Operational resilience and incident triage interface.
- **Risks:** Aggressive auto-recovery tuning can flap devices; dump lifecycle is single-snapshot per reporter.
- **Study notes:** `grace_period=0` disables grace and effectively deactivates burst handling.

### FILE: `sources/base-system/iproute2/man/man8/devlink-lc.8`
- **Purpose:** Line card provisioning/status via devlink.
- **Important symbols/configuration:** `lc show`, `lc set ... type LC_TYPE|notype`.
- **Dependencies:** Modular hardware that exposes line-card model through driver.
- **Integration role:** Chassis-style hardware slot provisioning.
- **Risks:** Wrong provisioning type can prevent expected card behavior/activation.
- **Study notes:** Use `show` first to discover driver-advertised supported types.

### FILE: `sources/base-system/iproute2/man/man8/devlink-monitor.8`
- **Purpose:** Real-time monitoring of devlink netlink events.
- **Important symbols/configuration:** `devlink monitor [all|OBJECT-LIST]`, objects include `dev`, `port`, `health`, `trap`, `trap-group`, `trap-policer`.
- **Dependencies:** Devlink netlink event stream.
- **Integration role:** Observability/audit stream for devlink state changes.
- **Risks:** High event volume in busy systems; consumers need filtering.
- **Study notes:** Useful companion during scripted config changes to validate async effects.

### FILE: `sources/base-system/iproute2/man/man8/devlink-port.8`
- **Purpose:** Port-level devlink operations: type/split/add/del/function/params/rate aliasing.
- **Important symbols/configuration:** `port set/split/unsplit/show`; `port add` for `pcipf`/`pcisf`; `function set` fields (`hw_addr`, `state`, `roce`, `migratable`, `ipsec_*`, `max_io_eqs`); aliases to health and rate subtools.
- **Dependencies:** Driver support for SR-IOV/SF and function lifecycle.
- **Integration role:** Critical control path for virtual function provisioning and capabilities.
- **Risks:** State transitions (`active`/`inactive`) affect device enumeration and workload availability.
- **Study notes:** Recommended flow is create/configure/activate then deactivate/delete.

### FILE: `sources/base-system/iproute2/man/man8/devlink-rate.8`
- **Purpose:** Manages hierarchical rate objects for devlink port functions.
- **Important symbols/configuration:** Object types `leaf` (port-bound) vs `node` (user-created); parameters `tx_share`, `tx_max`, `tx_priority`, `tx_weight`, `tc-bw`, `parent|noparent`; SI/IEC and JSON output conventions.
- **Dependencies:** Driver scheduler support and hierarchy semantics.
- **Integration role:** QoS shaping tree for function-level bandwidth governance.
- **Risks:** Parent/child coupling can create unintended aggregate limits; node names cannot be decimal-only to avoid collisions.
- **Study notes:** Zero rates mean “unlimited” and are omitted from output.

### FILE: `sources/base-system/iproute2/man/man8/devlink-region.8`
- **Purpose:** Snapshot/read/dump interface for devlink memory regions.
- **Important symbols/configuration:** `region show/new/del/dump/read`; `snapshot SNAPSHOT_ID`; direct `address` + `length` reads.
- **Dependencies:** Driver-exposed regions and snapshot capability.
- **Integration role:** Firmware/debug telemetry extraction from device memory regions.
- **Risks:** Snapshot management overhead; stale snapshots if not cleaned.
- **Study notes:** `new` without ID auto-assigns unique snapshot ID.

### FILE: `sources/base-system/iproute2/man/man8/devlink-resource.8`
- **Purpose:** Shows and resizes device resources.
- **Important symbols/configuration:** `resource show DEV`; `resource set DEV path RESOURCE_PATH size RESOURCE_SIZE`; `-v` verbose option.
- **Dependencies:** Driver-defined resource tree and mutability constraints.
- **Integration role:** Capacity partitioning knobs often consumed before reload/reinit.
- **Risks:** Invalid sizing can fail or degrade function availability depending on resource.
- **Study notes:** Spelling typo (“resosources”) indicates doc polish issues, not behavior.

### FILE: `sources/base-system/iproute2/man/man8/devlink-sb.8`
- **Purpose:** Shared-buffer pool/threshold/binding/occupancy management.
- **Important symbols/configuration:** `sb pool set` (`size`, `thtype static|dynamic`), `port pool set`, `tc bind set`, occupancy snapshot/show/clearmax; dynamic threshold formula with `to_alpha`.
- **Dependencies:** Driver shared-buffer model and cell granularity (`cell_size`).
- **Integration role:** Hardware buffer tuning for congestion behavior and QoS.
- **Risks:** Mis-set thresholds can cause drops or unfairness; occupancy data requires explicit snapshot workflow.
- **Study notes:** Always account for `cell_size` rounding when setting pool sizes.

### FILE: `sources/base-system/iproute2/man/man8/devlink-trap.8`
- **Purpose:** Packet trap/trap-group/policer configuration.
- **Important symbols/configuration:** `trap set action {trap|drop|mirror}`, group-level action/policer binding, policer `rate`/`burst`.
- **Dependencies:** ASIC trap taxonomy and policer support from driver.
- **Integration role:** CPU exception traffic governance and observability.
- **Risks:** Incorrect trap actions can hide critical control packets or overload CPU.
- **Study notes:** Some trap actions are immutable for non-drop traps (skipped at group set time).

### FILE: `sources/base-system/iproute2/man/man8/devlink.8`
- **Purpose:** Top-level `devlink` command grammar and global options.
- **Important symbols/configuration:** Objects (`dev`, `port`, `monitor`, `sb`, `resource`, `region`, `health`, `trap`, `rate`, `lc`, `dpipe`); options (`-j`, `-p`, `-v`, `-s`, `-N` netns, `-i`, `-x`, batch/force).
- **Dependencies:** Subcommand implementations and kernel devlink support.
- **Integration role:** Unified entry point across all devlink functional domains.
- **Risks:** Batch mode failure semantics can alter automation safety.
- **Study notes:** Serves as navigation map to specialized manpages.

### FILE: `sources/base-system/iproute2/man/man8/dpll.8`
- **Purpose:** Full management/monitoring interface for Linux DPLL subsystem (devices, pins, event stream).
- **Important symbols/configuration:** `device show/set/id-get`; `pin show/set/id-get`; `monitor`; key enums (`type pps|eec`, `mode automatic|manual`, `lock-status` states, pin types); phase controls (`phase-adjust`, monitor enable, avg factor).
- **Dependencies:** Kernel DPLL subsystem (`CONFIG_DPLL`), hardware/driver capabilities, netlink spec.
- **Integration role:** Time/clock synchronization control plane for telecom/network timing hardware.
- **Risks:** Mode/source/phase changes can impact system timing correctness; capability-gated operations may fail per pin.
- **Study notes:** This is newer and more comprehensive than many legacy manpages; capability introspection (`pin show`) should precede writes.

### FILE: `sources/base-system/iproute2/man/man8/genl.8`
- **Purpose:** Generic netlink frontend (currently focused on `ctrl` object).
- **Important symbols/configuration:** `ctrl {help|list|monitor|get name|id}`; options `-s`, `-d`, `-j`, `-p`, `-r`.
- **Dependencies:** Generic netlink controller in kernel.
- **Integration role:** Lightweight introspection tool for registered generic netlink families.
- **Risks:** Scope is intentionally limited; users may expect broader object support than implemented.
- **Study notes:** Useful for debugging family registration and notifications.

### FILE: `sources/base-system/iproute2/man/man8/ifstat.8`
- **Purpose:** Interface statistics reporter with history/delta behavior.
- **Important symbols/configuration:** History file defaults (`/tmp/.ifstat.u$UID`), `IFSTAT_HISTORY` override, scan/interval/reset options, extended stats (`--extended=cpu_hits`), JSON output.
- **Dependencies:** Access to interface counters and writable history path.
- **Integration role:** Quick operational telemetry and rate-like delta views.
- **Risks:** History-file state affects output interpretation; ephemeral `/tmp` cleanup resets baseline.
- **Study notes:** `--nooutput` can be used for periodic history refresh jobs.

### FILE: `sources/base-system/iproute2/man/man8/ip-address.8.in`
- **Purpose:** Template source for `ip address` manpage (built into `ip-address.8`).
- **Important symbols/configuration:** Command families `add/change/replace/delete/show/flush/save/restore`; selectors (`dev`, `scope`, `to`, `label`, `master`, `vrf`, `type`, `proto`, flags); address config flags (`mngtmpaddr`, `nodad`, `optimistic`, `noprefixroute`, `autojoin`); placeholders for config dirs (`@SYSCONF_*@`).
- **Dependencies:** Build-time substitution via man8 `Makefile`; kernel rtnetlink address semantics.
- **Integration role:** Canonical operator documentation for IP address lifecycle and filtering.
- **Risks:** `flush` is destructive and intentionally unforgiving; IPv4/IPv6 flag aliasing (`secondary`/`temporary`) is easy to misread.
- **Study notes:** The `proto` address tagging section is important for advanced policy/auditing workflows.

### FILE: `sources/base-system/iproute2/man/man8/ip-addrlabel.8`
- **Purpose:** IPv6 address label management docs (`ip addrlabel`).
- **Important symbols/configuration:** `add/del prefix ... [dev] [label]`, `list`, `flush`; references RFC 3484 behavior.
- **Dependencies:** Kernel addrlabel table; userspace policy using labels.
- **Integration role:** Source-address selection tuning via labels.
- **Risks:** `flush` removes all labels and does not restore defaults automatically.
- **Study notes:** Label `0xffffffff` reserved; precedence logic remains userspace-managed.

### FILE: `sources/base-system/iproute2/man/man8/ip-fou.8`
- **Purpose:** Configures FOU/GUE UDP receive ports (`ip fou` and alias intent for `ip-gue`).
- **Important symbols/configuration:** `add/del/show`, required `port`, mode (`gue` or `ipproto PROTO`), optional `local`, `peer`, `peer_port`, `dev`.
- **Dependencies:** Kernel FOU/GUE support and UDP binding context.
- **Integration role:** Encapsulation receive endpoint setup for protocol-over-UDP tunnels.
- **Risks:** Encapsulation mismatch with peers causes silent decode/drop behavior.
- **Study notes:** FOU infers protocol by configured port; GUE carries protocol in encapsulation header.

### FILE: `sources/base-system/iproute2/man/man8/ip-gue.8`
- **Purpose:** Alias manpage entry for GUE.
- **Important symbols/configuration:** `.so man8/ip-fou.8`.
- **Dependencies:** `ip-fou.8` content availability.
- **Integration role:** Alternate command-name documentation path.
- **Risks:** Divergence impossible by design; all semantics inherited from `ip-fou.8`.
- **Study notes:** Read `ip-fou.8` for actual command details.

### FILE: `sources/base-system/iproute2/man/man8/ip-ioam.8`
- **Purpose:** Manages IPv6 IOAM namespaces/schemas and mapping; provides monitor command.
- **Important symbols/configuration:** `namespace show/add/del/set schema`; `schema show/add/del`; optional namespace `data` (32-bit) and `wide` (64-bit).
- **Dependencies:** IOAM6 kernel support and route integration.
- **Integration role:** Control-plane metadata setup for in-situ telemetry.
- **Risks:** Schema/namespace mismatch can invalidate telemetry interpretation.
- **Study notes:** Minimal manpage; likely requires cross-reading route/IOAM kernel docs for full operational model.

### FILE: `sources/base-system/iproute2/man/man8/ip-l2tp.8`
- **Purpose:** Static unmanaged L2TPv3 tunnel/session configuration.
- **Important symbols/configuration:** `add/del/show tunnel`; `add/del/show session`; key IDs (`tunnel_id`, `peer_tunnel_id`, `session_id`, `peer_session_id`), encapsulation (`udp|ip`), cookies, sequencing, L2-specific header type.
- **Dependencies:** Kernel L2TP netlink support, peer symmetry (manual matching), optional defrag modules for bridged fragmentation cases.
- **Integration role:** Builds pseudowires for L2 carriage without control daemon.
- **Risks:** No control-plane negotiation/consistency checks; parameter mismatch causes non-working links; MTU/fragmentation pitfalls in bridged mode.
- **Study notes:** Examples clearly show mirrored ID/port/address configuration across both endpoints; interoperability notes highlight vendor defaults and unsupported hello behavior.

