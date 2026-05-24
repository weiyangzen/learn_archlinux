# Research: sources/base-system/iproute2/tc/tc_estimator.c

Source group: `group-003359-258db597639d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/tc/q_gred.c`
- **Purpose:** CLI frontend for GRED qdisc; parses `tc qdisc ... gred` options, computes RED-derived parameters, and prints config/stats per virtual queue (DP/VQ).
- **Important symbols/config:** `init_gred()` for setup mode (`vqs`, `default`, `grio`), `gred_parse_opt()` for per-VQ tuning (`limit/min/max/avpkt/burst/probability/bandwidth`, `ecn/harddrop`), `gred_print_opt()`/`gred_parse_vqs()` for nested VQ dump parsing.
- **Dependencies/integration:** Uses `tc_red_eval_*` helpers from `tc_red.h`; netlink attrs `TCA_GRED_*`; registered via `gred_qdisc_util`.
- **Risks:** Complex nested attribute parsing; relies on payload size checks and DP bounds, but malformed VQ list could still produce partial/continued parsing with warnings.
- **Study notes:** GRED reuses RED math but wraps it in multi-DP structures (`tc_gred_sopt`, `tc_gred_qopt`) and optional per-VQ runtime stats.

### `sources/base-system/iproute2/tc/q_hfsc.c`
- **Purpose:** HFSC qdisc/class parser/printer, including service-curve grammar.
- **Important symbols/config:** `hfsc_parse_opt()` for qdisc `default`; `hfsc_parse_class_opt()` for `rt/ls/sc/ul`; `hfsc_get_sc{1,2}` parse two SC syntaxes (`m1/d/m2` and `umax/dmax/rate`); `hfsc_print_sc()`.
- **Dependencies/integration:** Uses time/rate conversion helpers (`get_rate`, `get_percent_rate`, `tc_core_time2ktime`); netlink attrs `TCA_HFSC_*`; hooked by `hfsc_qdisc_util`.
- **Risks:** `ul` without `ls` explicitly rejected; curve math depends on `ceil()` and can be unintuitive around boundary conditions.
- **Study notes:** Good reference for dual-format CLI parsing with fallback attempts (`hfsc_get_sc1` then `hfsc_get_sc2`).

### `sources/base-system/iproute2/tc/q_hhf.c`
- **Purpose:** Parser/printer for HHF (Heavy-Hitter Filter) qdisc options and xstats.
- **Important symbols/config:** Options include `limit`, `quantum`, `hh_limit`, `reset_timeout`, `admit_bytes`, `evict_timeout`, `non_hh_weight`; printed via `TCA_HHF_*`.
- **Dependencies/integration:** Netlink nested options and `tc_hhf_xstats`; registered as `hhf_qdisc_util`.
- **Risks:** Many options are optional and silently omitted if zero; behavior then falls back to kernel defaults.
- **Study notes:** Straightforward attribute passthrough module; useful baseline for minimal qdisc frontend style.

### `sources/base-system/iproute2/tc/q_htb.c`
- **Purpose:** HTB qdisc/class frontend with full rate-table and burst/ceil handling.
- **Important symbols/config:** Version guard `HTB_TC_VER`; qdisc globals (`r2q`, `default`, `direct_qlen`, `offload`), class options (`rate/ceil/burst/cburst/quantum/prio/mpu/overhead/linklayer`), 64-bit rate attrs `TCA_HTB_{RATE64,CEIL64}`.
- **Dependencies/integration:** Heavy use of `tc_core` math (`tc_calc_rtable`, `tc_calc_xmittime`); netlink attrs `TCA_HTB_*`; one printer reused for class/qdisc.
- **Risks:** Many derived defaults (buffer/cbuffer) depend on `get_hz()` and may surprise users; mixed 32/64-bit rate fallback requires careful interpretation.
- **Study notes:** Canonical token-bucket class parser with backward-compat compatibility for old kernel attr layouts.

