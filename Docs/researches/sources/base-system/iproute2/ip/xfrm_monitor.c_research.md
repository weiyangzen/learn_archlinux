# Research: sources/base-system/iproute2/ip/xfrm_monitor.c

Source group: `group-003339-4edad705e0e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/ip/ipstats.c`
- **Purpose:** Implements `ip stats` show/set flows, including selective netlink stat retrieval, descriptor-driven stat hierarchy (`group/subgroup/suite`), and JSON/plain rendering.
- **Important symbols/config:** `ipstats_stat_desc` tree (top-level, offload, xstats, afstats), `ipstats_req_add_filters()` filter-mask packing, `IPSTATS_RTA_PAYLOAD` safe-ish copy, `do_ipstats()` command dispatcher.
- **Dependencies/integration:** Uses rtnetlink (`RTM_GETSTATS`/`RTM_SETSTATS`), shared iproute2 print/json helpers, link-name mapping, and xstats descriptors defined elsewhere.
- **Risks/study notes:** Complex descriptor recursion/dedup path (`ipstats_enable*`) is a key maintenance hotspot; many early `exit`/error codes are user-visible; pay attention to nested-attr max tables (`ipstats_stat_ifla_max`) when kernel adds new attrs.

### `sources/base-system/iproute2/ip/iptoken.c`
- **Purpose:** Implements `ip token` for IPv6 interface token list/get/set/delete.
- **Important symbols/config:** `print_token()`, `iptoken_list()`, `iptoken_set()`, nested attrs under `IFLA_AF_SPEC -> AF_INET6 -> IFLA_INET6_TOKEN`.
- **Dependencies/integration:** Netlink link dump (`RTM_NEWLINK`) plus `RTM_SETLINK`; uses `ll_name_to_index`, `format_host_rta`, json_print.
- **Risks/study notes:** `delete` is implemented by calling `iptoken_set(..., true)` and relying on “no token provided” semantics; behavior depends on kernel interpretation.

### `sources/base-system/iproute2/ip/iptunnel.c`
- **Purpose:** Legacy ioctl-based `ip tunnel` command for add/change/del/show plus ISATAP PRL and 6rd operations.
- **Important symbols/config:** `parse_args()`, `set_tunnel_proto()`, `do_add/do_del/do_show/do_prl/do_6rd`, mode/proto inference from name and arguments.
- **Dependencies/integration:** Uses helpers in `tunnel.c` (`tnl_*_ioctl`, printing helpers) and `do_ip6tunnel()` handoff for IPv6-mode paths.
- **Risks/study notes:** Heavy argument overloading and implicit defaults can produce surprising behavior; ioctl path is older and less structured than modern netlink link modules.

### `sources/base-system/iproute2/ip/iptuntap.c`
- **Purpose:** Implements `ip tuntap` add/del/show and link-type option printing for `tun`.
- **Important symbols/config:** `/dev/net/tun` ioctls (`TUNSETIFF`, `TUNSETPERSIST`, owner/group), `parse_args()`, `print_tuntap()`, `tun_link_util`.
- **Dependencies/integration:** Combines ioctl control plane with rtnetlink listing and sysfs/proc probing (`read_prop`, `/proc/*/fd*`) for detail mode.
- **Risks/study notes:** `show_processes()` is expensive/racy on large systems; mixed ioctl+netlink source of truth means output can lag transient state.

### `sources/base-system/iproute2/ip/ipvrf.c`
- **Purpose:** Implements `ip vrf` show/exec/identify/pids with cgroup-v2-based VRF process association and BPF cgroup socket binding.
- **Important symbols/config:** `vrf_switch()`, `vrf_configure_cgroup()`, inline BPF program in `prog_load()`, `ipvrf_exec()` using `cmd_exec()` hook.
- **Dependencies/integration:** Depends on cgroup2 mount discovery, namespace naming helpers, BPF utility wrappers, SELinux exec labeling, link querying.
- **Risks/study notes:** Sensitive to cgroup layout and privileges (CAP/BPF/SELinux); path construction and namespace suffix logic are subtle and worth targeted tests.

### `sources/base-system/iproute2/ip/ipxfrm.c`
- **Purpose:** Core shared implementation for `ip xfrm` parsing/formatting across state/policy/monitor.
- **Important symbols/config:** Global `struct xfrm_filter filter`, parser helpers (`xfrm_id_parse`, `xfrm_selector_parse`, lifetime/mode/encap parse), rich printers (`xfrm_state_info_print`, `xfrm_xfrma_print`).
- **Dependencies/integration:** Used by xfrm state/policy/monitor modules; deep dependency on kernel xfrm netlink attrs and iproute2 print utils.
- **Risks/study notes:** Very large parser/printer surface with many protocol-specific constraints; truncation checks are present but uneven—good candidate for fuzz-style argument tests.

