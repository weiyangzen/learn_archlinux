# Research: sources/base-system/iproute2/include/xt-internal.h

Source group: `group-003322-3a672e06f2d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/include/bpf_api.h`
- **Purpose:** Header for eBPF program-side code: helper call bindings, section/map declaration macros, and LLVM built-ins.
- **Important symbols/config:** `__section*` macros, `BPF_LICENSE`, map-decl helpers (`__uint/__type/__array`), `BPF_FUNC(...)` helper bindings (map ops, checksum, redirect, tunnel, etc.), `printt`, `lock_xadd`, `load_byte/half/word`.
- **Dependencies:** Linux BPF headers (`linux/bpf.h`, `linux/filter.h`, `linux/pkt_cls.h`), byteorder, and local `bpf_elf.h`.
- **Integration role:** Shared contract used by tc/eBPF object sources so loader and program agree on ELF sections and helper invocation conventions.
- **Risks:** Heavily compiler/LLVM-dependent behavior (noted memcmp/printf-format limitations), relocation pitfalls in eBPF context, and helper availability varies by kernel/prog type.
- **Study notes:** Compare helper list against kernel `bpf-helpers` docs when validating program portability.

### `sources/base-system/iproute2/include/bpf_elf.h`
- **Purpose:** Defines iproute2/tc ELF “contract” for BPF object sections and map metadata.
- **Important symbols/config:** `ELF_SECTION_*` names, limits (`ELF_MAX_MAPS`, `ELF_MAX_LICENSE_LEN`), pin constants (`PIN_*`), `struct bpf_elf_map`, `BPF_ANNOTATE_KV_PAIR`.
- **Dependencies:** `asm/types.h`.
- **Integration role:** Loader-side parsing + object-side declarations must match this layout/section naming.
- **Risks:** Comment explicitly says this is not kernel ABI but app/loader contract; incompatible edits can break object loading.
- **Study notes:** Track `struct bpf_elf_map` field semantics (`inner_id/inner_idx`) when studying map-in-map handling.

### `sources/base-system/iproute2/include/bpf_scm.h`
- **Purpose:** UDS + `SCM_RIGHTS` message format/helpers for passing BPF map FDs plus metadata.
- **Important symbols/config:** `BPF_SCM_AUX_VER`, `BPF_SCM_MAX_FDS`, `struct bpf_map_aux`, `struct bpf_map_set_msg`, `bpf_map_set_init`, `bpf_map_set_init_single`.
- **Dependencies:** socket/unix headers, local `utils.h` (for `BUILD_BUG_ON`), `bpf_elf.h`.
- **Integration role:** IPC bridge for sharing loaded map FDs between processes/components.
- **Risks:** Fixed-size buffers and fd count assumptions (`ELF_MAX_MAPS`); sender/receiver must agree on version and entry sizing.
- **Study notes:** Validate `msg_controllen`/`iov_len` calculations during debugging of truncated ancillary data.

### `sources/base-system/iproute2/include/bpf_util.h`
- **Purpose:** Central userspace BPF utility API and instruction-construction macros for iproute2.
- **Important symbols/config:** env/mount constants (`BPF_ENV_UDS`, `BPF_DIR_MNT`), mode/config structs (`bpf_cfg_in`, `bpf_cfg_ops`), instruction macros (`BPF_ALU*`, `BPF_LD_IMM64`, `BPF_LD_MAP_FD`, `BPF_EXIT_INSN`), load/attach/query function declarations.
- **Dependencies:** Linux BPF/BTF/filter/ELF constants; local `utils.h`, `bpf_scm.h`; conditional `HAVE_ELF`/`HAVE_LIBBPF`.
- **Integration role:** Shared interface used by ip/tc BPF command paths for parse, load, attach, map FD exchange.
- **Risks:** Feature matrix is compile-time and runtime dependent (ELF/libbpf presence, kernel support); macro misuse can emit invalid instruction streams.
- **Study notes:** Map call flow: parse -> load -> attach; then examine `*_libbpf` paths under `HAVE_LIBBPF`.

### `sources/base-system/iproute2/include/bridge.h`
- **Purpose:** Bridge-related print helpers (VLAN stats/flags and multicast querier state).
- **Important symbols/config:** `bridge_print_vlan_flags`, `bridge_print_vlan_stats*`, `bridge_print_mcast_querier_state`.
- **Dependencies:** `linux/if_bridge.h`, `linux/rtnetlink.h`.
- **Integration role:** Keeps bridge output formatting centralized for CLI display.
- **Risks:** Output correctness depends on caller passing correct attribute payload/type.
- **Study notes:** Pair with implementation to see JSON/plain output behavior.

