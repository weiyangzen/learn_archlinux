# Research: sources/base-system/systemd/src/network/tc/fq-codel.c

Source group: `group-008749-ffeb6663d7fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/network/tc/cake.c`
- **Purpose:** Implements CAKE qdisc config parsing, default init, and rtnetlink message encoding.
- **Key symbols/config:** `cake_init()`, `cake_fill_message()`, `config_parse_cake_*()` family, enum string tables (`compensation`, `flow isolation`, `preset`, `ack_filter`), `cake_vtable`.
- **Dependencies/integration:** Uses `qdisc_new_static(QDISC_KIND_CAKE, ...)`, `sd_netlink_message_*`, `parse_size/parse_sec/parse_tristate`, Linux `TCA_CAKE_*` attrs.
- **Risks:** Multiple sentinel styles (`0`, `-1`, `_INVALID`) are easy to misuse; `UseRawPacketSize` maps to flag-like attr with value `0`; unit conversions (`bit/s -> byte/s`, usec-u32 bounds) are subtle.
- **Study notes:** Good reference for “rich qdisc parser + enum lookup + selective netlink attrs” pattern.

### `sources/base-system/systemd/src/network/tc/cake.h`
- **Purpose:** CAKE type model and parser API.
- **Key symbols/config:** `CommonApplicationsKeptEnhanced` struct, CAKE enums mirroring kernel constants, `DEFINE_QDISC_CAST(CAKE, ...)`, parser prototypes.
- **Dependencies/integration:** Bridges networkd config values to Linux `pkt_sched` CAKE constants.
- **Risks:** Field semantics depend on sentinel conventions defined in `cake.c`.
- **Study notes:** Header documents all CAKE tunables in one place.

### `sources/base-system/systemd/src/network/tc/codel.c`
- **Purpose:** CoDel qdisc defaults, netlink serialization, and parser helpers.
- **Key symbols/config:** `controlled_delay_init()`, `controlled_delay_fill_message()`, `config_parse_codel_u32/usec/bool()`, `codel_vtable`.
- **Dependencies/integration:** `QDISC_KIND_CODEL`, `TCA_CODEL_*` attrs, `parse_sec`, `parse_tristate`.
- **Risks:** Empty `CEThresholdSec` resets to `USEC_INFINITY` (special sentinel) unlike other fields resetting to `0`.
- **Study notes:** Minimal AQM implementation template.

### `sources/base-system/systemd/src/network/tc/codel.h`
- **Purpose:** CoDel data model and parser declarations.
- **Key symbols/config:** `ControlledDelay` fields (`packet_limit`, `interval`, `target`, `ce_threshold`, `ecn`), `CODEL()` cast macro.
- **Dependencies/integration:** Consumed by parser + fill_message path in `codel.c`.
- **Risks:** `ecn` uses tristate int, not bool.
- **Study notes:** Compare with `fq-codel.h` for extended feature set.

### `sources/base-system/systemd/src/network/tc/drr.c`
- **Purpose:** DRR qdisc vtable + DRR class netlink encoding/parser.
- **Key symbols/config:** `drr_vtable`, `drr_class_fill_message()`, `config_parse_drr_size()`, `drr_tclass_vtable`.
- **Dependencies/integration:** QDisc kind is mostly marker; effective tuning is in TClass (`TCA_DRR_QUANTUM`).
- **Risks:** `quantum` silently optional (`0` means omit); class creation fails if wrong section kind.
- **Study notes:** Example where qdisc has little config but class carries behavior.

### `sources/base-system/systemd/src/network/tc/drr.h`
- **Purpose:** DRR qdisc/class types and parser prototype.
- **Key symbols/config:** `DeficitRoundRobinScheduler`, `DeficitRoundRobinSchedulerClass { quantum }`, cast macros.
- **Dependencies/integration:** Connected via `drr_vtable` + `drr_tclass_vtable`.
- **Risks:** Requires correct class attachment elsewhere (`Parent=`, `ClassId=`).
- **Study notes:** Shows split between qdisc identity and class parameters.

### `sources/base-system/systemd/src/network/tc/ets.c`
- **Purpose:** ETS qdisc parsing, encoding, and semantic validation.
- **Key symbols/config:** `enhanced_transmission_selection_fill_message()`, parsers for `Bands/StrictBands/Quanta/PriorityMap`, `enhanced_transmission_selection_verify()`, `ets_vtable`.
- **Dependencies/integration:** Uses nested netlink containers (`TCA_ETS_QUANTA`, `TCA_ETS_PRIOMAP`) and `extract_first_word()` tokenization.
- **Risks:** Cross-field constraints (`n_bands >= n_strict + n_quanta`, prio entries in range) enforced only in verify; invalid list entries are partially ignored while parsing continues.
- **Study notes:** Best file here for list-style config parsing and post-parse consistency checks.

