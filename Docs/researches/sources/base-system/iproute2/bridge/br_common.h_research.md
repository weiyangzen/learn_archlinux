# Research: sources/base-system/iproute2/bridge/br_common.h

Source group: `group-003311-dee872ca8b0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/bridge/.gitignore`
- **Purpose:** Ignores the built `bridge` executable in this subdirectory.
- **Important config:** Single ignore entry `bridge`.
- **Integration role:** Keeps build artifact out of VCS while source/object handling is managed by `Makefile`.
- **Risks:** If binary name changes, ignore rule may become stale.

## `sources/base-system/iproute2/bridge/Makefile`
- **Purpose:** Builds and installs the `bridge` CLI from bridge subcommand objects.
- **Important symbols/config:**
  - `BROBJ = bridge.o fdb.o monitor.o link.o mdb.o mst.o vlan.o vni.o`
  - Includes shared `../config.mk` (toolchain flags, lib locations).
  - Links against `$(LIBNETLINK)`.
- **Dependencies:** C compiler/toolchain, libnetlink objects from parent build.
- **Integration role:** Bridge frontend assembly point for iproute2’s bridge feature set.
- **Risks:** Object list is manual; missing new module in `BROBJ` silently excludes functionality.

## `sources/base-system/iproute2/bridge/br_common.h`
- **Purpose:** Shared bridge-module interface and globals.
- **Important symbols/config:**
  - Attr helper macros: `MDB_RTA`, `MDB_RTR_RTA`.
  - Shared printers/parsers: `print_linkinfo`, `print_fdb`, `print_vlan_rtm`, `print_vnifilter_rtm`, `parse_stp_state`, etc.
  - Subcommand entrypoints: `do_fdb`, `do_mdb`, `do_monitor`, `do_mst`, `do_vlan`, `do_link`, `do_vni`.
  - Shared global flags/state: `preferred_family`, `show_stats`, `show_details`, `timestamp`, `compress_vlans`, `json`, `rth`.
- **Dependencies:** `nlmsghdr`, `rtattr`, bridge kernel structs, rtnetlink handle type.
- **Integration role:** Contract layer binding `bridge.c` dispatcher to each submodule.
- **Risks:** Global mutable state shared across modules increases coupling and side-effect sensitivity.

## `sources/base-system/iproute2/bridge/bridge.c`
- **Purpose:** Top-level `bridge` CLI entrypoint: option parsing, dispatch, batch mode, netlink session lifecycle.
- **Important symbols/config:**
  - Global runtime state definitions (`rth`, `preferred_family`, flags like `json`, `show_details`, `force`).
  - Command table `cmds[]` mapping object names to `do_*` handlers.
  - `batch()` path uses `do_batch()` and strict dump mode.
  - Supports `-4/-6`, `-family`, `-netns`, `-json/-pretty`, `-compressvlans`, `-batch`, `-force`.
- **Dependencies:** `utils`, `namespace`, `color`, `libnetlink`/rtnl helpers.
- **Integration role:** Single front door for all bridge subcommands and monitor/batch operations.
- **Risks:** Heavy reliance on globals and side effects; error exits are immediate and not centrally normalized.

## `sources/base-system/iproute2/bridge/fdb.c`
- **Purpose:** Manage bridge FDB entries (`add/append/replace/delete/get/show/flush`) via netlink neighbor messages.
- **Important symbols/config:**
  - Filters: `filter_index`, `filter_dynamic`, `filter_master`, `filter_state`, `filter_vlan`.
  - State translation: `state_n2a`, `state_a2n`.
  - Printers: `print_fdb`, flag/stats/ext-attr helpers.
  - Mutators: `fdb_modify`, `fdb_flush`; query path `fdb_get`, list path `fdb_show`.
  - Netlink attrs used include `NDA_LLADDR`, `NDA_VLAN`, `NDA_PORT`, `NDA_VNI`, `NDA_SRC_VNI`, `NDA_NH_ID`, `NDA_FDB_EXT_ATTRS`.
- **Dependencies:** bridge/neigh kernel headers, `libnetlink`, interface-name/index map helpers, JSON printer.
- **Integration role:** Core L2 forwarding DB management module behind `bridge fdb`.
- **Risks:**
  - Parsing and validation is distributed across many branches; easy to introduce inconsistent mutual-exclusion checks.
  - Uses static filters/global flags, so call ordering can affect behavior if reused in-process.

## `sources/base-system/iproute2/bridge/link.c`
- **Purpose:** Show/set bridge port link attributes and bridge-port protocol settings.
- **Important symbols/config:**
  - STP helpers: `stp_states[]`, `print_stp_state`, `parse_stp_state`.
  - `print_linkinfo` for RTM_NEWLINK/DELLINK render path.
  - `brlink_modify` constructs nested `IFLA_PROTINFO` and optional `IFLA_AF_SPEC` attrs.
  - Supports many per-port toggles: `hairpin`, `guard`, `root_block`, `learning`, flooding knobs, `locked`, `mab`, backup port/nhid, etc.
- **Dependencies:** `linux/if_bridge.h`, `libnetlink`, JSON utilities, shared globals.
- **Integration role:** Implements `bridge link show/set`, central for bridge port behavior tuning.
- **Risks:** Large argument parser with many toggles; regression risk when adding new knobs or changing default flag assumptions (`self/master` behavior).