### `sources/base-system/iproute2/ip/link_gre.c`
- **Purpose:** Netlink link-type module for IPv4 GRE/GRETAP/ERSPAN.
- **Important symbols/config:** `gre_parse_opt()`, `gre_print_opt()`, ERSPAN-specific attrs (`VER`, `INDEX`, `DIR`, `HWID`), metadata mode via `IFLA_GRE_COLLECT_METADATA`.
- **Dependencies/integration:** Registered via `link_util` structs (`gre`, `gretap`, `erspan`); uses tunnel helper parsing/printing.
- **Risks/study notes:** Update flow fetches existing link attrs first when not create; this merge behavior is powerful but easy to misuse if defaults are not explicit.

### `sources/base-system/iproute2/ip/link_gre6.c`
- **Purpose:** Netlink link-type module for IPv6 GRE variants (`ip6gre`, `ip6gretap`, `ip6erspan`).
- **Important symbols/config:** IPv6 flowlabel/tclass flags (`IP6_TNL_F_*`), `encaplimit`, `allow-localremote`, inherited fwmark/tclass/flowlabel switches.
- **Dependencies/integration:** Same link-util pattern as GREv4 but with IPv6 tunnel semantics and flags.
- **Risks/study notes:** Flag/flowinfo bit packing is subtle; verify expected behavior for `inherit` combinations and metadata mode bypassing normal attrs.

### `sources/base-system/iproute2/ip/link_ip6tnl.c`
- **Purpose:** Netlink module for generic `ip6tnl` links (ip6ip6/ipip6/any).
- **Important symbols/config:** `ip6tunnel_parse_opt()`, proto selection via `IFLA_IPTUN_PROTO`, `IP6_TNL_F_*` flags, UDP encapsulation attrs.
- **Dependencies/integration:** Shares tunnel helper output, participates in generic `ip link add ... type ip6tnl`.
- **Risks/study notes:** Mode parsing strings are permissive aliases; metadata mode excludes most params, so command validation should ensure users understand mutual exclusivity.

### `sources/base-system/iproute2/ip/link_iptnl.c`
- **Purpose:** Netlink module for IPv4 tunnel types `ipip` and `sit`, including SIT-specific ISATAP and 6rd knobs.
- **Important symbols/config:** `iptunnel_parse_opt()`, proto modes (`IPIP/IPV6/MPLS/any`), PMTU/TTL/TOS handling, 6rd attrs.
- **Dependencies/integration:** Complements legacy `iptunnel.c` ioctl command with link-type netlink path.
- **Risks/study notes:** Compatibility checks (`ttl` with `nopmtudisc`) are hard-fail exits; SIT-only branches require careful review when changing shared parser code.

### `sources/base-system/iproute2/ip/link_veth.c`
- **Purpose:** Implements veth `peer` option parsing for `ip link`.
- **Important symbols/config:** `veth_parse_opt()` nests peer `ifinfomsg` in `VETH_INFO_PEER`, reuses `iplink_parse()` for peer options.
- **Dependencies/integration:** Small but central bridge between generic `ip link` parser and kernel veth nested payload format.
- **Risks/study notes:** Manipulates `ifinfomsg` fields temporarily; correctness depends on restoring original values in exact order.

### `sources/base-system/iproute2/ip/link_vti.c`
- **Purpose:** Netlink module for IPv4 VTI links.
- **Important symbols/config:** `vti_parse_opt()`, local/remote/key/fwmark/link attrs (`IFLA_VTI_*`), `vti_link_util`.
- **Dependencies/integration:** Parallel to GRE modules but reduced option set for IPsec VTI semantics.
- **Risks/study notes:** Existing-link load reads `IFLA_VTI_LINK` with `rta_getattr_u8` into `unsigned int` (potential width bug risk); check kernel attr type expectations.

### `sources/base-system/iproute2/ip/link_vti6.c`
- **Purpose:** Netlink module for IPv6 VTI links.
- **Important symbols/config:** Same structure as IPv4 VTI but AF_INET6 address parsing.
- **Dependencies/integration:** Used by `ip link ... type vti6`.
- **Risks/study notes:** Mirrors `link_vti.c`, including same potential `rta_getattr_u8` width concern for link attr preload.

### `sources/base-system/iproute2/ip/link_xfrm.c`
- **Purpose:** Netlink module for virtual XFRM interfaces (`type xfrm`).
- **Important symbols/config:** Mutually exclusive config between `external` metadata mode and explicit `if_id`/`dev`, `IFLA_XFRM_*` attrs.
- **Dependencies/integration:** Bridges `ip link` to kernel xfrmi driver attributes.
- **Risks/study notes:** Explicit guard against mixing metadata and if_id/link is good; `if_id` required unless `external`.

### `sources/base-system/iproute2/ip/nh_common.h`
- **Purpose:** Shared nexthop cache/type definitions for nh-related commands.
- **Important symbols/config:** `NH_CACHE_SIZE`, `struct nh_entry` (gateway, groups, hw-stats capability/state, encap attrs), `print_cache_nexthop*` declarations.
- **Dependencies/integration:** Consumed by nh/nexthop source units to maintain cached parsed objects.
- **Risks/study notes:** `nh_entry` has many optional pointers/flags; lifecycle ownership of `nh_encap`, `nh_groups`, `nh_grp_stats` is critical.