### `sources/base-system/systemd/src/network/tc/ets.h`
- **Purpose:** ETS structure and parser API.
- **Key symbols/config:** `EnhancedTransmissionSelection` arrays (`quanta`, `prio`) plus counts.
- **Dependencies/integration:** Array limits bound by kernel constants (`TCQ_ETS_MAX_BANDS`, `TC_PRIO_MAX`).
- **Risks:** Count/array coherence depends on parser and verify logic.
- **Study notes:** Useful for understanding fixed-size kernel ABI-backed payload layouts.

### `sources/base-system/systemd/src/network/tc/fifo.c`
- **Purpose:** PFIFO/BFIFO/PFIFO_HEAD_DROP parsing and option serialization.
- **Key symbols/config:** `fifo_fill_message()`, `config_parse_pfifo_size()`, `config_parse_bfifo_size()`, four vtables.
- **Dependencies/integration:** Encodes `struct tc_fifo_qopt`; parser dispatch uses `qdisc->kind`.
- **Risks:** Units differ (`pfifo` packets vs `bfifo` bytes); `pfifo_fast` has no fill handler (kernel defaults).
- **Study notes:** Good example of one shared struct used by multiple qdisc kinds.

### `sources/base-system/systemd/src/network/tc/fifo.h`
- **Purpose:** FIFO type aliases and vtable declarations.
- **Key symbols/config:** `FirstInFirstOut { limit }`, cast macros for four kinds.
- **Dependencies/integration:** Same struct reused for multiple fifo-like qdiscs.
- **Risks:** Semantic meaning of `limit` depends on kind.
- **Study notes:** Minimal wrapper header.

### `sources/base-system/systemd/src/network/tc/fq-codel.c`
- **Purpose:** FQ-CoDel defaults, serialization, and parsing.
- **Key symbols/config:** `fair_queueing_controlled_delay_init()`, `fair_queueing_controlled_delay_fill_message()`, parse helpers for u32/usec/bool/size, `fq_codel_vtable`.
- **Dependencies/integration:** `TCA_FQ_CODEL_*` attrs; size aliases (`MemoryLimitBytes`/`MemoryLimit`, `QuantumBytes`/`Quantum`).
- **Risks:** Distinct sentinels (`memory_limit=UINT32_MAX`, `ce_threshold=USEC_INFINITY`) require careful reset behavior.
- **Study notes:** Strong reference for mixed integer/time/size option families.

### `sources/base-system/systemd/src/network/tc/fq-codel.h`
- **Purpose:** FQ-CoDel state model and parser API.
- **Key symbols/config:** `FairQueueingControlledDelay` with packet/flow/quantum/memory/time/ECN fields.
- **Dependencies/integration:** Mirrors kernel fq_codel option set.
- **Risks:** Multiple optional fields can produce sparse netlink payloads.
- **Study notes:** Compare with plain `fq.h` and `codel.h` to see combined design.

### `sources/base-system/systemd/src/network/tc/fq-pie.c`
- **Purpose:** Minimal FQ-PIE support (packet limit only).
- **Key symbols/config:** `fq_pie_fill_message()`, `config_parse_fq_pie_packet_limit()`, `fq_pie_vtable`.
- **Dependencies/integration:** Uses `TCA_FQ_PIE_LIMIT`.
- **Risks:** Only one tunable is exposed; parser rejects `0`.
- **Study notes:** Straightforward single-parameter qdisc implementation.

### `sources/base-system/systemd/src/network/tc/fq-pie.h`
- **Purpose:** FQ-PIE type + parser declaration.
- **Key symbols/config:** `FlowQueuePIE { packet_limit }`, `FQ_PIE()` cast.
- **Dependencies/integration:** Bound to `fq_pie_vtable`.
- **Risks:** No advanced fq_pie knobs represented.
- **Study notes:** Minimal model.

