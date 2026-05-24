# Research: sources/base-system/iproute2/tc/m_tunnel_key.c

Source group: `group-003358-7155176488a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/tc/m_ematch.c`
- **Purpose:** Core parser/serializer for tc extended match expression trees (`ematch`), including CLI parse, netlink encoding, and display decoding.
- **Important symbols/config:** `parse_ematch()`, `parse_tree()`, `flatten_tree()`, `print_ematch()`, `em_parse_error()`, dynamic loader `get_ematch_kind*()`, map files `EMATCH_MAP_ETC`/`EMATCH_MAP_USR`.
- **Dependencies:** Bison parser entry `ematch_parse()`, `m_ematch.h` structs, `addattr_*`/`parse_rtattr_nested` helpers from `tc_util.h`, `dlopen`/`dlsym`.
- **Integration role:** Bridges textual ematch expressions to kernel `TCA_EMATCH_TREE_*` netlink attrs and back; plugin-like dispatch to per-kind ematch modules.
- **Risks:** Dynamic symbol loading and map-file dependence; map corruption handling is runtime-only; multiple `strncpy` usages can truncate silently.
- **Study notes:** Read alongside parser grammar source and ematch plugin modules to understand expected `args` layout and relation flags.

### `sources/base-system/iproute2/tc/m_ematch.h`
- **Purpose:** Public interface/types for ematch parsing and helpers.
- **Important symbols/config:** `struct bstr`, `struct ematch`, `struct ematch_util`, constants `EMATCHKINDSIZ`, `parse_layer()`, APIs `parse_ematch()`, `print_ematch()`, `em_parse_error()`.
- **Dependencies:** `tc_util.h` (`TCF_LAYER_*`, netlink types), libc string/ctype helpers.
- **Integration role:** Contract between generic ematch core and per-kind ematch modules.
- **Risks:** Inline helpers assume valid `bstr` memory ownership/lifetime; `parse_layer()` only checks first char (`l/n/t`), coarse validation.
- **Study notes:** `parse_eopt` vs `parse_eopt_argv` dual callback style matters for module authors.

### `sources/base-system/iproute2/tc/m_estimator.c`
- **Purpose:** Parses `estimator` action options and populates `tc_estimator`.
- **Important symbols/config:** `parse_estimator()`, `tc_setup_estimator()`, `get_time()`, duplicate guard on `est->ewma_log`.
- **Dependencies:** `tc_common.h`, `tc_util.h`, utility arg macros.
- **Integration role:** Shared helper used by other tc modules that accept estimator parameters.
- **Risks:** Minimal validation beyond helper return; UX depends on terse error paths.
- **Study notes:** Good small example of standard tc arg advancement (`NEXT_ARG`, argc/argv writeback).

### `sources/base-system/iproute2/tc/m_gact.c`
- **Purpose:** Implements generic action (`gact`) parse/print.
- **Important symbols/config:** `parse_gact()`, `print_gact()`, `gact_action_util`; optional `CONFIG_GACT_PROB` branch (`random netrand|determ` via `tc_gact_p`).
- **Dependencies:** Linux UAPI `tc_gact.h`, action-control parser helpers.
- **Integration role:** Registers `action_util` for `gact` in tc action framework.
- **Risks:** Compile-time feature split changes CLI behavior; probability parsing accepts `u16` then bounds checks <=10000.
- **Study notes:** Compare with other action modules for common index/control handling pattern.

### `sources/base-system/iproute2/tc/m_gate.c`
- **Purpose:** Parser/printer for `gate` action (time-aware gating schedule entries).
- **Important symbols/config:** `struct gate_entry`, `parse_gate()`, `add_gate_list()`, `print_gate_list()`, attrs `TCA_GATE_*`, default wildcard semantics (`ipv/maxoctets = -1`).
- **Dependencies:** Linux `tc_gate.h`, linked-list helpers (`list.h`), clock parsing (`get_clockid`).
- **Integration role:** Builds nested schedule entry list netlink payload for TSN-like gate control.
- **Risks:** Complex argv rewinds (`PREV_ARG`) and optional-field parsing can be fragile; custom bounds checks rely on 32-bit limits.
- **Study notes:** Track how close/open gate state rewrites optional fields (close forces wildcard behavior).