### `sources/base-system/iproute2/tc/q_ingress.c`
- **Purpose:** Minimal parser/printer for ingress qdisc.
- **Important symbols/config:** Accepts optional `handle` token but ignores value; `ingress_print_opt()` prints separator only.
- **Dependencies/integration:** Registered as `ingress_qdisc_util`; used by `tc_qdisc.c` special ingress handling.
- **Risks:** Intentionally sparse; user-provided extra options are mostly rejected.
- **Study notes:** Legacy/simple qdisc stub; most ingress semantics are controlled by parent/handle in `tc_qdisc.c`.

### `sources/base-system/iproute2/tc/q_mqprio.c`
- **Purpose:** MQPRIO parser/printer including traffic-class maps, queue ranges, FP entries, mode/shaper, and per-TC min/max rates.
- **Important symbols/config:** `tc_mqprio_qopt` base + nested attrs `TCA_MQPRIO_MODE/SHAPER/MIN_RATE64/MAX_RATE64/TC_ENTRY`; `flags` tracks which optional attrs to send.
- **Dependencies/integration:** Uses rate parsers, netlink nested parsing, and prints arrays in JSON/text; `mqprio_qdisc_util` registration.
- **Risks:** Parsing of variable-length arrays depends on argument ordering/count; partial/incomplete rate lists can error late.
- **Study notes:** Good example of mixed fixed struct + extensible nested attr model.

### `sources/base-system/iproute2/tc/q_multiq.c`
- **Purpose:** Minimal multiq qdisc frontend.
- **Important symbols/config:** No runtime options beyond `help`; prints `bands/max_bands`.
- **Dependencies/integration:** Uses `tc_multiq_qopt`; registered in `multiq_qdisc_util`.
- **Risks:** Optionless parser means unexpected args fail hard.
- **Study notes:** Very small wrapper around kernel defaults/state dump.

### `sources/base-system/iproute2/tc/q_netem.c`
- **Purpose:** Large netem frontend for delay/loss/corrupt/duplicate/reorder/rate/slot models, distribution loading, and rich printing.
- **Important symbols/config:** Helpers for percent/time dual-format printing; `get_distribution()` reads `*.dist` files from `get_tc_lib()`; supports loss models (`random`, `state`, `gemodel`), `seed`, `ecn`, `slot` distributions, `rate64`.
- **Dependencies/integration:** `tc_common.h`, many `TCA_NETEM_*` attrs and nested `NETEM_LOSS_*`; registered via `netem_qdisc_util`.
- **Risks:** Complex argument state machine; several cross-option constraints (`reorder` requires delay, `ecn` requires loss model, distribution requires delay+jitter).
- **Study notes:** Best file here for understanding advanced CLI-to-netlink encoding patterns and compatibility handling.

### `sources/base-system/iproute2/tc/q_pie.c`
- **Purpose:** PIE AQM qdisc parser/printer with optional behavior toggles and xstats.
- **Important symbols/config:** `limit`, `target`, `tupdate`, `alpha/beta` (bounded by `ALPHA_MAX/BETA_MAX`), toggles `ecn`, `bytemode`, `dq_rate_estimator`.
- **Dependencies/integration:** `TCA_PIE_*` attrs and `tc_pie_xstats`; `pie_qdisc_util`.
- **Risks:** Boolean toggles are tri-state in parser (`-1` unset), so omitted options preserve kernel defaults.
- **Study notes:** Clean pattern for options that may be explicitly enabled/disabled.

### `sources/base-system/iproute2/tc/q_plug.c`
- **Purpose:** Parser for plug scheduler control actions (`block`, `release`, `release_indefinite`, `limit`).
- **Important symbols/config:** `tc_plug_qopt.action` set to `TCQ_PLUG_*`; `limit` parsed as size.
- **Dependencies/integration:** Sends only `TCA_OPTIONS`; print side is dummy because kernel lacks dump op.
- **Risks:** No readback/verification from kernel dump path.
- **Study notes:** Primarily command-trigger interface rather than persistent config visualization.