### `sources/base-system/systemd/src/network/tc/fq.c`
- **Purpose:** Fair Queueing qdisc parsing, defaults, and netlink encoding.
- **Key symbols/config:** `fair_queueing_init()`, `fair_queueing_fill_message()`, parsers (`u32`, `size`, `bool`, `usec`, `max_rate`), `fq_vtable`.
- **Dependencies/integration:** `TCA_FQ_*` attrs; `log2u()` for `buckets` to `TCA_FQ_BUCKETS_LOG`.
- **Risks:** Potentially confusing `config_parse_fq_bool()` pattern (`parse_tristate` then assigns `fq->pacing = r`); rate and size conversions are easy to misread.
- **Study notes:** Good case for config alias handling (`QuantumBytes`/`Quantum` etc.) and dynamic attr transforms.

### `sources/base-system/systemd/src/network/tc/fq.h`
- **Purpose:** FQ field definitions and parser prototypes.
- **Key symbols/config:** `FairQueueing` includes limits, quanta, rate, hash buckets, pacing, CE threshold.
- **Dependencies/integration:** Coupled to `fq.c` fill/parser behavior.
- **Risks:** `pacing` tristate and CE threshold sentinel need consistent handling.
- **Study notes:** Central schema for FQ knobs.

### `sources/base-system/systemd/src/network/tc/gred.c`
- **Purpose:** GRED qdisc defaults, parser, verify, and netlink message composition.
- **Key symbols/config:** `generic_random_early_detection_init()`, `*_fill_message()`, `config_parse_gred_u32/bool()`, verify default queue bounds, `gred_vtable`.
- **Dependencies/integration:** Encodes `tc_gred_sopt` in `TCA_GRED_DPS`.
- **Risks:** `config_parse_gred_u32()` logs when `v > MAX_DPs` but still assigns value (likely robustness issue).
- **Study notes:** Includes explicit verify hook plus parser-stage warnings.

### `sources/base-system/systemd/src/network/tc/gred.h`
- **Purpose:** GRED state container + parser API.
- **Key symbols/config:** `GenericRandomEarlyDetection { virtual_queues, default_virtual_queue, grio }`.
- **Dependencies/integration:** Used by `gred.c` verify/fill.
- **Risks:** Invalid `virtual_queues` can propagate unless filtered earlier.
- **Study notes:** Compact qdisc schema.

### `sources/base-system/systemd/src/network/tc/hhf.c`
- **Purpose:** HHF qdisc serialization and packet-limit parser.
- **Key symbols/config:** `heavy_hitter_filter_fill_message()`, `config_parse_hhf_packet_limit()`, `hhf_vtable`.
- **Dependencies/integration:** `TCA_HHF_BACKLOG_LIMIT`.
- **Risks:** No extra validation beyond numeric parse.
- **Study notes:** Another single-field qdisc implementation.

### `sources/base-system/systemd/src/network/tc/hhf.h`
- **Purpose:** HHF type definition and parser prototype.
- **Key symbols/config:** `HeavyHitterFilter { packet_limit }`.
- **Dependencies/integration:** Bound to HHF vtable in parser/registry.
- **Risks:** None beyond config range policy (not enforced here).
- **Study notes:** Minimal header.

### `sources/base-system/systemd/src/network/tc/htb.c`
- **Purpose:** HTB qdisc + HTB class parsing, defaults, verify, and full netlink payload construction.
- **Key symbols/config:** qdisc side `hierarchy_token_bucket_*`; class side includes rate/ceil/buffer math, `tc_fill_ratespec_and_table()`, `tc_transmit_time()`, `htb_tclass_vtable`.
- **Dependencies/integration:** Strongly tied to `tc-util.c`; reads scheduler HZ via `tc_init()` during class verify.
- **Risks:** Many interdependent fields (`Rate`, `CeilRate`, `Buffer`, `MTU`, `Overhead`); defaults are computed and can hide misconfiguration; rate64 fallback logic is important for >32-bit rates.
- **Study notes:** Most complex classful shaper path in this set; key file for understanding tc table/buffer derivation.

### `sources/base-system/systemd/src/network/tc/htb.h`
- **Purpose:** HTB qdisc/class schemas and parser declarations.
- **Key symbols/config:** `HierarchyTokenBucket`, `HierarchyTokenBucketClass` (priority/quantum/mtu/overhead/rates/buffers), cast macros.
- **Dependencies/integration:** Feeds qdisc + tclass framework simultaneously.
- **Risks:** Header does not encode constraints; must rely on `htb.c` verify path.
- **Study notes:** Canonical classful model with both qdisc and class structs.

### `sources/base-system/systemd/src/network/tc/mq.c`
- **Purpose:** Registers MQ qdisc kind with no custom options.
- **Key symbols/config:** `mq_vtable` only.
- **Dependencies/integration:** Works as marker qdisc via generic qdisc pipeline.
- **Risks:** No per-option parser/verify.
- **Study notes:** Simplest possible qdisc integration.