### `sources/base-system/iproute2/include/cg_map.h`
- **Purpose:** Minimal cgroup ID mapping interface.
- **Important symbols/config:** `cg_id_to_path(__u64 id)`.
- **Dependencies:** Relies on `__u64` from broader include context.
- **Integration role:** Lets callers resolve kernel cgroup IDs to readable paths.
- **Risks:** Implicit include-order/type dependency from missing direct type header.
- **Study notes:** Check implementation ownership/lifetime of returned string.

### `sources/base-system/iproute2/include/color.h`
- **Purpose:** Color policy/types and colorized printing API.
- **Important symbols/config:** `enum color_attr`, `enum color_opt`, `default_color_opt`, `check_enable_color`, `color_fprintf`, family/state-to-color helpers.
- **Dependencies:** `stdbool.h` (and externally `FILE` type via include order).
- **Integration role:** Shared styling layer for CLI human output.
- **Risks:** Mixed JSON/color contexts can create inconsistent UX if callers skip `check_enable_color`.
- **Study notes:** Follow how `json` mode disables or bypasses color.

### `sources/base-system/iproute2/include/dlfcn.h`
- **Purpose:** Wrapper/stub for platforms without shared library support.
- **Important symbols/config:** `NO_SHARED_LIBS` path, fake handle `_FAKE_DLFCN_HDL`, stubbed `dlopen/dlsym/dlclose/dlerror`, external `_dlsym`.
- **Dependencies:** system `<dlfcn.h>` when available.
- **Integration role:** Allows code to compile/run with built-in symbols even without dynamic loading.
- **Risks:** Stub semantics differ from real `dl*`; incorrect assumptions can hide load/link errors.
- **Study notes:** Audit callers for behavior under `NO_SHARED_LIBS` especially error handling.

### `sources/base-system/iproute2/include/json_print.h`
- **Purpose:** Unified output abstraction for plain-text vs JSON emission.
- **Important symbols/config:** `enum output_type`, context macros (`_IS_JSON_CONTEXT/_IS_FP_CONTEXT`), object/array open/close APIs, typed `print_*` wrappers via `_PRINT_FUNC`, rate/size/bool helpers.
- **Dependencies:** `json_writer.h`, `color.h`, timeval/types headers.
- **Integration role:** Core façade used across commands to keep output mode logic centralized.
- **Risks:** Wrong `output_type` flags can silently suppress output in one context.
- **Study notes:** Trace `is_json_context()` and `get_json_writer()` lifecycle to avoid unbalanced JSON structures.

### `sources/base-system/iproute2/include/json_writer.h`
- **Purpose:** Streaming JSON writer API with comma/format state management.
- **Important symbols/config:** opaque `json_writer_t`, create/destroy, pretty mode, typed emitters (`jsonw_*`), field helpers, array/object boundaries.
- **Dependencies:** std bool/stdint (and `FILE` via include context).
- **Integration role:** Low-level engine underneath `json_print`.
- **Risks:** Mispaired start/end calls produce malformed JSON; state is opaque so misuse is runtime-visible only.
- **Study notes:** Validate formatter behavior in pretty vs compact paths for stable tooling output.

### `sources/base-system/iproute2/include/libgenl.h`
- **Purpose:** Generic Netlink helper declarations + request-building macro.
- **Important symbols/config:** `GENL_REQUEST(...)` macro, `genl_*` init/family/group APIs.
- **Dependencies:** `libnetlink.h`.
- **Integration role:** Convenience layer for issuing generic netlink commands through rtnl handle.
- **Risks:** Macro embeds stack buffer sizing; wrong `_hdrsiz/_bufsiz` assumptions can overflow message construction logic downstream.
- **Study notes:** Compare with libmnl-based path (`mnl_utils.h`) to understand dual netlink stacks in repo.

### `sources/base-system/iproute2/include/libnetlink.h`
- **Purpose:** Primary rtnetlink utility interface: socket lifecycle, dumps, talk/send, attr build/parse, typed attribute accessors.
- **Important symbols/config:** `struct rtnl_handle`, many `rtnl_*` request/filter APIs, attr builders (`addattr*`, nest helpers), parsers (`parse_rtattr*`), extraction helpers (`rta_getattr_*`), convenience macros for message payload navigation.
- **Dependencies:** Linux netlink/rtnetlink and multiple kernel networking headers.
- **Integration role:** Foundational transport/util layer for most iproute2 commands.
- **Risks:** Netlink parsing/building is length-sensitive; malformed lengths/types can trigger subtle bugs. Some helpers assume aligned/valid payloads.
- **Study notes:** Learn common pattern: build `nlmsghdr` -> add attrs -> `rtnl_talk`/dump filter -> parse `rtattr` table.