### `sources/base-system/iproute2/tc/q_prio.c`
- **Purpose:** PRIO qdisc parser/printer for band count, priomap, and optional multiqueue marker.
- **Important symbols/config:** Default `tc_prio_qopt` priomap; parser supports `bands`, `priomap`, `multiqueue`; printer uses compat nested parser.
- **Dependencies/integration:** Uses deprecated/compat attrs (`TCA_PRIO_MQ`); `prio_qdisc_util`.
- **Risks:** Priomap validation depends on already parsed `bands`; ordering mistakes can fail.
- **Study notes:** Demonstrates backward-compatible parsing (`parse_rtattr_nested_compat`).

### `sources/base-system/iproute2/tc/q_qfq.c`
- **Purpose:** QFQ qdisc/class frontend.
- **Important symbols/config:** Qdisc has no options; class supports `weight` and `maxpkt` (`TCA_QFQ_WEIGHT`, `TCA_QFQ_LMAX`).
- **Dependencies/integration:** Netlink nesting for class attrs; registered as `qfq_qdisc_util`.
- **Risks:** Sparse validation beyond numeric parse.
- **Study notes:** Small classful qdisc example with shared print function for qdisc/class opts.

### `sources/base-system/iproute2/tc/q_red.c`
- **Purpose:** RED qdisc parser/printer with RED math setup and qevent block integration.
- **Important symbols/config:** Options `limit/min/max/avpkt/burst/probability/bandwidth`, flags in `nla_bitfield32` (`ECN/HARDDROP/NODROP/ADAPTATIVE`), qevents `early_drop`/`mark`.
- **Dependencies/integration:** Uses `tc_red_eval_*`, `tc_red_print_flags`, and `tc_qevent.*`; registers `has_block` callback for block discovery.
- **Risks:** Typo compatibility (`adaptative` accepted); incorrect probability/burst combinations fail late after derived math checks.
- **Study notes:** Key integration point between AQM config and shared qevent block mechanism.

### `sources/base-system/iproute2/tc/q_sfb.c`
- **Purpose:** SFB qdisc parser/printer and xstats output.
- **Important symbols/config:** Defaults for rehash/warmup/penalty/increment/decrement; `get_prob()` converts float [0..1] into `SFB_MAX_PROB` scale.
- **Dependencies/integration:** Uses `TCA_SFB_PARMS` and `tc_sfb_xstats`; `sfb_qdisc_util`.
- **Risks:** Time units are stored in ms-like integer fields and multiplied for display; easy to misread if unfamiliar.
- **Study notes:** Good for understanding fixed-point probability fields exposed as floats in CLI.

### `sources/base-system/iproute2/tc/q_sfq.c`
- **Purpose:** SFQ parser/printer with optional RED-in-SFQ extension.
- **Important symbols/config:** Base SFQ opts (`limit`, `quantum`, `perturb`, `divisor`, `flows`, `depth`, `headdrop`) plus RED-like flow opts (`redflowlimit/min/max/avpkt/burst/probability/ecn/harddrop`).
- **Dependencies/integration:** Calls `tc_red_eval_*` and `tc_red_print_flags`; uses `tc_sfq_qopt_v1`.
- **Risks:** Dual-mode parser (`ok` vs `red`) can hide missing required RED field until late (`redflowlimit`).
- **Study notes:** Illustrates feature layering: classic SFQ plus optional AQM behavior in same option struct.

### `sources/base-system/iproute2/tc/q_skbprio.c`
- **Purpose:** SKBPRIO qdisc parser/printer.
- **Important symbols/config:** Single option `limit`.
- **Dependencies/integration:** Uses `tc_skbprio_qopt`; `skbprio_qdisc_util`.
- **Risks:** Minimal validation beyond numeric parsing.
- **Study notes:** Another small single-parameter qdisc adapter.