## `sources/base-system/iproute2/bridge/mdb.c`
- **Purpose:** Manage multicast database (MDB) entries and router ports (`add/del/replace/show/get/flush`).
- **Important symbols/config:**
  - Filters: `filter_index`, `filter_vlan`.
  - MDB decoding/rendering pipeline: `__parse_mdb_nlmsg` -> `print_mdbs`/`print_rtrs` -> entry/router printers.
  - Rich attr parsing for source lists, filter mode, proto, dst/dst_port, VNI/src_vni/via.
  - Helpers to parse group/source/dst/proto and build nested attributes.
- **Dependencies:** bridge multicast kernel APIs (`br_mdb_entry`, MDBA_* attrs), `libnetlink`, route-protocol naming, JSON utilities.
- **Integration role:** Multicast control-plane tooling for Linux bridge.
- **Risks:**
  - Deeply nested attr parsing and mixed AF_PACKET/AF_INET/AF_INET6 logic increases edge-case surface.
  - String tokenization for source lists mutates input buffer; caller assumptions must remain compatible.

## `sources/base-system/iproute2/bridge/monitor.c`
- **Purpose:** Event monitor for bridge-related netlink notifications (link/fdb/mdb/vlan/vni) and replay from file.
- **Important symbols/config:**
  - `accept_msg()` dispatches message types to per-module printers.
  - Group selection flags via args (`link`, `fdb`, `mdb`, `vlan`, `vni`, `all`).
  - `print_headers()` centralizes timestamp/banner prefix behavior.
- **Dependencies:** shared printers from other modules, rtnetlink listen APIs.
- **Integration role:** Runtime observability path (`bridge monitor`) across bridge subsystems.
- **Risks:** Incomplete group selection can silently omit events; `all` changes formatting (`prefix_banner`) which can affect downstream parsing scripts.

## `sources/base-system/iproute2/bridge/mst.c`
- **Purpose:** Show/set MSTI (Multiple Spanning Tree Instance) per-port states.
- **Important symbols/config:**
  - `mst_show` uses `rtnl_linkdump_req_filter(..., RTEXT_FILTER_MST)`.
  - `mst_set` builds nested `IFLA_AF_SPEC -> IFLA_BRIDGE_MST -> IFLA_BRIDGE_MST_ENTRY`.
  - Uses shared `print_stp_state`/`parse_stp_state`.
- **Dependencies:** bridge MST netlink attrs, libnetlink, JSON utilities, interface map.
- **Integration role:** Specialized bridge control path for MST operations.
- **Risks:**
  - Input validation appears buggy: MSTI parse check tests `*s` instead of `*m` after `strtol(m, ...)`, so malformed MSTI handling may be incorrect.
  - Error text typo (`Cannon send dump request`) suggests limited polish in this path.

## `sources/base-system/iproute2/bridge/vlan.c`
- **Purpose:** VLAN database operations: add/del/set/show/tunnelshow and global VLAN options.
- **Important symbols/config:**
  - Filters/state: `filter_index`, `filter_vlan`, `vlan_rtm_cur_ifidx`.
  - Supports classic link-dump and new VLANDB RTM paths (`print_vlan` vs `print_vlan_rtm`).
  - Range handling for VLAN IDs and tunnel IDs (`add_vlan_info_range`, `add_tunnel_info_range`, `filter_vlan_check`).
  - Global options include multicast snooping/querier/version/timers and `msti`.
- **Dependencies:** bridge VLAN kernel attrs (`BRIDGE_VLANDB_*`, `IFLA_BRIDGE_VLAN_*`), `bridge.h` helper printers, libnetlink/JSON.
- **Integration role:** Most feature-dense bridge VLAN admin surface.
- **Risks:**
  - Complex dual-format dump logic (`show_details` gate) can diverge behavior.
  - Likely attribute-check bug in `print_vlan_global_opts`: condition checks `...MCAST_MLD_VERSION` before reading `...MCAST_LAST_MEMBER_CNT`.
  - Extensive range and nested attr logic increases parser/format regression risk.

## `sources/base-system/iproute2/bridge/vni.c`
- **Purpose:** Manage VXLAN VNI filter entries (`add/del/show`) on bridge-facing vxlan devices.
- **Important symbols/config:**
  - `parse_vni_filter` supports comma/range input and optional group/remote destination attrs.
  - `vni_modify` builds `tunnel_msg` with `VXLAN_VNIFILTER_ENTRY` nested attrs.
  - `print_vnifilter_rtm` renders RTM tunnel messages; optional stats via `TUNNEL_MSG_FLAG_STATS`.
- **Dependencies:** tunnel netlink interfaces (`linux/if_link.h`, `tunnel_msg`, VXLAN attrs), libnetlink, JSON utilities.
- **Integration role:** Bridge-side control for VXLAN VNIFILTER offloads/policies.
- **Risks:**
  - Uses `atoi` for VNI parsing in `parse_vni_filter` (weaker validation than stricter parsers elsewhere).
  - Output path depends on attribute presence/type inference for group vs remote; malformed attrs may produce ambiguous display.

## Study Notes
- The bridge CLI architecture is consistent: `do_<object>` parser -> netlink request builder -> rtnl send/dump -> shared printers.
- Shared globals from `bridge.c` (`json`, `show_stats`, `show_details`, `timestamp`, `rth`) are the key cross-cutting control plane.
- For deeper study, prioritize kernel/userland attr alignment in:
  - `fdb.c` (`NDA_*`)
  - `mdb.c` (`MDBA_*`, `MDBE_*`)
  - `vlan.c` (`BRIDGE_VLANDB_*`)
  - `vni.c` (`VXLAN_VNIFILTER_*`)
- High-value verification targets: the suspected validation/attr-check issues in `mst.c` and `vlan.c`, plus parser hardening in `vni.c`.