### `sources/base-system/iproute2/tc/m_ife.c`
- **Purpose:** Parse/print IFE encode/decode action settings.
- **Important symbols/config:** `parse_ife()`, metadata allow/use flags (`IFE_META_*`), attrs `TCA_IFE_*`, mode flags `IFE_ENCODE/IFE_DECODE`.
- **Dependencies:** Linux `tc_ife.h`, Ethernet constants, MAC parsing.
- **Integration role:** Encodes metadata and optional L2 header fields for IFE tunneling workflows.
- **Risks:** Mix of “allow” (zero-len attrs) vs “use” (typed attrs) is subtle; many informational `fprintf` side prints during parse.
- **Study notes:** `ok` counter doubles as mode/index validation; only encode path emits metadata/body attrs.

### `sources/base-system/iproute2/tc/m_mirred.c`
- **Purpose:** Parse/print mirror/redirect action for ingress/egress.
- **Important symbols/config:** `parse_mirred()`, `parse_direction()`, `mirred_n2a()`, attrs `TCA_MIRRED_PARMS`/`BLOCKID`, mutually exclusive `dev` vs `blockid`.
- **Dependencies:** Linux `tc_mirred.h`, link-name/index mapping (`ll_name_to_index`).
- **Integration role:** Action module for traffic mirroring/redirecting to device or block.
- **Risks:** Stateful parse flags (`ok/iok/mirror/redir/...`) are easy to misread; multiple early breaks make flow dense.
- **Study notes:** Redirect defaults action to `STOLEN`; mirror defaults to `PIPE` unless control overridden.

### `sources/base-system/iproute2/tc/m_mpls.c`
- **Purpose:** Implements MPLS action parse/print (`pop/push/modify/dec_ttl/mac_push`).
- **Important symbols/config:** `parse_mpls()`, `can_modify_mpls_fields()`, `can_set_ethtype()`, `action_names[]`, strict validators for label/tc/ttl/bos/protocol.
- **Dependencies:** Linux `tc_mpls.h`, Ethernet protocol helpers.
- **Integration role:** Encodes MPLS action attrs (`TCA_MPLS_*`) and control flow into netlink.
- **Risks:** Validation depends on action ordering (field args before action are rejected); protocol constraints differ by action.
- **Study notes:** `label` required for `push`; `pop` requires explicit protocol.

### `sources/base-system/iproute2/tc/m_nat.c`
- **Purpose:** NAT action parser/printer for IPv4 prefix rewrite.
- **Important symbols/config:** `parse_nat_args()`, mask computation from prefix bitlen, `TCA_NAT_FLAG_EGRESS`, `print_nat()`.
- **Dependencies:** Linux `tc_nat.h`, prefix parser `get_prefix_1`.
- **Integration role:** Converts `nat ingress|egress OLD_PREFIX NEW_ADDR` into `TCA_NAT_PARMS`.
- **Risks:** IPv4-only path; mask generation assumes valid `addr.bitlen` range.
- **Study notes:** Supports binding by index-only (`nat index ...`) via skip path.

### `sources/base-system/iproute2/tc/m_pedit.c`
- **Purpose:** Main packet editor action engine: parses `pedit [ex] munge ...`, packs keys, and prints keys.
- **Important symbols/config:** dynamic kind loader `get_pedit_kind()`, packers `pack_key{8,16,32}`, `pack_mac`, `pack_ipv6`, `parse_cmd()`, `parse_munge()`, extended attrs `TCA_PEDIT_KEYS_EX`.
- **Dependencies:** `m_pedit.h`, per-header plugins (`p_*.c` via symbol `p_pedit_<id>`), `dlopen/dlsym`.
- **Integration role:** Central dispatcher translating high-level field edits into legacy/extended `tc_pedit_key` arrays.
- **Risks:** Bit/endianness complexity (file TODO notes endian concerns); non-extended mode only supports `set`; dynamic plugin fallback silently creates nop parser entry.
- **Study notes:** Extended mode is essential for header-typed edits and non-`set` commands (`add`, `decrement`).

### `sources/base-system/iproute2/tc/m_pedit.h`
- **Purpose:** Type and API definitions for pedit core and plugins.
- **Important symbols/config:** `MAX_OFFS`, type tags (`TIPV4/TIPV6/TMAC/...`), `struct m_pedit_key`, `struct m_pedit_sel`, `struct m_pedit_util`, `parse_cmd()`.
- **Dependencies:** Linux `tc_pedit.h`, tc utils.
- **Integration role:** Shared ABI between `m_pedit.c` and parser plugins (`p_ip.c`, etc.).
- **Risks:** Fixed-size arrays (`MAX_OFFS`) cap number of edits; plugin parsers must honor shared argc/argv mutation contract.
- **Study notes:** `extended` flag controls whether `keys_ex` metadata is emitted and accepted.