### `sources/base-system/iproute2/tc/q_taprio.c`
- **Purpose:** TAPRIO parser/printer for time-aware scheduling (TSN), including schedule entries and per-TC attributes.
- **Important symbols/config:** `sched-entry <cmd> <mask> <interval>`, `base-time`, `cycle-time`, `clockid`, `flags`, `txtime-delay`, `fp`, `max-sdu`; `entry_cmd_to_str()/str_to_entry_cmd()`.
- **Dependencies/integration:** Uses `list.h` for temporary schedule list, `tc_mqprio_qopt` for TC map/queues; nested attrs `TCA_TAPRIO_ATTR_*`; xstats printer for offload stats.
- **Risks:** Allocated `sched_entry` nodes are not explicitly freed after message build in this file; usually short-lived CLI process, but notable.
- **Study notes:** Rich example of building/printing nested repeated attributes and admin/current schedule views.

### `sources/base-system/iproute2/tc/q_tbf.c`
- **Purpose:** TBF qdisc parser/printer with mandatory rate/burst and limit-or-latency model.
- **Important symbols/config:** Enforces `rate` + `burst`, and either `limit` or `latency`; optional `peakrate` requires `mtu`; supports `overhead/linklayer`, 64-bit rate attrs.
- **Dependencies/integration:** Uses `tc_calc_rtable`, `tc_calc_xmittime`, `tc_calc_xmitsize`; attrs `TCA_TBF_*`; registered as `tbf_qdisc_util`.
- **Risks:** Multiple derived values (limit from latency, xmit ticks) depend on kernel timing constants and can be non-intuitive.
- **Study notes:** Strong validation pattern: accumulates user-facing errors before aborting.

### `sources/base-system/iproute2/tc/static-syms.c`
- **Purpose:** Static-link fallback shim for symbol lookup when dynamic loading isn’t used.
- **Important symbols/config:** `_dlsym(const char *sym)` includes generated `static-syms.h` mapping table.
- **Dependencies/integration:** Pairs with custom `dlfcn.h` wrapper used by tc modules.
- **Risks:** Symbol map completeness depends on generated header; missing entries return `NULL`.
- **Study notes:** Build-system-dependent compatibility path for environments without runtime `.so` loading.

### `sources/base-system/iproute2/tc/tc.c`
- **Purpose:** Main `tc` frontend: global options, object dispatch, dynamic qdisc/filter loader, batch mode.
- **Important symbols/config:** Global flags (`show_stats`, `json`, `brief`, etc.), `get_qdisc_kind()/get_filter_kind()` dynamic resolution (`q_*.so`, `f_*.so`), fallback no-op parsers for unknown kinds.
- **Dependencies/integration:** Calls `do_qdisc/do_class/do_filter/...`; uses `rtnl_open`, `tc_core_init`, `netns_switch`, class-name DB initialization.
- **Risks:** Unknown module fallback allows command continuation but with reduced parse fidelity; can mask missing plugin/module installation.
- **Study notes:** Central orchestrator; understanding this file explains overall tc CLI control flow.

### `sources/base-system/iproute2/tc/tc_class.c`
- **Purpose:** Implements `tc class` add/change/delete/show and graph rendering mode.
- **Important symbols/config:** `tc_class_modify()`, `tc_class_list()`, `print_class()`, graph structures (`graph_node`) and ASCII tree rendering.
- **Dependencies/integration:** Uses qdisc kind loader for class-specific parse/print (`parse_copt/print_copt`), rtnetlink dump/talk, stats helpers.
- **Risks:** Graph mode stores node payload copies; memory management relies on traversal cleanup and can be fragile if aborted early.
- **Study notes:** Demonstrates classful qdisc abstraction boundary: generic class command delegates option semantics to qdisc modules.

### `sources/base-system/iproute2/tc/tc_common.h`
- **Purpose:** Shared declarations/constants for tc subcommands.
- **Important symbols/config:** `TCA_BUF_MAX`, extern globals (`rth`, `show_graph`, `use_names`), command and print function prototypes.
- **Dependencies/integration:** Included by most tc command files.
- **Risks:** Minimal; mainly contract consistency.
- **Study notes:** Quick map of tc command entrypoints and common utilities.