### `sources/base-system/iproute2/ip/routel`
- **Purpose:** Python helper that reformats `ip -j route list table ...` into aligned columns.
- **Important symbols/config:** CLI options `-4/-6/-f`, JSON keys list (`dst/gateway/prefsrc/protocol/scope/dev/table`), subprocess invocation of `ip`.
- **Dependencies/integration:** External script, not core C path; depends on JSON schema stability of `ip route`.
- **Risks/study notes:** No robust subprocess error handling (`returncode` not checked); missing keys are tolerated but schema changes may degrade output clarity.

### `sources/base-system/iproute2/ip/rtm_map.c`
- **Purpose:** Maps route type and realm names ↔ numeric values.
- **Important symbols/config:** `rtnl_rtntype_n2a()`, `rtnl_rtntype_a2n()`, `get_rt_realms_or_raw()`.
- **Dependencies/integration:** Utility conversion layer reused by route parsers/printers across iproute2.
- **Risks/study notes:** Parses realm strings in-place by temporarily mutating input (`'/'` split), so caller mutability assumptions matter.

### `sources/base-system/iproute2/ip/rtmon.c`
- **Purpose:** Standalone `rtmon` listener that records netlink events to file with timestamps.
- **Important symbols/config:** `write_stamp()` emits synthetic `NLMSG_TSTAMP`, initial full link dump then continuous `rtnl_listen()`.
- **Dependencies/integration:** Uses libnetlink directly; acts as logging utility rather than interactive parser.
- **Risks/study notes:** `-family link` maps to `AF_INET6` (looks odd and worth verification); writes binary netlink stream requiring compatible replay tooling.

### `sources/base-system/iproute2/ip/static-syms.c`
- **Purpose:** Fallback static symbol resolver stub for non-dynamic-linking environments.
- **Important symbols/config:** `_dlsym()` with compile-time inclusion of `static-syms.h` mapping entries.
- **Dependencies/integration:** Replaces dynamic lookup path where `dlopen/dlsym` is unavailable.
- **Risks/study notes:** Behavior depends entirely on generated/included `static-syms.h`; missing symbol entries silently return `NULL`.

### `sources/base-system/iproute2/ip/tcp_metrics.c`
- **Purpose:** Implements `ip tcp_metrics` show/delete/flush via generic netlink (`tcp_metrics` family).
- **Important symbols/config:** Command flags (`CMD_LIST/DEL/FLUSH`), `process_msg()` parser for `TCP_METRICS_ATTR_*`, batch flush buffer logic.
- **Dependencies/integration:** Uses `libgenl` + rtnetlink helpers + shared JSON/text printers.
- **Risks/study notes:** Flush performs iterative dump+delete rounds; partial failures can leave inconsistent progress and require re-run.

### `sources/base-system/iproute2/ip/tunnel.c`
- **Purpose:** Shared tunnel helper library for ioctl operations and common tunnel attribute printing.
- **Important symbols/config:** `tnl_get/add/del_ioctl`, `tnl_parse_key`, `tnl_print_encap`, `tnl_print_endpoint`, `tnl_print_gre_flags`, tunnel list walker.
- **Dependencies/integration:** Central dependency for `iptunnel.c` and multiple link modules.
- **Risks/study notes:** Mixes socket ioctl control with netlink listing; ensure `preferred_family` is set correctly before calls.

### `sources/base-system/iproute2/ip/tunnel.h`
- **Purpose:** Public header for tunnel helper API and tunnel listing callback contract.
- **Important symbols/config:** `struct tnl_print_nlmsg_info`, declarations for ioctl helpers and print helpers.
- **Dependencies/integration:** Included by tunnel-related command/link modules.
- **Risks/study notes:** Contract relies on caller-supplied `init/match/print` behaving consistently with parsed link type and `preferred_family`.

### `sources/base-system/iproute2/ip/xfrm.h`
- **Purpose:** Shared xfrm declarations, filter struct, parser/printer prototypes, and helper macros.
- **Important symbols/config:** `struct xfrm_filter`, `XFRM_FLAG_PRINT`, many `XFRM*_RTA/PAYLOAD` macros, parse/print API signatures.
- **Dependencies/integration:** Core header for xfrm state/policy/monitor modules.
- **Risks/study notes:** Macro names `xfrm_userpoilcy_*` appear misspelled in payload helpers; if used, that would be a compile/runtime correctness risk.

### `sources/base-system/iproute2/ip/xfrm_monitor.c`
- **Purpose:** Implements `ip xfrm monitor` event subscription and replay-from-file path.
- **Important symbols/config:** Object filters (`acquire/expire/SA/aevent/policy/report`), `nokeys`, `all-nsid`, dispatcher `xfrm_accept_msg()`.
- **Dependencies/integration:** Reuses xfrm parsing/printing from `ipxfrm.c`; opens `NETLINK_XFRM` groups.
- **Risks/study notes:** Output path is broad and includes unknown-message fallback; good candidate for regression tests when kernel adds new XFRM message types.