### `sources/base-system/iproute2/tc/m_police.c`
- **Purpose:** Parser/printer for policing action (rate/avrate/pps, burst, peakrate, actions).
- **Important symbols/config:** `act_parse_police()`, `tc_police` fill, rtab/ptab generation, attrs `TCA_POLICE_*`, `conform-exceed` dual action parsing.
- **Dependencies:** shaping helpers `tc_calc_rtable_64`, `tc_calc_xmittime/xmitsize`; linklayer/rate parsers.
- **Integration role:** Builds TBF/EWMA/pkts-rate policing config and displays decoded kernel state.
- **Risks:** Many interdependent constraints (`rate` vs `avrate`, `pkts_rate` vs `rate`, `peakrate` needs `mtu`); complex error surface.
- **Study notes:** Supports both standalone parser (`parse_police`) and action-util callback entry.

### `sources/base-system/iproute2/tc/m_sample.c`
- **Purpose:** Parse/print packet sampling action (`sample`).
- **Important symbols/config:** `rate`, `group`, optional `trunc`, `index`; attrs `TCA_SAMPLE_*`.
- **Dependencies:** Linux `tc_sample.h`, action-control defaults.
- **Integration role:** Registers sampling action with optional truncation.
- **Risks:** Print path requires `PARMS`, `RATE`, and `GROUP`; missing attrs fail hard.
- **Study notes:** Allows index-only lookup; otherwise enforces required `rate`+`group`.

### `sources/base-system/iproute2/tc/m_simple.c`
- **Purpose:** Minimal pedagogical action module carrying fixed string payload.
- **Important symbols/config:** `parse_simple()`, `TCA_DEF_DATA`, `SIMP_MAX_DATA` length enforcement.
- **Dependencies:** Linux `tc_defact.h`.
- **Integration role:** Example/skeleton action and functional “simple” action binding.
- **Risks:** Copies fixed `SIMP_MAX_DATA` bytes into netlink regardless string length; relies on kernel-side interpretation.
- **Study notes:** Useful reference for smallest parse/print action pattern.

### `sources/base-system/iproute2/tc/m_skbedit.c`
- **Purpose:** Parse/print skb metadata edits (queue mapping, priority, mark/mask, ptype, inherit dsfield).
- **Important symbols/config:** flag bits `SKBEDIT_F_*`, pure flags attr `TCA_SKBEDIT_FLAGS`, `parse_skbedit()`.
- **Dependencies:** Linux `tc_skbedit.h`, packet type constants.
- **Integration role:** Encodes metadata rewrites into `TCA_SKBEDIT_*` attrs.
- **Risks:** `mark` parsing mutates input token at `/`; mixed 32/64-bit flag attrs could complicate compatibility.
- **Study notes:** Distinguishes value attrs vs boolean behavior flags cleanly.

### `sources/base-system/iproute2/tc/m_skbmod.c`
- **Purpose:** Parse/print L2 skb modifications (set/swap MAC, etype, ECN).
- **Important symbols/config:** `SKBMOD_F_*` flags, attrs `TCA_SKBMOD_*`, `parse_skbmod()`.
- **Dependencies:** Linux `tc_skbmod.h`, MAC parser/formatter.
- **Integration role:** Action module for modifying packet L2 headers.
- **Risks:** Verbose parse-time debug prints to stderr; permissive token flow (`swap`/`set` mostly syntactic).
- **Study notes:** Requires at least one operational flag; index/control handled in common style.

### `sources/base-system/iproute2/tc/m_tunnel_key.c`
- **Purpose:** Parse/print tunnel key set/unset action with tunnel metadata and encapsulation options.
- **Important symbols/config:** helpers `tunnel_key_parse_*`, option parsers for `geneve_opts`, `vxlan_opts`, `erspan_opts`; flags `nocsum`/`nofrag`.
- **Dependencies:** Linux `tc_tunnel_key.h`, address/protocol parsers, nested netlink attr helpers.
- **Integration role:** Converts complex tunnel metadata CLI into nested `TCA_TUNNEL_KEY_*` payloads; symmetric printer decodes them.
- **Risks:** Uses `strtok_r` on input strings (in-place mutation); manual nested parsing for Geneve option lengths is brittle.
- **Study notes:** `set` requires both `src_ip` and `dst_ip`; encapsulation options are mutually represented via nested `ENC_OPTS` subtype.