### `sources/base-system/iproute2/tc/tc_core.c`
- **Purpose:** Core timing/rate math used across qdiscs (ticks, ktime conversions, rate/size tables).
- **Important symbols/config:** `tc_core_init()` reads `/proc/net/psched`; `tc_calc_xmittime`, `tc_calc_xmitsize`, `tc_calc_rtable(_64)`, `tc_calc_size_table`; linklayer adjust for ATM.
- **Dependencies/integration:** Used heavily by HTB/TBF/RED/HFSC and others.
- **Risks:** Precision/rounding (double + ceil) and kernel clock assumptions can affect computed burst/latency behavior.
- **Study notes:** Foundational file for understanding how human-readable rates/sizes become kernel tick-based parameters.

### `sources/base-system/iproute2/tc/tc_core.h`
- **Purpose:** Header for tc core math/types.
- **Important symbols/config:** `enum link_layer`, conversion/table function declarations, `tc_core_init()`.
- **Dependencies/integration:** Included by parsers/printers needing rate-table or time conversion logic.
- **Risks:** Declares externs (`g_rth`, `is_batch_mode`) that must match actual definitions elsewhere.
- **Study notes:** Reference for available core conversion APIs.

### `sources/base-system/iproute2/tc/tc_estimator.c`
- **Purpose:** Computes kernel estimator parameters (`interval`, `ewma_log`) from requested averaging constants.
- **Important symbols/config:** `tc_setup_estimator()` iterative search over bounded ranges.
- **Dependencies/integration:** Used by class/qdisc/filter command paths when `estimator` option is present.
- **Risks:** Returns `-1` for out-of-range combinations; caller must handle.
- **Study notes:** Compact implementation of EWMA parameter fitting.

### `sources/base-system/iproute2/tc/tc_exec.c`
- **Purpose:** Implements `tc exec` plugin dispatch.
- **Important symbols/config:** Dynamic loader `get_exec_kind()` for `e_*.so`, fallback parser for unknown exec type.
- **Dependencies/integration:** Mirrors qdisc/filter plugin discovery pattern from `tc.c`.
- **Risks:** Unknown exec kinds degrade to parse-noeopt behavior rather than hard module error.
- **Study notes:** Extensibility point for non-qdisc/filter subcommands.

### `sources/base-system/iproute2/tc/tc_filter.c`
- **Purpose:** Implements `tc filter` and `tc chain` CRUD/show/get paths and printing.
- **Important symbols/config:** `tc_filter_modify/get/list`, parsing of `dev|block`, parent (`root/ingress/egress`), `protocol/pref/chain/handle`, estimator; `print_filter()` decodes attributes and stats.
- **Dependencies/integration:** Uses dynamic `filter_util` modules, rtnetlink, protocol name mapping, qdisc block existence checks.
- **Risks:** Many mutually exclusive argument rules; easy user errors; command must balance block vs dev semantics carefully.
- **Study notes:** Core classifier control plane; essential for understanding tc’s object model beyond qdiscs.

### `sources/base-system/iproute2/tc/tc_monitor.c`
- **Purpose:** `tc monitor` event listener/replayer for TC rtnetlink groups.
- **Important symbols/config:** `accept_tcmsg()` routes message types to print handlers; optional `file` replay mode.
- **Dependencies/integration:** Shares printers from qdisc/class/filter/action modules.
- **Risks:** Unknown message types only logged generically.
- **Study notes:** Good path to inspect live control-plane changes and validate emitted events.

### `sources/base-system/iproute2/tc/tc_qdisc.c`
- **Purpose:** Implements `tc qdisc` modify/list/show/delete and qdisc block existence scanning.
- **Important symbols/config:** `tc_qdisc_modify()` handles common args (`dev/handle/root/parent/ingress/clsact/stab/ingress_block/egress_block`) then delegates to qdisc parser; `print_qdisc()`/`tc_qdisc_list()`.
- **Dependencies/integration:** Uses qdisc plugin API (`qdisc_util`), size-table parsing (`tc_stab`), stats/xstats printing, and block checks via `has_block`.
- **Risks:** Special-casing ingress/clsact alters handle/parent automatically; misunderstanding this can confuse users.
- **Study notes:** Main bridge between generic qdisc command syntax and per-qdisc modules.