### `sources/base-system/iproute2/include/list.h`
- **Purpose:** Kernel-style intrusive list/hlist primitives for userspace code.
- **Important symbols/config:** `container_of`, `list_head` + add/del/iterate macros, `hlist_*` primitives, safe iteration forms.
- **Dependencies:** `stddef.h`.
- **Integration role:** Lightweight internal data-structure utility used across subsystems.
- **Risks:** No runtime safety checks; misuse causes memory corruption/use-after-free quickly.
- **Study notes:** Ensure iteration variant matches mutation pattern (`*_safe` when deleting).

### `sources/base-system/iproute2/include/ll_map.h`
- **Purpose:** Interface-index/name/type mapping APIs.
- **Important symbols/config:** `ll_init_map`, `ll_name_to_index`, `ll_index_to_name/type/flags`, `ll_drop_by_index`, `namehash`, `ll_idx_n2a`.
- **Dependencies:** netlink types via include context.
- **Integration role:** Shared cache/lookup layer for interface presentation and argument parsing.
- **Risks:** Cache staleness if link changes are not refreshed/dropped correctly.
- **Study notes:** Check when `ll_remember_index` is invoked during link dumps.

### `sources/base-system/iproute2/include/mnl_utils.h`
- **Purpose:** libmnl-based netlink/genetlink helpers.
- **Important symbols/config:** `struct mnlu_gen_socket`, open/close/send/recv APIs, message preparation helpers, policy dump helper, fallback `mnl_attr_get_uint`.
- **Dependencies:** libmnl types/functions (via include order).
- **Integration role:** Alternative lighter netlink stack, especially for generic netlink workflows.
- **Risks:** Sequence/version/family fields in `mnlu_gen_socket` must remain consistent across calls.
- **Study notes:** Contrast with `libgenl/libnetlink` to understand when each API family is chosen.

### `sources/base-system/iproute2/include/mnlg.h`
- **Purpose:** Thin wrapper APIs around `mnlu_gen_socket`.
- **Important symbols/config:** `mnlg_socket_send`, `mnlg_socket_group_add`, `mnlg_socket_get_fd`.
- **Dependencies:** `libmnl/libmnl.h`; forward-declared `mnlu_gen_socket`.
- **Integration role:** Higher-level convenience for generic netlink operations.
- **Risks:** Minimal API surface means callers must manage socket state correctly.
- **Study notes:** Follow call chain into `mnl_utils` for actual buffer/sequence handling.

### `sources/base-system/iproute2/include/names.h`
- **Purpose:** Generic ID<->name database cache structures/APIs.
- **Important symbols/config:** `IDNAME_MAX`, `struct db_entry`, `struct db_names`, alloc/load/free and `id_to_name`.
- **Dependencies:** none beyond standard C include context.
- **Integration role:** Used for `/etc/iproute2`-style mapping files.
- **Risks:** Caching and hash sizing strategy impacts lookup performance and memory use.
- **Study notes:** Check file format expectations in `db_names_load`.

### `sources/base-system/iproute2/include/namespace.h`
- **Purpose:** Network namespace helpers plus compatibility shims (`setns`, mount flags/constants).
- **Important symbols/config:** `NETNS_RUN_DIR`, `NETNS_ETC_DIR`, fallback constants (`CLONE_NEWNET`, `MS_*`), fallback `setns`, APIs for switch/fd/iterate/nsid mapping.
- **Dependencies:** sched/mount/syscall/errno + `libnetlink.h`.
- **Integration role:** Shared infra for commands operating across netns boundaries.
- **Risks:** Behavior varies by libc/kernel feature availability (`HAVE_SETNS`, syscall presence).
- **Study notes:** Audit error paths for ENOSYS/permission failures in cross-namespace commands.

### `sources/base-system/iproute2/include/rt_names.h`
- **Purpose:** Conversion APIs between numeric protocol/route/link identifiers and strings.
- **Important symbols/config:** `*_n2a`/`*_a2n` for routing protocol/scope/table/realm/DSCP/groups, link/proto address helpers, global `numeric`.
- **Dependencies:** `asm/types.h`.
- **Integration role:** Central naming/pretty-print/parsing utility for CLI arguments and output.
- **Risks:** Ambiguity or fallback behavior when unknown names/IDs are encountered.
- **Study notes:** Check how `numeric` toggles raw ID output vs symbolic names.