### `sources/base-system/iproute2/tc/m_vlan.c`
- **Purpose:** Parse/print VLAN action (`pop/push/modify/pop_eth/push_eth`).
- **Important symbols/config:** `action_names[]`, `has_push_attribs()`, attr set for VLAN id/protocol/prio and push_eth MACs.
- **Dependencies:** Linux `tc_vlan.h`, Ethernet protocol and address helpers.
- **Integration role:** Action module mapping CLI VLAN operations to `TCA_VLAN_*`.
- **Risks:** Strict action-first parsing; unsupported protocol rejected late (after parse).
- **Study notes:** `push/modify` require `id`; `push_eth` requires both `dst_mac` and `src_mac`.

### `sources/base-system/iproute2/tc/p_eth.c`
- **Purpose:** `pedit` plugin for Ethernet header field edits.
- **Important symbols/config:** `parse_eth()`, offsets `type=12`, `dst=0`, `src=6`, `p_pedit_eth`.
- **Dependencies:** `m_pedit.h`, extended mode requirement.
- **Integration role:** Loaded by `m_pedit.c` for `eth ...` subgrammar.
- **Risks:** Hard-fails in non-extended mode.
- **Study notes:** Demonstrates plugin contract: set `tkey->htype`, `off`, call `parse_cmd()`.

### `sources/base-system/iproute2/tc/p_icmp.c`
- **Purpose:** Stub `pedit` plugin for ICMP (currently unimplemented).
- **Important symbols/config:** `parse_icmp()` always `-1`; registration `p_pedit_icmp`.
- **Dependencies:** `m_pedit.h`.
- **Integration role:** Reserved plugin ID so `icmp` token resolves but parsing fails.
- **Risks:** User-facing failure if attempting ICMP edits.
- **Study notes:** Explicit gap in feature coverage.

### `sources/base-system/iproute2/tc/p_ip.c`
- **Purpose:** `pedit` plugin for IPv4 (and some legacy transport/ICMP offsets in non-extended mode).
- **Important symbols/config:** `parse_ip()`, numerous field offsets (`src/dst/tos/ttl/protocol/frag bits`), decrement support for `ttl`.
- **Dependencies:** `m_pedit.h`, extended mode semantics.
- **Integration role:** Core field parser for `ip ...` munge clauses.
- **Risks:** Legacy non-extended offsets to L4 fields are disabled in extended mode; comments note TODO/validation debt.
- **Study notes:** Extended mode changes `htype` and narrows accepted field set to true IP-header fields.

### `sources/base-system/iproute2/tc/p_ip6.c`
- **Purpose:** `pedit` plugin for IPv6 header edits.
- **Important symbols/config:** fields `src/dst/flow_lbl/payload_len/nexthdr/hoplimit/traffic_class`; `traffic_class` requires post-pack bit shift fixup.
- **Dependencies:** `m_pedit.h`; extended mode mandatory.
- **Integration role:** Provides IPv6-specific edit semantics for extended pedit.
- **Risks:** Custom mask/value postprocessing for `traffic_class` is subtle and easy to regress.
- **Study notes:** Good example of field crossing nibble boundaries.

### `sources/base-system/iproute2/tc/p_tcp.c`
- **Purpose:** `pedit` plugin for TCP header (`sport`, `dport`, `flags`).
- **Important symbols/config:** fixed offsets 0/2/13, `p_pedit_tcp`.
- **Dependencies:** `m_pedit.h`; extended mode only.
- **Integration role:** Enables TCP field edits via header-typed keys.
- **Risks:** No checksum handling here (kernel behavior must account for updates).
- **Study notes:** Minimal parser, mirrors UDP style.

### `sources/base-system/iproute2/tc/p_udp.c`
- **Purpose:** `pedit` plugin for UDP header (`sport`, `dport`).
- **Important symbols/config:** offsets 0/2, `p_pedit_udp`.
- **Dependencies:** `m_pedit.h`; extended mode only.
- **Integration role:** UDP field edit support for pedit.
- **Risks:** Limited field coverage (no len/checksum edits).
- **Study notes:** Straightforward plugin pattern.