### `sources/base-system/iproute2/tc/tc_qevent.c`
- **Purpose:** Shared framework for qevent parsing/read/print/dump (currently plain `block` form).
- **Important symbols/config:** `qevents_init/read/print/dump/have_block`, `qevent_parse_plain()` and helpers for block index.
- **Dependencies/integration:** Consumed by qdiscs like RED to attach qevents to blocks.
- **Risks:** Duplicate qevent/block declarations are rejected; parser mutates argc/argv state and must be used carefully.
- **Study notes:** Reusable pattern for extending qdisc event hooks without duplicating boilerplate.

### `sources/base-system/iproute2/tc/tc_qevent.h`
- **Purpose:** Type and macro definitions for qevent framework.
- **Important symbols/config:** `struct qevent_util`, `QEVENT(...)` macro wiring parser/reader/printer/dumper callbacks, `qevent_plain`.
- **Dependencies/integration:** Included by qdisc modules implementing qevent support.
- **Risks:** Callback/data-size mismatches would be compile-time subtle and runtime unsafe.
- **Study notes:** Declarative mechanism for adding new qevent types.

### `sources/base-system/iproute2/tc/tc_red.c`
- **Purpose:** RED math and flag-print helpers reused by RED/GRED/SFQ modules.
- **Important symbols/config:** `tc_red_eval_P`, `tc_red_eval_ewma`, `tc_red_eval_idle_damping`, `tc_red_print_flags`.
- **Dependencies/integration:** Depends on `tc_core` for xmit-time; called by multiple qdisc parsers.
- **Risks:** Parameter ranges can produce `-1` failures; callers need robust defaults/error messages.
- **Study notes:** Centralizes RED algorithm parameterization to keep CLI modules consistent.

### `sources/base-system/iproute2/tc/tc_red.h`
- **Purpose:** Public declarations for RED helper routines.
- **Important symbols/config:** Prototypes for eval and flag-print APIs.
- **Dependencies/integration:** Included by RED-family qdisc frontends.
- **Risks:** None beyond standard header/API consistency.
- **Study notes:** Small but critical shared interface.

### `sources/base-system/iproute2/tc/tc_stab.c`
- **Purpose:** Parses/prints `stab` size-table options and computes whether table setup is needed.
- **Important symbols/config:** `parse_size_table()`, `check_size_table_opts()`, `print_size_table()`; supports `mtu/tsize/mpu/overhead/linklayer`.
- **Dependencies/integration:** Uses `tc_calc_size_table` in `tc_core`; invoked from `tc_qdisc_modify`.
- **Risks:** Option parser consumes variable args; malformed sequences can leave confusing remaining argv state.
- **Study notes:** Important for accurate shaping on links with non-Ethernet framing overheads.

### `sources/base-system/iproute2/tc/tc_util.c`
- **Purpose:** Large common utility layer for tc parsing/printing: handles, class names, percent/rate conversions, action control parsing, stats formatting, linklayer/clock helpers.
- **Important symbols/config:** `get_tc_lib`, `get_qdisc_handle/get_tc_classid`, percent-rate via device speed, `parse_action_control*`, `print_tcstats_attr`, `get_clockid`.
- **Dependencies/integration:** Used across virtually all tc command/modules; interacts with names DB and device properties.
- **Risks:** Some helpers depend on external runtime state (`dev` speed sysfs, names DB presence, globals like `use_names`).
- **Study notes:** Core shared behavior and formatting semantics live here; changes have broad CLI impact.

### `sources/base-system/iproute2/tc/tc_util.h`
- **Purpose:** Central public API for tc module/plugin interfaces and shared helpers.
- **Important symbols/config:** `qdisc_util/filter_util/action_util/exec_util` structs define plugin contracts; declares parsing/printing helpers and globals.
- **Dependencies/integration:** Included by all qdisc/filter/action/exec modules and command frontends.
- **Risks:** ABI-like struct contract; field/order changes would break dynamically loaded modules.
- **Study notes:** Best single header to understand tc module extensibility model.

