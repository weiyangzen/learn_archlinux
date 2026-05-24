# Research: sources/base-system/iproute2/ip/iproute_lwtunnel.c

Source group: `group-003338-60f414de220f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iproute2/ip/ipneigh.c`
- **Purpose:** Implements `ip neigh` subcommands (`add/del/change/replace/show/flush/get`) for neighbor table (ARP/NDP/proxy neighbor) management via rtnetlink.
- **Important symbols/config:** `filter` global state, `NUD_VALID`, `MAX_ROUNDS`, `nud_state_a2n`, `ipneigh_modify`, `do_show_or_flush`, `ipneigh_get`, `print_neigh`, `ipneigh_dump_filter`.
- **Dependencies:** `rt_names.h`, `utils.h`, `ip_common.h`, `json_print.h`; rtnetlink helpers (`rtnl_talk`, `rtnl_neighdump_req`, `rtnl_dump_filter`), link-name mapping (`ll_*`), JSON/colored printing.
- **Integration role:** CLI frontend for kernel neighbor entries (`RTM_*NEIGH`), shared output path with JSON/non-JSON modes, supports route protocol tagging and extended neighbor flags.
- **Risks:** Heavy mutable global `filter`; flush logic batches deletes and loops up to `MAX_ROUNDS` (possible partial flush); mixed flag/state filtering is subtle; several paths call `exit()` directly.
- **Study notes:** Track the 3 paths separately: modify, dump/filter, and flush rewrite (`RTM_NEWNEIGH` copy -> `RTM_DELNEIGH`).

## `sources/base-system/iproute2/ip/ipnetconf.c`
- **Purpose:** Implements `ip netconf show` for per-family/per-interface netconf parameters.
- **Important symbols/config:** `filter{family,ifindex}`, `rp_filter_names[]`, `print_netconf`, `do_show`; fallback logic when AF_UNSPEC dump unsupported.
- **Dependencies:** rtnetlink netconf messages (`RTM_GETNETCONF`, `RTM_NEWNETCONF`), `rt_names.h`, `utils.h`, `ip_common.h`.
- **Integration role:** Read-only inspector for kernel network configuration knobs (forwarding, rp_filter, proxy_neigh, etc.) with JSON output support.
- **Risks:** Mutates global `preferred_family` during AF_INET/AF_INET6 fallback; assumes specific kernel behavior for unsupported AF_UNSPEC dump.
- **Study notes:** Key behavior is dual mode: direct query for specific dev+family, otherwise dump with AF fallback.

## `sources/base-system/iproute2/ip/ipnetns.c`
- **Purpose:** Implements `ip netns` lifecycle and tooling: list/add/attach/set/delete/identify/pids/exec/monitor/list-id.
- **Important symbols/config:** `rtnsh` socket for NSID, NSID cache (`nsid_cache`, hash tables), `netns_add`, `netns_delete`, `netns_exec`, `netns_list_id`, `netns_monitor`, `invalid_name`.
- **Dependencies:** filesystem + namespace syscalls (`open`, `setns`, `unshare`, `mount`, `umount2`, `inotify`), rtnetlink NSID APIs, helper modules `namespace.h`, `list.h`, `ip_common.h`.
- **Integration role:** Bridges kernel namespaces and `/var/run/netns` file model; supports NSID mapping features when kernel supports `RTM_GETNSID`.
- **Risks:** Complex mount propagation setup (race-sensitive; guarded by `flock`), many direct `exit()` calls, global mutable state (`saved_netns`, NSID cache), partial cleanup paths.
- **Study notes:** Read `netns_add` carefully; it is the core correctness path (mount propagation + bind mount + restore namespace).

## `sources/base-system/iproute2/ip/ipnexthop.c`
- **Purpose:** Implements `ip nexthop` and `ip nexthop bucket` operations (add/replace/get/del/list/flush, resilient bucket queries).
- **Important symbols/config:** `filter`, `nh_dump_filter`, `ipnh_modify`, `ipnh_list_flush`, `ipnh_flush`, `print_cache_nexthop`, nexthop cache (`nh_cache`, `ipnh_cache_*`), group parsing (`add_nh_group_attr`, resilient type args).
- **Dependencies:** `<linux/nexthop.h>`, `nh_common.h`, `ip_common.h`, rtnetlink nexthop dump/get/delete APIs, lwt encap parser/formatter.
- **Integration role:** User-facing control plane for nexthop objects and groups, including hardware stats dump flags and resilient group bucket introspection.
- **Risks:** Manual memory lifecycle in parse/cache paths; cache coherency depends on processing update/delete nlmsgs correctly; flush does multi-pass delete ordering for groups/all.
- **Study notes:** Separate concerns: object CRUD, dump filtering, cache-backed rendering, and group/bucket-specific schema parsing.

## `sources/base-system/iproute2/ip/ipntable.c`
- **Purpose:** Implements `ip ntable change/show` for neighbor table thresholds, GC timers, and per-device ND params.
- **Important symbols/config:** `filter{family,index,name}`, `ipntable_modify`, `print_ntable`, `print_ndtconfig`, `print_ndtparams`, `print_ndtstats`, `NONE_DEV`.
- **Dependencies:** netlink neighbor-table attrs (`NDTA_*`, `NDTPA_*`), `utils.h`, `ip_common.h`, `json_print.h`.
- **Integration role:** Administrative surface for kernel neighbor table tuning and diagnostics (global + per-device parms).
- **Risks:** Large argument parser with many numeric conversions; strict requirement for at least one mutable attribute on `change`; time formatting uses localtime/gettimeofday.
- **Study notes:** Mapping between CLI tokens and `NDTPA_*` attrs is the key artifact for auditing behavior.