### `sources/base-system/iproute2/include/rtm_map.h`
- **Purpose:** Route type/realm conversion API subset.
- **Important symbols/config:** `rtnl_rtntype_n2a/a2n`, `get_rt_realms_or_raw`.
- **Dependencies:** `__u32` type from include context.
- **Integration role:** Specialized helpers for route message/type parsing paths.
- **Risks:** Similar include-order type dependency as other minimal headers.
- **Study notes:** Inspect how raw realm parsing fallback is handled in callers.

### `sources/base-system/iproute2/include/selinux.h`
- **Purpose:** SELinux abstraction header with stubs when SELinux support is absent.
- **Important symbols/config:** `HAVE_SELINUX` conditional include vs fallback function declarations.
- **Dependencies:** system SELinux headers when enabled.
- **Integration role:** Lets code compile with optional SELinux integration without pervasive `#ifdef`s in callers.
- **Risks:** Stub implementations must mimic expected semantics or callers may mis-handle security context logic.
- **Study notes:** Verify where fallback symbols are defined and what return codes they use.

### `sources/base-system/iproute2/include/sha1.h`
- **Purpose:** SHA-1 API declaration and constants.
- **Important symbols/config:** `SHA1_DIGEST_SIZE`, `SHA1_BLOCK_SIZE`, `sha1(...)`.
- **Dependencies:** `linux/types.h`, `stddef.h`.
- **Integration role:** Provides in-tree hashing utility for components needing deterministic digesting.
- **Risks:** SHA-1 is cryptographically weak; acceptable only for non-security-critical identification/integrity uses.
- **Study notes:** Locate call sites to confirm usage context is non-adversarial.

### `sources/base-system/iproute2/include/utils.h`
- **Purpose:** Large common utility header for parsing, formatting, globals, time/size/rate conversion, command helpers, cgroup helpers, and misc macros.
- **Important symbols/config:** global CLI state vars (`json`, `numeric`, `human_readable`, etc.), `inet_prefix`, argument-walk macros (`NEXT_ARG*`), time constants, many parse/format helpers, mapping parsers, indentation helpers, cgroup helpers, `drop_cap`, batch execution.
- **Dependencies:** standard libs + local core headers (`libnetlink.h`, `ll_map.h`, `rtm_map.h`, `json_print.h`).
- **Integration role:** Central shared toolbox across nearly all iproute2 commands.
- **Risks:** High coupling/global-state surface; include-order and macro collisions possible (`min/max/offsetof` redefs).
- **Study notes:** For behavior debugging, first inspect which global flags are set and where parse helpers are used.

### `sources/base-system/iproute2/include/version.h`
- **Purpose:** Compile-time version string.
- **Important symbols/config:** `static const char version[] = "7.0.0";`.
- **Dependencies:** none.
- **Integration role:** Exposes user-visible/build-identification version.
- **Risks:** Static header-defined symbol can duplicate per TU (intended for internal use, not global linkage).
- **Study notes:** Track where printed to users (e.g., `-V` paths).

### `sources/base-system/iproute2/include/xt-internal.h`
- **Purpose:** Internal xtables support declarations (module loading, AF metadata, match/target discovery state).
- **Important symbols/config:** `XT_LIB_DIR`, `struct afinfo`, `enum xt_tryload`, internal globals (`xtables_matches/targets`, `lib_dir`), `find_match/find_target`, `_init`.
- **Dependencies:** xtables ecosystem and kernel netfilter headers via consumers.
- **Integration role:** Bridges iptables extension loading and runtime selection logic in internal code.
- **Risks:** Internal ABI-like expectations with dynamically loaded extensions and constructor behavior.
- **Study notes:** Distinguish this internal header from public `xtables.h` API surface.

### `sources/base-system/iproute2/include/xtables.h`
- **Purpose:** Main userspace xtables extension API/ABI definitions (matches, targets, option parsing framework, registration, translation hooks).
- **Important symbols/config:** option typing (`enum xt_option_type`), flags (`XTOPT_*`), parse call structs, `xtables_match/xtables_target` structs with callbacks, registration/find/load APIs, formatting constants, version-conditional fields (`XTABLES_VERSION_CODE >= 12`).
- **Dependencies:** netfilter kernel headers, sockets/types, `xtables-version.h`.
- **Integration role:** Core contract between iptables frontend and extension modules.
- **Risks:** ABI sensitivity is explicitly called out; structure/layout/callback changes can break extensions.
- **Study notes:** When analyzing extension behavior, focus on `x6_options` + `x6_parse/x6_fcheck` path and loader (`xtables_find_*`).