### `sources/base-system/systemd/src/network/tc/mq.h`
- **Purpose:** MQ struct + vtable declaration.
- **Key symbols/config:** `ClassfulMultiQueueing` wrapping `QDisc meta`.
- **Dependencies/integration:** Consumed by `mq_vtable`.
- **Risks:** None local.
- **Study notes:** Boilerplate for no-option qdisc kinds.

### `sources/base-system/systemd/src/network/tc/multiq.c`
- **Purpose:** MULTIQ qdisc netlink encoder.
- **Key symbols/config:** `multi_queueing_fill_message()` sends empty `tc_multiq_qopt`, `multiq_vtable`.
- **Dependencies/integration:** Kernel expects `TCA_OPTIONS` payload even if unused.
- **Risks:** Behavior depends on kernel quirk noted in comment.
- **Study notes:** Good example of ABI-driven “dummy payload required” logic.

### `sources/base-system/systemd/src/network/tc/multiq.h`
- **Purpose:** MULTIQ type + vtable declaration.
- **Key symbols/config:** `BandMultiQueueing`.
- **Dependencies/integration:** Used by qdisc registry.
- **Risks:** None local.
- **Study notes:** Minimal wrapper header.

### `sources/base-system/systemd/src/network/tc/netem.c`
- **Purpose:** NetEm qdisc parsing and option serialization for delay/loss/dup/limit.
- **Key symbols/config:** `network_emulator_fill_message()`, parsers `config_parse_netem_delay/rate/packet_limit`, `netem_vtable`.
- **Dependencies/integration:** Uses `tc_time_to_tick()` and `parse_tc_percent()` conversions.
- **Risks:** Delay/jitter sentinel `USEC_INFINITY` and default limit (`1000` if unset) are implicit behaviors; percent conversion uses full `uint32` fraction scale.
- **Study notes:** Clear mapping from human-friendly config to tc netem wire format.

### `sources/base-system/systemd/src/network/tc/netem.h`
- **Purpose:** NetEm state model and parser declarations.
- **Key symbols/config:** `NetworkEmulator` fields (`delay`, `jitter`, `limit`, `loss`, `duplicate`).
- **Dependencies/integration:** Encoded in `tc_netem_qopt`.
- **Risks:** Uses raw kernel fraction representation for rates.
- **Study notes:** Pair with `tc-util.c::parse_tc_percent()`.

### `sources/base-system/systemd/src/network/tc/pie.c`
- **Purpose:** PIE qdisc support (packet limit parsing + message fill).
- **Key symbols/config:** `pie_fill_message()`, `config_parse_pie_packet_limit()`, `pie_vtable`.
- **Dependencies/integration:** `TCA_PIE_LIMIT`.
- **Risks:** No advanced PIE knobs exposed.
- **Study notes:** Single-knob qdisc pattern.

### `sources/base-system/systemd/src/network/tc/pie.h`
- **Purpose:** PIE type and parser prototype.
- **Key symbols/config:** `ProportionalIntegralControllerEnhanced { packet_limit }`.
- **Dependencies/integration:** Bound to PIE vtable and parser.
- **Risks:** Minimal validation surface.
- **Study notes:** Simple schema.

### `sources/base-system/systemd/src/network/tc/qdisc.c`
- **Purpose:** Core qdisc lifecycle manager: creation, dedupe, hashing, attach/detach, request queueing, rtnetlink event handling, section verification.
- **Key symbols/config:** `qdisc_vtable[]` registry, `qdisc_new_static()`, `link_request_qdisc()`, `manager_rtnl_process_qdisc()`, `config_parse_qdisc_parent/handle()`, marking/drop recursion.
- **Dependencies/integration:** Integrates with `Network`, `Link`, request queue, netlink APIs, and tclass subsystem for parent-child readiness/cleanup.
- **Risks:** State-machine complexity (requested/configuring/configured/removed), parent dependency logic, and section replacement semantics (`_QDISC_KIND_INVALID` placeholder upgrades) are easy regression points.
- **Study notes:** Central file for end-to-end behavior; understand this before touching any individual qdisc parser.

### `sources/base-system/systemd/src/network/tc/qdisc.h`
- **Purpose:** QDisc base types, vtable contract, kind enum, and public APIs.
- **Key symbols/config:** `QDiscKind`, `QDisc`, `QDiscVTable`, `DEFINE_QDISC_CAST`, parser prototypes for common keys.
- **Dependencies/integration:** Shared foundation for every qdisc implementation.
- **Risks:** `QDISC_VTABLE(q)` nullability for `_INVALID` kind requires careful checks.
- **Study notes:** Contract document for implementing new qdisc kinds.

