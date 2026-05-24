# Research: sources/base-system/iproute2/ip/iplink_bond_slave.c

Source group: `group-003336-61abbcef9187`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/ip/.gitignore`
- **Purpose:** Ignore built binaries in this subdir.
- **Important symbols/config:** `ip`, `rtmon`.
- **Dependencies:** None (git metadata only).
- **Integration role:** Prevents accidental commit of local build artifacts from `ip/Makefile`.
- **Risks:** If binary names change and ignore list is not updated, artifacts may be committed.
- **Study notes:** Pair with `Makefile` targets to track generated outputs.

## `sources/base-system/iproute2/ip/Makefile`
- **Purpose:** Build/install rules for `ip` and `rtmon`, plus script `routel`.
- **Important symbols/config:** `IPOBJ` (large object list), `RTMONOBJ`, `TARGETS`, `SCRIPTS`, `SHARED_LIBS` conditional, `static-syms.h` generation for static builds.
- **Dependencies:** `../config.mk`, `$(LIBNETLINK)`, dynamic loading (`-ldl`) when shared libs enabled.
- **Integration role:** Central assembly point wiring all `ip/*` feature modules into one CLI binary.
- **Risks:** Static symbol extraction pipeline (`grep/sed`) is fragile to source format changes; object list drift can silently omit new commands.
- **Study notes:** Track how link kinds/commands become reachable: add source file to `IPOBJ`, provide entrypoints used by `ip.c`.

## `sources/base-system/iproute2/ip/ila_common.h`
- **Purpose:** Inline string↔enum converters for ILA checksum mode, identifier type, and hook type.
- **Important symbols/config:** `ila_csum_mode2name`, `ila_csum_name2mode`, `ila_ident_type2name`, `ila_ident_name2type`, `ila_hook_*`.
- **Dependencies:** `<linux/ila.h>`, `strcmp`.
- **Integration role:** Shared by ILA command parser/formatter (`ipila.c`) to keep CLI tokens consistent with kernel enums.
- **Risks:** Partial mapping in `ila_ident_name2type` (`#if 0` block) intentionally limits accepted values; user-visible mismatch if kernel gains support.
- **Study notes:** Return `-1` is parser error contract; callers must validate before `addattr*`.

## `sources/base-system/iproute2/ip/ip.c`
- **Purpose:** Top-level `ip` frontend: global option parsing, command dispatch, batch mode, capability drop logic.
- **Important symbols/config:** global flags (`json`, `brief`, `echo_request`, `do_all`, etc.), `cmds[]`, `do_cmd`, `batch`, `get_ip_lib_dir`.
- **Dependencies:** `ip_common.h` command entrypoints, rtnetlink handle `rth`, color/json/bpf/version helpers.
- **Integration role:** Single router from CLI syntax to subsystem handlers (`do_ipaddr`, `do_iplink`, `do_ipfou`, etc.).
- **Risks:** Global mutable state affects all subcommands; batch mode reuses process state and must reset key fields (`preferred_family` is explicitly reset per command).
- **Study notes:** Special-case capability handling for `ip vrf exec`; useful for privilege model review.

## `sources/base-system/iproute2/ip/ip6tunnel.c`
- **Purpose:** Implements `ip -f inet6 tunnel` add/change/delete/show for IPv6 tunnel types.
- **Important symbols/config:** `struct ip6_tnl_parm2`, `parse_args`, `print_tunnel`, `do_add/do_del/do_show`, defaults (`DEFAULT_TNL_HOP_LIMIT`).
- **Dependencies:** ioctl-based tunnel helpers from `tunnel.h` (`tnl_*_ioctl`), IPv6 kernel headers and flags.
- **Integration role:** Legacy tunnel management path under main `ip` dispatch (`do_ip6tunnel`).
- **Risks:** Mixed default/override behavior on `change` loads existing config first; subtle flag interactions (`inherit` bits, GRE key/seq/csum flags).
- **Study notes:** `preferred_family` guard ensures AF_INET6 context; protocol choice picks base device (`ip6tnl0`, `ip6gre0`, `ip6_vti0`).

## `sources/base-system/iproute2/ip/ip_common.h`
- **Purpose:** Shared declarations, shared filter struct, and cross-module interfaces for `ip` subcommands.
- **Important symbols/config:** `struct link_filter`, `extern struct rtnl_handle rth`, command prototypes, `struct link_util` plugin API, ipstats descriptor types/macros.
- **Dependencies:** netlink/json utility types, MPLS headers.
- **Integration role:** Contract layer between `ip.c`, `iplink.c`, `ipaddress.c`, and many link-kind modules.
- **Risks:** Broad global surface; ABI-like coupling inside the tree makes refactors high-impact.
- **Study notes:** `link_util` is key extension mechanism for `ip link type ...` handlers.

## `sources/base-system/iproute2/ip/ipaddress.c`
- **Purpose:** Core implementation of `ip address` and shared link/address listing output logic.
- **Important symbols/config:** static `filter`, `ipaddr_modify`, `ipaddr_list_flush_or_save`, `print_addrinfo`, `print_linkinfo`, `ipaddr_flush`, dump/restore magic `0x47361222`.
- **Dependencies:** rtnetlink dump/talk helpers, ll_map name/index mapping, JSON/color printers, `iplink_usage` reuse.
- **Integration role:** Handles address CRUD, filtering, flush batching, binary save/restore, and much of common link/address formatting.
- **Risks:** Large multipurpose file with heavy global state; flush logic intentionally ignores `EADDRNOTAVAIL`; filter semantics are complex and easy to regress.
- **Study notes:** `ifa_flag_data` table drives both parsing and printing; good anchor for flag behavior audits.

## `sources/base-system/iproute2/ip/ipaddrlabel.c`
- **Purpose:** Implements `ip addrlabel` add/delete/list/flush for IPv6 addrlabel policy.
- **Important symbols/config:** `print_addrlabel`, `ipaddrlabel_modify`, `ipaddrlabel_list`, `ipaddrlabel_flush`.
- **Dependencies:** `<linux/if_addrlabel.h>`, rtnetlink address-label dump helpers.
- **Integration role:** Specialized policy subcommand dispatched from `ip.c`.
- **Risks:** `flush_addrlabel` opens a second rtnl handle per entry (simple but potentially inefficient); defaults family to IPv6 when unspecified.
- **Study notes:** Strict argument requirements (`prefix` and `label`) and limited command grammar keep behavior predictable.

## `sources/base-system/iproute2/ip/ipfou.c`
- **Purpose:** Implements `ip fou` management (Foo-over-UDP / GUE) via generic netlink.
- **Important symbols/config:** `fou_parse_opt`, `FOU_REQUEST`, commands `FOU_CMD_ADD/DEL/GET`, attrs like `FOU_ATTR_PORT`, `FOU_ATTR_IPPROTO`.
- **Dependencies:** `libgenl` initialization, `linux/fou.h`, protocol lookup via `getprotobyname`.
- **Integration role:** Genl-based tunnel mapping control plane under `ip fou`.
- **Risks:** Option matrix constraints are strict (`ipproto` xor `gue`, peer with peer_port); invalid combinations fail late in parser.
- **Study notes:** Prints family-specific local/peer attrs and suppresses all-zero addresses.

## `sources/base-system/iproute2/ip/ipila.c`
- **Purpose:** Implements `ip ila` add/delete/list using ILA generic netlink API.
- **Important symbols/config:** `ila_parse_opt`, `print_ila_mapping`, `print_addr64`, `ILA_REQUEST`.
- **Dependencies:** `linux/ila.h`, `libgenl`, helpers in `ila_common.h`.
- **Integration role:** Userland control for locator mappings and checksum/identifier behavior.
- **Risks:** `do_add/do_del` do not check `ila_parse_opt` return value before sending; malformed args may still flow to talk path.
- **Study notes:** Output uses compact 64-bit locator rendering (`xxxx:xxxx:xxxx:xxxx`) rather than full IPv6 formatting.

## `sources/base-system/iproute2/ip/ipioam6.c`
- **Purpose:** Implements `ip ioam` namespace/schema CRUD and event monitor via generic netlink.
- **Important symbols/config:** global `opts` struct, `IOAM6_REQUEST`, `process_msg`, `ioam6_monitor_msg`, commands `IOAM6_CMD_*`.
- **Dependencies:** `linux/ioam6.h`, `linux/ioam6_genl.h`, multicast group subscription via `genl_add_mcast_grp`.
- **Integration role:** Frontend for IOAM6 kernel control plane and trace event consumption.
- **Risks:** `schema add` uses `strlen` on raw schema bytes; assumes string-like input, not arbitrary binary payload.
- **Study notes:** Dual mode architecture (request/response vs long-running monitor) is a good pattern reference for other genl tools.

## `sources/base-system/iproute2/ip/ipl2tp.c`
- **Purpose:** Implements `ip l2tp` tunnel/session create/delete/show via generic netlink.
- **Important symbols/config:** `struct l2tp_parm`, `create_tunnel/session`, `get_response`, `parse_args`, `print_tunnel/session`.
- **Dependencies:** `linux/l2tp.h`, `libgenl`, rtnetlink dump/talk.
- **Integration role:** Full control path for L2TPv3 objects and selected stats decoding.
- **Risks:** Large parser with many interdependent required fields; mixed tunnel/session operations in one command increase validation complexity.
- **Study notes:** Encapsulation-specific behavior (UDP checksums/ports) and cookie length constraints are key correctness points.

## `sources/base-system/iproute2/ip/iplink.c`
- **Purpose:** Main `ip link` engine for link CRUD/show/xstats/afstats/property plus dynamic link-type plugin loading.
- **Important symbols/config:** `iplink_parse`, `iplink_modify`, `get_link_kind` (`dlopen`/`dlsym`), `iplink_get`, `iplink_afstats`, `iplink_prop`.
- **Dependencies:** link kind modules (`link_*.so` or built-ins), rtnetlink APIs, namespace helpers, XDP parser.
- **Integration role:** Core hub for all device-type specific parsers/printers via `struct link_util`.
- **Risks:** Very broad parser surface with many mutually dependent options (`netns`, `link-netns`, `vf`, `type`); dynamic loading path errors can silently hide link kinds.
- **Study notes:** `get_link_kind` fallback to symbols in main binary enables static builds without external `.so`.

## `sources/base-system/iproute2/ip/iplink_amt.c`
- **Purpose:** `ip link ... type amt` parser/printer for AMT tunnel device attributes.
- **Important symbols/config:** `amt_parse_opt`, `amt_print_opt`, attrs `IFLA_AMT_*`, mode table `gateway/relay`.
- **Dependencies:** `linux/amt.h`, generic link-util integration.
- **Integration role:** Plug-in module registered as `amt_link_util`.
- **Risks:** Minimal validation beyond type parsing; family handling is IPv4-oriented for displayed addresses.
- **Study notes:** Duplicate-argument tracking via bitmask macro `AMT_ATTRSET`.

## `sources/base-system/iproute2/ip/iplink_bareudp.c`
- **Purpose:** `ip link ... type bareudp` parser/printer.
- **Important symbols/config:** required `dstport` + `ethertype`, optional `srcportmin`, `[no]multiproto`; `bareudp_link_util`.
- **Dependencies:** Ethernet protocol name conversion (`ll_proto_a2n/n2a`), rtnetlink attr helpers.
- **Integration role:** Link-type extension consumed by `iplink.c` type dispatch.
- **Risks:** Strict required attr enforcement; ambiguous user input around protocol names/numbers can fail conversion.
- **Study notes:** Good example of compact attr-presence bitmask validation.

## `sources/base-system/iproute2/ip/iplink_batadv.c`
- **Purpose:** `ip link ... type batadv` minimal configuration frontend.
- **Important symbols/config:** supports `ra` (routing algorithm) via `IFLA_BATADV_ALGO_NAME`.
- **Dependencies:** `linux/batman_adv.h`, link-util hook points.
- **Integration role:** Thin wrapper adding Batman-adv specific option in standard `ip link add/set type` flow.
- **Risks:** No deeper validation of algorithm string against runtime kernel capabilities.
- **Study notes:** Minimal module footprint; useful baseline for adding simple new link-type options.

## `sources/base-system/iproute2/ip/iplink_bond.c`
- **Purpose:** Bond master device option parser/printer plus bond xstats support.
- **Important symbols/config:** many enum tables (`mode_tbl`, `lacp_rate_tbl`, etc.), `bond_parse_opt`, `bond_print_opt`, `bond_parse_xstats`, `bond_print_xstats`, ipstats descriptors.
- **Dependencies:** `linux/if_bonding.h`, link stats dump paths, JSON printers.
- **Integration role:** Full-feature bond type module and stats provider for `ip link` and `ip stats`.
- **Risks:** Very large option matrix; table/index mapping must match kernel enums exactly; ARP/NS target list parsing has hard max sizes.
- **Study notes:** Includes both config-plane attrs and operational 802.3ad xstats, making it central for bond troubleshooting.

## `sources/base-system/iproute2/ip/iplink_bond_slave.c`
- **Purpose:** Bond slave (`type bond_slave`) option parser/printer and slave-state display helpers.
- **Important symbols/config:** `bond_slave_parse_opt`, `bond_slave_print_opt`, state decoders, reuse of bond xstats handlers.
- **Dependencies:** `linux/if_bonding.h`, shared xstats functions from `iplink_bond.c`.
- **Integration role:** Per-slave tuning and diagnostics within `ip link set ... master bondX type bond_slave ...`.
- **Risks:** Relies on shared bond xstats globals (`xstats_print_attr`, `filter_index`) from sibling module, so coupling is implicit.
- **Study notes:** Prints LACP actor/partner state bitfields into human-readable flag sets; useful for 802.3ad debugging.