## `sources/base-system/iproute2/ip/ipprefix.c`
- **Purpose:** Prints IPv6 prefix notifications (`RTM_NEWPREFIX`) from kernel.
- **Important symbols/config:** `print_prefix`, `IF_PREFIX_ONLINK`, `IF_PREFIX_AUTOCONF`.
- **Dependencies:** prefix netlink message structs/attrs, `ip_common.h`, link-name mapping.
- **Integration role:** Event/output handler for `ip monitor`-style prefix updates; read-only formatter.
- **Risks:** IPv6-only assumptions; rejects unexpected ND option types/families with stderr noise.
- **Study notes:** Small file; mainly message validation + human-readable prefix/cacheinfo output.

## `sources/base-system/iproute2/ip/iproute.c`
- **Purpose:** Core `ip route` implementation: add/change/replace/del/list/flush/get/save/restore/showdump.
- **Important symbols/config:** large `filter` struct, `filter_nlmsg`, `print_route`, `iproute_modify`, `iproute_list_flush_or_save`, `iproute_get`, `iproute_flush`, dump magic (`route_dump_magic`), multipath parser/formatter.
- **Dependencies:** route/nexthop/lwtunnel helpers (`nh_common.h`, `lwt_parse_encap`), rtnetlink route APIs, protocol/table/scope name translators, JSON printer.
- **Integration role:** Primary routing CLI engine; composes route attributes, parses advanced options (metrics, realms, encap, NH objects), and handles binary save/restore stream.
- **Risks:** Very high parser complexity and many implicit defaults (scope/table/type/family); global mutable filter; flush loops can be long/partial; save/restore format is custom binary + magic.
- **Study notes:** Best read in flows: parse+build request, dump filtering, and print formatting. Defaults logic near end of `iproute_modify` is behavior-critical.

## `sources/base-system/iproute2/ip/iproute_lwtunnel.c`
- **Purpose:** Parses and prints lightweight tunnel encapsulations for route/nexthop (`encap mpls/ip/ip6/ila/bpf/seg6/seg6local/rpl/ioam6/xfrm`).
- **Important symbols/config:** `read_encap_type`, `lwt_print_encap`, per-encap parsers (`parse_encap_*`) and printers (`print_encap_*`), SRv6 flavor/action tables, BPF callback plumbing (`bpf_lwt_cb`).
- **Dependencies:** many kernel UAPI headers (`seg6`, `ioam6`, `lwtunnel`, etc.), `bpf_util.h`, `ila_common.h`, rtnl attr builders/parsers.
- **Integration role:** Shared parsing/format layer consumed by route/nexthop modules for advanced tunnel attributes.
- **Risks:** Complex nested netlink attribute construction; many argument-order constraints; manual buffer/nesting management; partial validation varies by encap type.
- **Study notes:** Treat as protocol codec layer; verify each parse function’s required args and attr emission against matching print function.

## `sources/base-system/iproute2/ip/iprule.c`
- **Purpose:** Implements `ip rule` add/delete/list/flush/save/restore for policy routing rules (including multirule mode).
- **Important symbols/config:** global `filter`, `filter_nlmsg`, `print_rule`, `iprule_modify`, `iprule_list_flush_or_save`, `iprule_port_parse`, `iprule_dscp_parse`, `iprule_flowlabel_parse`, `rule_dump_magic`.
- **Dependencies:** fib rules UAPI (`linux/fib_rules.h`), rtnetlink rule dump/talk, name conversion helpers, JSON print.
- **Integration role:** Policy routing control plane; supports advanced selectors (uidrange, ipproto, sport/dport masks/ranges, DSCP, flowlabel, tun_id) and actions (`lookup`, `goto`, nat, suppressors).
- **Risks:** Many selector/action combinations; filtering equality logic is strict and easy to misread; save/restore is binary stream with magic; some actions depend on kernel attrs being present in pairs.
- **Study notes:** Distinguish “CLI-time parse/build” vs “dump-time match/print”; both duplicate selector semantics and can diverge if modified carelessly.

## `sources/base-system/iproute2/ip/ipseg6.c`
- **Purpose:** Implements `ip sr` generic-netlink operations for SEG6 HMAC keys and tunnel source address.
- **Important symbols/config:** `opts` struct, `SEG6_REQUEST` macro, `seg6_do_cmd`, `process_msg`, `print_dumphmac`, `print_tunsrc`, `HMAC_KEY_PROMPT`.
- **Dependencies:** generic netlink (`libgenl.h`), SEG6 genetlink family (`SEG6_GENL_NAME`), `ip_common.h`, `json_print.h`.
- **Integration role:** Specialized control utility separate from route-rule path; issues SEG6 genl commands (`SETHMAC`, `DUMPHMAC`, `SET_TUNSRC`, `GET_TUNSRC`).
- **Risks:** Interactive secret input via `getpass` complicates automation; global `genl_family`/socket state; assumes expected attributes exist in replies.
- **Study notes:** Useful example of iproute2’s generic-netlink pattern versus rtnetlink pattern used by most other files.