### `sources/base-system/systemd/src/network/tc/qfq.c`
- **Purpose:** QFQ qdisc registration plus QFQ class parsing/encoding.
- **Key symbols/config:** constants `QFQ_MAX_WEIGHT`, `QFQ_MIN/MAX_MAX_PACKET`, parser funcs, `quick_fair_queueing_class_fill_message()`, `qfq_tclass_vtable`.
- **Dependencies/integration:** TClass-only tunables (`weight`, `lmax`) sent as `TCA_QFQ_*`.
- **Risks:** Strict bound checks can reject configs unexpectedly if units misunderstood.
- **Study notes:** Another class-focused scheduler like DRR.

### `sources/base-system/systemd/src/network/tc/qfq.h`
- **Purpose:** QFQ qdisc/class schemas and parser declarations.
- **Key symbols/config:** `QuickFairQueueing`, `QuickFairQueueingClass`.
- **Dependencies/integration:** Hooked via qdisc/tclass registries.
- **Risks:** Correctness depends on parent/classid wiring outside this file.
- **Study notes:** Minimal classful declarations.

### `sources/base-system/systemd/src/network/tc/sfb.c`
- **Purpose:** SFB qdisc encoding with mostly fixed kernel defaults plus packet-limit parser.
- **Key symbols/config:** `stochastic_fair_blue_fill_message()` constructs `tc_sfb_qopt`, `config_parse_sfb_u32()`, `sfb_vtable`.
- **Dependencies/integration:** Writes `TCA_SFB_PARMS`.
- **Risks:** Hard-coded algorithm constants reduce configurability and may diverge from desired policy.
- **Study notes:** Demonstrates “expose one knob, pin rest to defaults” strategy.

### `sources/base-system/systemd/src/network/tc/sfb.h`
- **Purpose:** SFB state model and parser API.
- **Key symbols/config:** `StochasticFairBlue { packet_limit }`.
- **Dependencies/integration:** Used by parser and fill code.
- **Risks:** Limited surface may mislead users expecting full SFB tuning.
- **Study notes:** Minimal wrapper.

### `sources/base-system/systemd/src/network/tc/sfq.c`
- **Purpose:** SFQ qdisc encoding and perturb period parsing.
- **Key symbols/config:** `stochastic_fairness_queueing_fill_message()` with `tc_sfq_qopt_v1`, `config_parse_sfq_perturb_period()`, `sfq_vtable`.
- **Dependencies/integration:** Converts `usec` to whole seconds for kernel `perturb_period`.
- **Risks:** Sub-second input truncates when dividing by `USEC_PER_SEC`.
- **Study notes:** Small but highlights unit-loss risk in ABI structs.

### `sources/base-system/systemd/src/network/tc/sfq.h`
- **Purpose:** SFQ type + parser declaration.
- **Key symbols/config:** `StochasticFairnessQueueing { perturb_period }`.
- **Dependencies/integration:** Parsed by `parse_sec`, serialized as seconds.
- **Risks:** Implicit unit conversion.
- **Study notes:** Keep in sync with `sfq.c` conversion assumptions.

### `sources/base-system/systemd/src/network/tc/tbf.c`
- **Purpose:** TBF parser, verify, and complex message assembly (rate tables, burst/latency/limit, peakrate path).
- **Key symbols/config:** `token_bucket_filter_fill_message()`, parse functions for size/rate/latency, `token_bucket_filter_verify()`, `tbf_vtable`.
- **Dependencies/integration:** Heavy use of `tc-util` helpers and kernel `tc_tbf_qopt` ABI.
- **Risks:** Mutually exclusive `LimitBytes` vs `LatencySec`; mandatory `Rate`/`Burst`; peak-rate requires `MTU`; auto-limit math can overflow/precision-drift if modified carelessly.
- **Study notes:** Core shaping implementation with strict preflight validation.

### `sources/base-system/systemd/src/network/tc/tbf.h`
- **Purpose:** TBF schema and parser prototypes.
- **Key symbols/config:** `TokenBucketFilter` fields for rates, burst, mtu/mpu, latency, limit.
- **Dependencies/integration:** Used by `tbf.c` verify and fill.
- **Risks:** Mixed integer widths (`uint64_t`, `size_t`) require care at ABI boundaries.
- **Study notes:** Pair with verify logic to understand required vs optional fields.