### `sources/base-system/iproute2/tc/q_cake.c`
- **Purpose:** Full parser/printer/xstats for CAKE qdisc and `cake_mq`.
- **Important symbols/config:** preset table (RTT profiles), mode tables (`diffserv_names`, `flowmode_names`), extensive overhead/framing keywords, `cake_print_xstats()` tin stats handling.
- **Dependencies:** CAKE kernel attrs (`TCA_CAKE_*`), rate/time/size helpers, JSON/FP print framework.
- **Integration role:** Userland front-end for CAKE’s rich shaping/AQM configuration and runtime telemetry.
- **Risks:** Large option surface with interaction effects (`raw`/`atm`/overhead presets); parser silently ignores historical `via-ethernet`.
- **Study notes:** Tin stats formatter supports both JSON structured output and legacy tabular FP output.

### `sources/base-system/iproute2/tc/q_cbs.c`
- **Purpose:** Parse/print CBS (Credit Based Shaper) qdisc options.
- **Important symbols/config:** `tc_cbs_qopt` fields `hicredit/locredit/sendslope/idleslope/offload`.
- **Dependencies:** `TCA_CBS_PARMS`.
- **Integration role:** TSN scheduling qdisc configuration endpoint.
- **Risks:** Duplicate detection by nonzero field value can block valid explicit zero in some cases.
- **Study notes:** Very strict option parser; unknown key is fatal.

### `sources/base-system/iproute2/tc/q_choke.c`
- **Purpose:** Parse/print CHOKE qdisc including RED-style parameter derivation and xstats.
- **Important symbols/config:** uses `tc_red_eval_*` helpers, options `limit/bandwidth/min/max/burst/avpkt/probability/ecn`, attrs `TCA_CHOKE_*`.
- **Dependencies:** `tc_red.h`, math library (`pow`).
- **Integration role:** RED-family AQM frontend with CHOKE-specific stats (`matched`, `early`, etc.).
- **Risks:** Computed defaults/derived constants can be non-obvious; rejects invalid min/max relationships.
- **Study notes:** Requires both `bandwidth` and `limit`.

### `sources/base-system/iproute2/tc/q_clsact.c`
- **Purpose:** Minimal no-option qdisc parser/printer for `clsact`.
- **Important symbols/config:** `clsact_parse_opt()` rejects any extra arg; `clsact_print_opt()` no-op.
- **Dependencies:** tc qdisc utility registration.
- **Integration role:** Attach point provider for ingress/egress filters/actions without queueing behavior.
- **Risks:** None significant; intentionally simple.
- **Study notes:** Canonical example of optionless qdisc module.

### `sources/base-system/iproute2/tc/q_codel.c`
- **Purpose:** Parse/print CoDel qdisc options and xstats.
- **Important symbols/config:** options `limit/target/interval/[no]ecn/ce_threshold`; xstats fields (`count`, `ldelay`, `drop_next`, marks).
- **Dependencies:** `TCA_CODEL_*` attrs.
- **Integration role:** User-space interface for CoDel AQM tuning and diagnostics.
- **Risks:** Mixed signed/unsigned handling in `drop_next` display path.
- **Study notes:** `ce_threshold` support indicates modern ECN integration beyond base CoDel knobs.

### `sources/base-system/iproute2/tc/q_drr.c`
- **Purpose:** DRR qdisc parser with class-level `quantum` config and deficit xstats printer.
- **Important symbols/config:** `drr_parse_opt()` (no qdisc options), `drr_parse_class_opt()` (`TCA_DRR_QUANTUM`), `drr_print_xstats()`.
- **Dependencies:** `TCA_DRR_*`.
- **Integration role:** Supports classful DRR setup where per-class quantum is key.
- **Risks:** qdisc-level parser loops without argc decrement in unknown paths avoided by immediate returns; class parser does real work.
- **Study notes:** Understand DRR mainly via class operations, not qdisc root options.

### `sources/base-system/iproute2/tc/q_dualpi2.c`
- **Purpose:** Parser/printer/xstats for `dualpi2` (L4S/classic coupled AQM, RFC9332-aligned).
- **Important symbols/config:** alpha/beta scaling (`ALPHA_BETA_SCALE`), RTT auto-configuration (`max_rtt`/`typical_rtt`), ECN mask modes, overload/drop modes, split GSO.
- **Dependencies:** `TCA_DUALPI2_*` attrs, time/percent helpers, math.
- **Integration role:** Exposes advanced DualPI2 control plane and runtime queue telemetry.
- **Risks:** High parameter coupling and mode interactions; auto-config warnings/errors depend on scaled numeric bounds.
- **Study notes:** Distinguishes C-queue/L-queue credit semantics in stats display.

