# Research: sources/base-system/iproute2/dcb/dcb_apptrust.c

Source group: `group-003312-0115589cfdae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/iproute2/dcb/.gitignore](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/.gitignore)
- **Purpose:** Ignore the built `dcb` executable in this subdir.
- **Key config:** Single entry `dcb`.
- **Integration role:** Keeps local build artifact out of VCS noise.
- **Risk/study note:** If target name changes, ignore rule must be updated.

### [sources/base-system/iproute2/dcb/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/Makefile)
- **Purpose:** Build/install/clean for the `dcb` userspace utility.
- **Important symbols/config:** `DCBOBJ` object list; `TARGETS += dcb`; links `-lm`; includes shared `../config.mk`; depends on `$(LIBNETLINK)`.
- **Dependencies:** iproute2 build system variables/macros, libnetlink.
- **Integration role:** Aggregates all DCB feature modules (`app`, `buffer`, `dcbx`, `ets`, `maxrate`, `pfc`, `apptrust`, `rewr`) into one binary.
- **Risk/study note:** Missing object in `DCBOBJ` silently drops a command family from final CLI.

### [sources/base-system/iproute2/dcb/dcb.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb.c)
- **Purpose:** Core CLI entrypoint and shared netlink attribute get/set helpers.
- **Important symbols/config:** `struct dcb` lifecycle (`dcb_init/fini`), dispatch (`dcb_cmd`), generic netlink transport (`dcb_talk`, `dcb_prepare`), attribute wrappers (`dcb_get_attribute*`, `dcb_set_attribute*`), printing helpers, `main()` option parsing (`-j/-N/-s/-i/-n/-b/-f`).
- **Dependencies:** `libmnl`, Linux `dcbnl` API, iproute2 utils (`do_batch`, JSON/print helpers, netns switch, arg parsing macros).
- **Integration role:** Central glue consumed by all per-feature modules via `dcb.h`.
- **Risks/study notes:**  
  - Attribute payload pointers returned by `dcb_get_attribute_va` point into shared receive buffer; callers must consume before next netlink exchange.  
  - Bare-vs-IEEE attribute paths are easy to misuse; wrong path yields missing attributes.  
  - Error path prints are generic (`Attribute read/write`), sometimes low diagnostic specificity.

### [sources/base-system/iproute2/dcb/dcb.h](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb.h)
- **Purpose:** Public interface between core and DCB subcommands.
- **Important symbols/config:** `struct dcb` runtime flags; prototypes for generic get/set/print/parse helpers; `dcb_app_table` structures and APP utility APIs; command entrypoints for each object.
- **Dependencies:** `libmnl`, kernel DCB types via includers.
- **Integration role:** Contract layer that keeps per-object modules loosely coupled through shared helpers.
- **Risk/study note:** Comment typo `dcp_rewr.c` (vs `dcb_rewr.c`) is harmless but can mislead grepping/navigation.

### [sources/base-system/iproute2/dcb/dcb_app.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_app.c)
- **Purpose:** Implements `dcb app` CRUD/show/flush/replace for application priority mappings.
- **Important symbols/config:** selector/type mapping (`dcb_app_attr_type_get`), table ops (`push/copy/sort/remove_*`), parsers (`dscp`, `pcp`, mapping handlers), netlink encode/decode (`dcb_app_get`, `dcb_app_add_del`), output filters by mapping class.
- **Dependencies:** core helpers from `dcb.c`, `libmnl`, `linux/dcbnl.h`, rtnetlink DSCP name helpers.
- **Integration role:** Canonical APP-table logic reused conceptually by `rewr` and referenced by `apptrust`.
- **Risks/study notes:**  
  - `dcb_cmd_app_replace()` returns `0` unconditionally at end, masking failures from add/del phases.  
  - `pcp_names` strings are nonstandard style (`0nd/0de`), so UX depends on this exact encoding.

### [sources/base-system/iproute2/dcb/dcb_apptrust.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_apptrust.c)
- **Purpose:** Implements `dcb apptrust show/set` trusted selector order.
- **Important symbols/config:** `selector_names`, `dcb_apptrust_table`, parser for ordered selector list, get/set callbacks on `DCB_ATTR_DCB_APP_TRUST_TABLE`.
- **Dependencies:** APP helper validation functions (`dcb_app_attr_type_validate`, `dcb_app_selector_validate`), core attribute wrappers.
- **Integration role:** Configures how hardware prioritizes classification sources (ethtype/ports/dscp/pcp order).
- **Risks/study notes:**  
  - Trust table capacity is bounded by `IEEE_8021QAZ_APP_SEL_MAX + 1`; duplicates are rejected explicitly.  
  - Invalid selector lists surface as generic parse/list errors; diagnostics are adequate but not highly specific.

### [sources/base-system/iproute2/dcb/dcb_buffer.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_buffer.c)
- **Purpose:** Implements `dcb buffer show/set` for priority-to-buffer mapping and buffer sizes.
- **Important symbols/config:** mapping parsers (`prio-buffer`, `buffer-size`), struct `dcbnl_buffer` get/set, formatted printing (`prio_buffer`, `buffer_size`, `total_size`).
- **Dependencies:** kernel `struct dcbnl_buffer`, shared parse/print helpers.
- **Integration role:** Exposes DCB buffer partitioning controls through consistent mapping grammar.
- **Risks/study notes:**  
  - `buffer-size` accepts broad integer range (`max_value = -1`) and depends on kernel/NIC validation downstream.  
  - Reads current config first, then patches fields; stale base state can matter if concurrent updates happen.

### [sources/base-system/iproute2/dcb/dcb_dcbx.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_dcbx.c)
- **Purpose:** Implements `dcb dcbx show/set` for DCBX capability/mode bitmask.
- **Important symbols/config:** `dcb_dcbx_flags` bit-to-name table, bare attribute access for `DCB_ATTR_DCBX`, bit iteration via `ffs`.
- **Dependencies:** core bare attribute helpers (`dcb_get_attribute_bare`, `dcb_set_attribute_bare`), DCB capability constants.
- **Integration role:** Controls protocol negotiation mode (host/lld-managed, CEE/IEEE, static).
- **Risks/study notes:**  
  - Unknown bits are printed as warnings but otherwise tolerated.  
  - Setter builds a mask only from provided tokens; omitted bits are cleared.

### [sources/base-system/iproute2/dcb/dcb_ets.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_ets.c)
- **Purpose:** Implements `dcb ets show/set` for ETS policy, TC bandwidth, TSA, and prio mappings.
- **Important symbols/config:** `tsa_names`, mapping parsers (`tc-tsa`, `tc-bw`, `prio-tc`, reco variants), `dcb_ets_validate_bw` (sum/range rules), `ieee_ets` get/set.
- **Dependencies:** kernel `struct ieee_ets`, shared mapping/printing helpers.
- **Integration role:** Main QoS scheduler configuration surface for DCB traffic classes.
- **Risks/study notes:**  
  - Validation enforces 802.1Q-like total BW constraints, with special handling for all-strict case.  
  - `pg-bw` intentionally not validated due to unclear semantics; relies on device behavior.

### [sources/base-system/iproute2/dcb/dcb_maxrate.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_maxrate.c)
- **Purpose:** Implements `dcb maxrate show/set` per-TC max transmit rate.
- **Important symbols/config:** unit conversion helpers in parser/printer (Bps from CLI ↔ kbps in UAPI), `ieee_maxrate` get/set, `-i` IEC display influence through `dcb->use_iec`.
- **Dependencies:** kernel `struct ieee_maxrate`, shared rate parsing/printing.
- **Integration role:** Rate limiting policy endpoint for DCB traffic classes.
- **Risks/study notes:**  
  - Integer conversion (`/125`, `*125`) can truncate precision; behavior is deterministic but lossy.  
  - No explicit upper-bound guard beyond `u64` and kernel enforcement.

### [sources/base-system/iproute2/dcb/dcb_pfc.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_pfc.c)
- **Purpose:** Implements `dcb pfc show/set` for priority flow control, delay, MACsec bypass, and optional stats.
- **Important symbols/config:** bitmask-array converters (`dcb_pfc_to_array/from_array`), mapping parser for `prio-pfc`, stats gating via `dcb->stats`, `ieee_pfc` get/set.
- **Dependencies:** kernel `struct ieee_pfc`, shared mapping/on-off/array print helpers.
- **Integration role:** Exposes lossless behavior tuning and telemetry for per-priority pause control.
- **Risks/study notes:**  
  - Delay parsing is intentionally raw integer only (no size suffixes), reducing ambiguity but stricter UX.  
  - Stats fields shown on demand; scripts must pass `-s` for full telemetry.

### [sources/base-system/iproute2/dcb/dcb_rewr.c](/home/sansha/Github/learn_archlinux/sources/base-system/iproute2/dcb/dcb_rewr.c)
- **Purpose:** Implements `dcb rewr` rewrite table management (priority → PCP/DSCP).
- **Important symbols/config:** parse callbacks for `prio-pcp`/`prio-dscp`, filtered printers, replace logic reusing APP table helpers with rewrite-specific key equality (`selector+priority`), attribute `DCB_ATTR_DCB_REWR_TABLE`.
- **Dependencies:** strongly reuses APP infrastructure (`dcb_app_*` table operations, parsers, printers, add/del transport).
- **Integration role:** Policy layer for remarking outbound traffic markings based on priority.
- **Risks/study notes:**  
  - `dcb_cmd_rewr_replace()` also returns `0` unconditionally, potentially hiding operation failures.  
  - Replace flow is two-phase (add then delete); partial failure can leave mixed state.