### `sources/base-system/systemd/src/network/tc/tc-util.c`
- **Purpose:** Shared traffic-control math/parsing utilities.
- **Key symbols/config:** `tc_init()` (`/proc/net/psched`), `tc_time_to_tick()`, `parse_tc_percent()`, `tc_transmit_time()`, `tc_fill_ratespec_and_table()`, `parse_handle()`.
- **Dependencies/integration:** Used across HTB/TBF/NetEm and generic parser paths.
- **Risks:** Runtime dependency on `/proc/net/psched`; cached static calibration; handle parser requires `major:minor` hex format.
- **Study notes:** Foundational conversion layer; high regression impact.

### `sources/base-system/systemd/src/network/tc/tc-util.h`
- **Purpose:** Public declarations for tc helper functions.
- **Key symbols/config:** Prototypes for tick/time/rate/handle utilities.
- **Dependencies/integration:** Included by qdisc/tclass implementations needing conversions.
- **Risks:** API stability is important due broad fan-out.
- **Study notes:** Entry point for shared tc math helpers.

### `sources/base-system/systemd/src/network/tc/tc.c`
- **Purpose:** Top-level orchestrator that queues all configured qdiscs and tclasses for a link.
- **Key symbols/config:** `link_request_traffic_control()`.
- **Dependencies/integration:** Iterates `network->{qdiscs,tclasses}_by_section`, calls `link_request_qdisc()` and `link_request_tclass()`, updates link state.
- **Risks:** Ordering plus async queue semantics matter; failures abort configuration flow.
- **Study notes:** Thin but central startup trigger for TC application.

### `sources/base-system/systemd/src/network/tc/tc.h`
- **Purpose:** Public declaration for traffic control request entrypoint.
- **Key symbols/config:** `link_request_traffic_control(Link*)`.
- **Dependencies/integration:** Used by broader networkd link setup pipeline.
- **Risks:** None local.
- **Study notes:** Small API surface.

### `sources/base-system/systemd/src/network/tc/tclass.c`
- **Purpose:** Core tclass lifecycle manager mirroring `qdisc.c`: create/dedupe/hash/attach/request/netlink-handle/verify/drop.
- **Key symbols/config:** `tclass_vtable[]`, `tclass_new_static()`, `link_request_tclass()`, `manager_rtnl_process_tclass()`, `config_parse_tclass_parent/classid()`, recursion with qdisc marking.
- **Dependencies/integration:** Works with request queue, link sets, and qdisc dependency checks (`tclass_is_ready_to_configure` requires parent qdisc present).
- **Risks:** Same state-machine and dependency complexity as qdisc manager; class/qdisc recursive removal ordering is delicate.
- **Study notes:** Must be read together with `qdisc.c` for full tc object graph behavior.

### `sources/base-system/systemd/src/network/tc/tclass.h`
- **Purpose:** TClass base types, kind enum, vtable, and public APIs.
- **Key symbols/config:** `TClassKind`, `TClass`, `TClassVTable`, `DEFINE_TCLASS_CAST`, parser prototypes.
- **Dependencies/integration:** Shared contract for DRR/HTB/QFQ class implementations.
- **Risks:** `_INVALID` kind requires null-vtable safe handling.
- **Study notes:** Defines class-side extension points analogous to qdisc header.

### `sources/base-system/systemd/src/network/tc/teql.c`
- **Purpose:** TEQL-specific verify/readiness and parser for dynamic interface id.
- **Key symbols/config:** `trivial_link_equalizer_verify()` builds `tca_kind="teql%u"`, `trivial_link_equalizer_is_ready()`, `config_parse_teql_id()`, `teql_vtable`.
- **Dependencies/integration:** Depends on link lookup by generated device name and readiness of that link.
- **Risks:** `id > INT_MAX` only logs warning but still assigns; readiness gated on existence/config state of `teqlN` link.
- **Study notes:** Unique case where qdisc kind string is runtime-generated rather than static vtable constant.

### `sources/base-system/systemd/src/network/tc/teql.h`
- **Purpose:** TEQL type and parser declaration.
- **Key symbols/config:** `TrivialLinkEqualizer { id }`, `TEQL()` cast.
- **Dependencies/integration:** Works with `teql.c` verify hook that mutates `qdisc->tca_kind`.
- **Risks:** Meaning of `id` only becomes active after verify stage.
- **Study notes:** Simple model but nontrivial integration behavior via dynamic kind string.