### `sources/base-system/iproute2/tc/q_etf.c`
- **Purpose:** Parse/print ETF qdisc options (tx-time scheduling).
- **Important symbols/config:** `tc_etf_qopt` fields `clockid`, `delta`, flags `OFFLOAD`, `DEADLINE_MODE`, `SKIP_SOCK_CHECK`.
- **Dependencies:** `TCA_ETF_PARMS`, clock parsing.
- **Integration role:** Configures earliest-txtime-first behavior and hardware offload flags.
- **Risks:** Duplicate-option checks strict; invalid clockid handling explicit.
- **Study notes:** Requires careful clock domain choice (`CLOCK_TAI` typical).

### `sources/base-system/iproute2/tc/q_ets.c`
- **Purpose:** Parse/print ETS qdisc and class options (802.1Qaz).
- **Important symbols/config:** root options `bands`, `strict`, `quanta[]`, `priomap[]`; class option `quantum`.
- **Dependencies:** `TCA_ETS_*` nested attrs, TC priority constants.
- **Integration role:** Maps traffic priorities to ETS bands and bandwidth quantum scheduling.
- **Risks:** Parser state machines (`quanta_mode`/`priomap_mode`) can be error-prone; some manual payload stepping includes explicit padding assumptions.
- **Study notes:** Enforces max bands and priomap bounds; default `nbands` inferred from `nquanta+nstrict`.

### `sources/base-system/iproute2/tc/q_fifo.c`
- **Purpose:** Shared parser/printer for `bfifo`, `pfifo`, `pfifo_head_drop`; exposes `pfifo_fast` print hook.
- **Important symbols/config:** single option `limit`, `tc_fifo_qopt`.
- **Dependencies:** `TCA_OPTIONS` raw struct payload.
- **Integration role:** Basic FIFO queue discipline frontend.
- **Risks:** No validation beyond size parse; module behavior differs by qdisc id (`bfifo` prints bytes vs packets).
- **Study notes:** Minimal module reused by multiple qdisc_util instances.

### `sources/base-system/iproute2/tc/q_fq.c`
- **Purpose:** Parse/print/xstats for Fair Queue (`fq`) qdisc.
- **Important symbols/config:** options include pacing/maxrate/defrate/flow limits, CE threshold, horizon controls, priomap/weights, offload horizon.
- **Dependencies:** `TCA_FQ_*`, tc_prio mapping, time/rate helpers.
- **Integration role:** Userland control for pacing-aware per-flow scheduler and fairness stats.
- **Risks:** Very broad option matrix; signed/unsigned time conversions (`timer_slack`) need range safety.
- **Study notes:** Horizon behavior split between cap vs drop; includes per-band packet/drop counters.

### `sources/base-system/iproute2/tc/q_fq_codel.c`
- **Purpose:** Parse/print/xstats for FQ-CoDel hybrid qdisc.
- **Important symbols/config:** options `limit/flows/quantum/target/interval/[no]ecn/ce_threshold/selector/memory_limit/drop_batch`; xstats for qdisc/class views.
- **Dependencies:** `TCA_FQ_CODEL_*`.
- **Integration role:** Exposes FQ-CoDel tuning and per-flow/class delay/drop telemetry.
- **Risks:** `ce_threshold_selector` parsing mutates token by splitting on `/`; payload truncation handling uses partial copy fallback.
- **Study notes:** Supports selector+mask gating for CE marking by packet header bits.

### `sources/base-system/iproute2/tc/q_fq_pie.c`
- **Purpose:** Parse/print/xstats for FQ-PIE qdisc.
- **Important symbols/config:** options `limit/flows/target/tupdate/alpha/beta/quantum/memory_limit/ecn_prob/[no]ecn/[no]bytemode/[no_]dq_rate_estimator`.
- **Dependencies:** `TCA_FQ_PIE_*`.
- **Integration role:** Flow-queueing plus PIE AQM frontend with configurable control parameters.
- **Risks:** Alpha/beta bounded by hardcoded maxima; `ecn_prob` must be `<100`.
- **Study notes:** Xstats expose queue pressure and marking/drop behavior plus flow list lengths.

