# Research: sources/base-system/iproute2/lib/json_print_math.c

Source group: `group-003341-611e28685601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iproute2/lib/Makefile`
- **Purpose:** Builds core static libraries `libnetlink.a` and `libutil.a` for iproute2 `lib/`.
- **Important symbols/config:** `UTILOBJ`, `NLOBJ`, feature gates `HAVE_ELF`, `HAVE_LIBBPF`, `HAVE_SELINUX`, `HAVE_MNL`, `CFLAGS += -fPIC`.
- **Dependencies:** Pulls `../config.mk`; object lists include BPF, JSON, netlink, namespace, fs, bridge helpers.
- **Integration role:** Central build switchboard deciding which implementation files are compiled into libraries consumed by iproute2 tools.
- **Risks:** Feature-conditional object inclusion can silently change runtime behavior across build environments.

### `sources/base-system/iproute2/lib/bpf_glue.c`
- **Purpose:** Small compatibility layer unifying raw BPF syscall path and libbpf-assisted path.
- **Important symbols/config:** `bpf()`, `bpf_program_attach()`, `get_libbpf_version()`, compile guards `HAVE_LIBBPF`, `LIBBPF_DYNAMIC`, `__NR_bpf`.
- **Dependencies:** `bpf_util.h`, optional `<bpf/bpf.h>`, `/proc/self/maps` parsing for runtime libbpf version discovery.
- **Integration role:** Shared entrypoints used by legacy and libbpf loaders.
- **Risks:** Runtime libbpf version parsing is heuristic; fixed-size version buffer (`10`) can truncate unusual SONAME suffixes.

### `sources/base-system/iproute2/lib/bpf_legacy.c`
- **Purpose:** Full legacy eBPF/cBPF parser, loader, map manager, pinning hierarchy manager, ELF/BTF relocation engine, and fd passing over UDS.
- **Important symbols/config:** `bpf_do_parse`, `bpf_do_load`, `bpf_obj_open`, `bpf_graft_map`, `bpf_prog_load_dev`, `bpf_fetch_*` ELF pipeline, `bpf_get_work_dir`, pinning modes (`PIN_*`), compile guards `HAVE_ELF`/`HAVE_LIBBPF`.
- **Dependencies:** libelf/gelf (optional), kernel BPF syscalls, `/proc/*` introspection, mount/sysfs/procfs APIs, `sha1`, `json_print`, `bpf_elf.h`, `bpf_scm.h`.
- **Integration role:** Core non-libbpf implementation and also compatibility metadata provider for libbpf path (exported `iproute2_*` helpers under `HAVE_LIBBPF`).
- **Risks:** Very large stateful codepath with many kernel/FS assumptions (mount permissions, procfs fields, ELF/BTF shape); static global context (`__ctx`) suggests non-reentrant behavior.

### `sources/base-system/iproute2/lib/bpf_libbpf.c`
- **Purpose:** libbpf-based object loader with compatibility hooks for iproute2 legacy map pinning/map-in-map/tail-call conventions.
- **Important symbols/config:** `iproute2_load_libbpf`, `load_bpf_object`, `handle_legacy_maps`, `update_legacy_tail_call_maps`, `silent_print` warning filter.
- **Dependencies:** `<bpf/libbpf.h>`, `<bpf/bpf.h>`, legacy helper APIs (`iproute2_*` from `bpf_legacy.c`).
- **Integration role:** Preferred modern load path when `HAVE_LIBBPF`; preserves legacy object semantics.
- **Risks:** Compatibility bridging is complex (manual map create/reuse + libbpf autoload tuning); behavior depends on libbpf version macros.

### `sources/base-system/iproute2/lib/bridge.c`
- **Purpose:** Printing helpers for bridge VLAN stats/flags and multicast querier state.
- **Important symbols/config:** `bridge_print_vlan_flags`, `bridge_print_vlan_stats*`, `bridge_print_mcast_querier_state`.
- **Dependencies:** bridge netlink attrs (`BRIDGE_*`), `json_print`/`utils` output helpers.
- **Integration role:** Shared formatter used by bridge-related user commands for text+JSON output.
- **Risks:** Output correctness depends on expected attr presence/types; mostly presentation logic.

### `sources/base-system/iproute2/lib/cg_map.c`
- **Purpose:** Builds and serves a cache mapping cgroup v2 IDs to cgroup paths.
- **Important symbols/config:** hash table `id_head[1024]`, lazy init in `cg_id_to_path`, `nftw` walk with `FTW_MOUNT`.
- **Dependencies:** `find_cgroup2_mount`, `get_cgroup2_id`, `get_cgroup2_path` from fs helpers; hlist utilities.
- **Integration role:** Fast repeated cgroup ID→path resolution for displays/diagnostics.
- **Risks:** Global mutable cache with no teardown/locking; partial failures produce `"unreachable:<id>"` fallback.

### `sources/base-system/iproute2/lib/color.c`
- **Purpose:** Color output policy and ANSI colorized printing primitives.
- **Important symbols/config:** `default_color_opt`, `check_enable_color`, `matches_color`, `color_fprintf`, `NO_COLOR`, `COLORFGBG`.
- **Dependencies:** tty detection (`isatty`), global config `CONF_COLOR`, attr enums in `color.h`.
- **Integration role:** Shared output styling backend used by `json_print` and command formatters.
- **Risks:** Global process-wide state (`color_is_enabled`, `is_dark_bg`); palette heuristic from `COLORFGBG` may mis-detect terminals.

### `sources/base-system/iproute2/lib/coverity_model.c`
- **Purpose:** Placeholder/model file for Coverity Scan behavior modeling.
- **Important symbols/config:** No functional symbols; comments describe modeling constraints.
- **Dependencies:** Coverity workflow (external).
- **Integration role:** Static analysis support artifact, not runtime code.
- **Risks:** Stale model can hide or fail to suppress findings if not kept in sync.

### `sources/base-system/iproute2/lib/escape.c`
- **Purpose:** Sanitizes/escapes possibly invalid or control-character text, UTF-8 aware.
- **Important symbols/config:** `UTF_tab`, `ESC_tab`, `escape_str`, `esc_all`, `esc_ctl`.
- **Dependencies:** locale encoding via `nl_langinfo(CODESET)`.
- **Integration role:** Defensive output hygiene for user-facing strings.
- **Risks:** UTF handling is table-based and conservative; malformed byte sequences become `'?'`.

### `sources/base-system/iproute2/lib/exec.c`
- **Purpose:** Executes subcommands with optional fork/wait and optional setup hook.
- **Important symbols/config:** `cmd_exec(cmd, argv, do_fork, setup, arg)`.
- **Dependencies:** `fork`, `waitpid`, `execvp`, optional namespace/setup helpers.
- **Integration role:** Common command-dispatch execution primitive.
- **Risks:** Parent exits on abnormal child termination in fork mode; minimal error recovery by design.

### `sources/base-system/iproute2/lib/fs.c`
- **Purpose:** Filesystem/process helpers: cgroup2 mount discovery/mounting, cgroup id/path conversion, recursive path creation, process/task name lookup.
- **Important symbols/config:** `find_cgroup2_mount`, `get_cgroup2_id`, `get_cgroup2_path`, `make_path`, `get_command_name`, `get_task_name`; fallback syscalls when `HAVE_HANDLE_AT` absent.
- **Dependencies:** `/proc/mounts`, mount syscalls, handle-based APIs (`name_to_handle_at`, `open_by_handle_at`), cgroup2 FS expectations.
- **Integration role:** Base utility layer used by cgroup mapping and other tooling.
- **Risks:** Requires kernel/filesystem support for file handles; mount/mountpoint assumptions may fail in restricted containers.

### `sources/base-system/iproute2/lib/inet_proto.c`
- **Purpose:** Converts IP protocol numbers and names.
- **Important symbols/config:** `inet_proto_n2a`, `inet_proto_a2n`, static caches.
- **Dependencies:** libc protocol DB (`getprotobynumber`, `getprotobyname`), global `numeric`.
- **Integration role:** Shared parser/formatter for protocol fields in CLI.
- **Risks:** Static cache is process-global and not thread-safe; name resolution depends on system protocol DB.

### `sources/base-system/iproute2/lib/json_print.c`
- **Purpose:** Unified printing abstraction for plain-text vs JSON output with optional color.
- **Important symbols/config:** lifecycle (`new_json_obj*`, `delete_json_obj*`), context detection (`is_json_context`), typed `print_color_*` family, `print_nl`, `print_color_rate`.
- **Dependencies:** `json_writer`, `color_fprintf`, globals like `pretty`.
- **Integration role:** Central formatting API used across iproute2 commands.
- **Risks:** Global writer pointer `_jw` implies single active JSON stream context.

### `sources/base-system/iproute2/lib/json_print_math.c`
- **Purpose:** Size formatting helpers (human-readable units) integrated with JSON/plain output.
- **Important symbols/config:** `sprint_size`, `print_color_size`.
- **Dependencies:** math (`rint`, `fabs`), print helpers.
- **Integration role:** Small utility extension for numeric presentation.
- **Risks:** `print_color_size` prints JSON via `print_color_uint` despite `__u64` input (possible truncation on large values).

### `sources/base-system/iproute2/lib/json_writer.c`
- **Purpose:** Lightweight streaming JSON emitter handling commas, nesting, escaping, and optional pretty formatting.
- **Important symbols/config:** `jsonw_new/destroy`, `jsonw_start/end_{object,array}`, `jsonw_name`, typed writers (`jsonw_uint`, `jsonw_string_field`, etc.).
- **Dependencies:** stdio/assert/malloc; no external JSON library.
- **Integration role:** Low-level JSON backend consumed by `json_print`.
- **Risks:** Asserts depth correctness; misuse can abort in debug/assert-enabled builds.

### `sources/base-system/iproute2/lib/libgenl.c`
- **Purpose:** Generic netlink family and multicast-group resolution helpers built on rtnetlink transport.
- **Important symbols/config:** `genl_resolve_family`, `genl_add_mcast_grp`, `genl_init_handle`.
- **Dependencies:** `libnetlink` request/reply helpers, genetlink control attrs.
- **Integration role:** Enables higher-level components to discover GENL family IDs and subscribe to groups.
- **Risks:** Manual attribute parsing; limited diagnostics when kernel replies are malformed.

### `sources/base-system/iproute2/lib/libnetlink.c`
- **Purpose:** Core netlink transport library: socket setup, request builders, send/recv/talk, dump loops, attr encoding/decoding, extack handling.
- **Important symbols/config:** `rtnl_open*`, `rtnl_talk*`, `rtnl_dump_filter*`, `addattr*`, `parse_rtattr*`, `nl_dump_ext_ack*`; optional `HAVE_LIBMNL` path.
- **Dependencies:** netlink kernel APIs, optional libmnl for detailed extack parsing, `json_print` in some flows.
- **Integration role:** Foundation networking IPC layer used throughout iproute2.
- **Risks:** Large critical-path code with many protocol branches; global `rcvbuf`; behavior differs when libmnl is unavailable.

### `sources/base-system/iproute2/lib/ll_addr.c`
- **Purpose:** Link-layer address text/binary conversions (MAC-like, tunnel IPv4/IPv6 special cases).
- **Important symbols/config:** `ll_addr_n2a`, `ll_addr_a2n`.
- **Dependencies:** ARP hardware type constants, inet conversion helpers.
- **Integration role:** Shared parser/formatter for neighbor/link commands.
- **Risks:** `ll_addr_a2n` mutates parsed string segments (writes `'\0'` through colon splits).

### `sources/base-system/iproute2/lib/ll_map.c`
- **Purpose:** Interface index/name/type/flags cache with support for alternative interface names.
- **Important symbols/config:** hash tables `idx_head`/`name_head`, `ll_remember_index`, `ll_index_to_name`, `ll_name_to_index`, `ll_init_map`.
- **Dependencies:** netlink link dump (`libnetlink`), hlist/list helpers, ifindex syscalls.
- **Integration role:** Reduces repeated kernel lookups and normalizes name/index resolution for CLI components.
- **Risks:** Global mutable cache and mixed invalidation paths; `ll_drop_by_index` appears to remove parent only (altname lifecycle must stay consistent).

### `sources/base-system/iproute2/lib/ll_proto.c`
- **Purpose:** Ethernet protocol ID↔name mapping table and converters.
- **Important symbols/config:** static `llproto_names[]`, `ll_proto_n2a`, `ll_proto_a2n`.
- **Dependencies:** kernel `ETH_P_*` constants, generic `proto_n2a/proto_a2n`.
- **Integration role:** Protocol field decoding in packet/link displays.
- **Risks:** Static table completeness depends on maintained constant list.

### `sources/base-system/iproute2/lib/ll_types.c`
- **Purpose:** ARPHRD link-type ID to human-readable name conversion.
- **Important symbols/config:** `ll_type_n2a`, static `arphrd_names[]`, `numeric` fallback.
- **Dependencies:** `linux/if_arp.h`, global numeric mode.
- **Integration role:** Interface type display across tools.
- **Risks:** Name table is static; unknown values are shown numerically.

### `sources/base-system/iproute2/lib/mnl_utils.c`
- **Purpose:** Utility layer around libmnl for NETLINK/GENL sockets, message prep, callback orchestration, family/policy discovery.
- **Important symbols/config:** `mnlu_socket_open`, `mnlu_msg_prepare`, `mnlu_gen_socket_open`, `mnlu_gen_cmd_dump_policy`, fallback `mnl_attr_get_uint`.
- **Dependencies:** libmnl, genetlink control API, extack dump helpers from `libnetlink`.
- **Integration role:** Shared modern netlink helper stack for modules using libmnl instead of raw rtnetlink wrappers.
- **Risks:** Error paths rely on errno semantics from kernel/netlink subsystem; policy dump support can be kernel-version dependent.

### `sources/base-system/iproute2/lib/mnlg.c`
- **Purpose:** Higher-level generic-netlink helpers on top of `mnlu_gen_socket`, mainly multicast group subscription by name.
- **Important symbols/config:** `mnlg_socket_group_add`, `mnlg_socket_send`, `mnlg_socket_get_fd`.
- **Dependencies:** libmnl attribute parsing, GENL control family attrs.
- **Integration role:** Convenience API for GENL consumers to join groups without manual CTRL parsing.
- **Risks:** Fails hard on missing/invalid group metadata; depends on family exposing `CTRL_ATTR_MCAST_GROUPS`.

### `sources/base-system/iproute2/lib/mpls_ntop.c`
- **Purpose:** MPLS label stack binary-to-text conversion.
- **Important symbols/config:** `mpls_ntop1`, `mpls_ntop`.
- **Dependencies:** `linux/mpls.h`, network byte-order conversion.
- **Integration role:** Display path for MPLS addresses/labels.
- **Risks:** Buffer exhaustion returns `NULL` and sets `errno` to negative `E2BIG` style value.

### `sources/base-system/iproute2/lib/mpls_pton.c`
- **Purpose:** MPLS label stack text-to-binary parsing.
- **Important symbols/config:** `mpls_pton1`, `mpls_pton`.
- **Dependencies:** `linux/mpls.h`, `strtoul`.
- **Integration role:** Input parsing for MPLS route/label commands.
- **Risks:** Hard upper bound by output buffer label count; prints error to stderr for too many labels.

### `sources/base-system/iproute2/lib/names.c`
- **Purpose:** Generic ID→name database loader and lookup using hash buckets.
- **Important symbols/config:** `db_names_alloc/load/free`, `id_to_name`, parser `read_id_name`.
- **Dependencies:** flat config files with `id name` formats.
- **Integration role:** Reusable mini-DB utility for subsystems with external mapping files.
- **Risks:** Fixed hash size (256) and no dedup/conflict handling beyond insertion order.

### `sources/base-system/iproute2/lib/namespace.c`
- **Purpose:** Network namespace switching, enumeration, fd resolution, and NSID mapping helpers.
- **Important symbols/config:** `netns_switch`, `netns_get_fd`, `netns_foreach`, `netns_id_from_name`, `set_netns_id_from_name`, `netns_name_from_id`.
- **Dependencies:** `setns`, `unshare`, mount operations, `/var/run/netns`, rtnetlink NSID messages.
- **Integration role:** Core namespace operations used by commands that target non-root netns contexts.
- **Risks:** Requires privileges for `setns`/mount; manipulates mount namespace and `/sys`, so failures can leave partial environment setup.

### `sources/base-system/iproute2/lib/ppp_proto.c`
- **Purpose:** PPP protocol ID↔name conversions.
- **Important symbols/config:** `ppp_proto_names[]`, `ppp_proto_n2a`, `ppp_proto_a2n`.
- **Dependencies:** `linux/ppp_defs.h`, generic proto conversion helpers.
- **Integration role:** Parsing/printing PPP protocol selectors.
- **Risks:** Static mapping coverage only for listed constants.

### `sources/base-system/iproute2/lib/rt_names.c`
- **Purpose:** Main rtnetlink naming database system for route protocols/scopes/tables/DS fields/groups/netlink protocols/protodown reasons.
- **Important symbols/config:** global `numeric`; multiple init/lookup pairs (`rtnl_rtprot_*`, `rtnl_rttable_*`, `rtnl_dsfield_*`, etc.); layered config loading from `CONF_USR_DIR` + `CONF_ETC_DIR` + `*.d`.
- **Dependencies:** config files (`rt_protos`, `rt_tables`, etc.), hash/tab initializers.
- **Integration role:** Canonical name resolution backend used broadly across iproute2 CLI parsing and display.
- **Risks:** Many global lazy-init tables/caches, no synchronization; behavior depends on filesystem config precedence.

### `sources/base-system/iproute2/lib/selinux.c`
- **Purpose:** Stub SELinux API implementation when SELinux support is not enabled.
- **Important symbols/config:** `is_selinux_enabled`, `getpidcon`, `getfilecon`, `setexecfilecon`, etc., all return disabled/error behavior.
- **Dependencies:** `selinux.h` interface expectations.
- **Integration role:** Keeps callers linkable with predictable “SELinux unavailable” semantics.
- **Risks:** Callers must correctly handle stub failures; otherwise policy-dependent features silently degrade.

### `sources/base-system/iproute2/lib/sha1.c`
- **Purpose:** In-tree SHA-1 implementation used for deterministic object hashing.
- **Important symbols/config:** `sha1()`, internal `sha1_blocks`, round macros, constants `sha1_K`.
- **Dependencies:** endian helpers (`htonl`, `htonll`), `sha1.h`.
- **Integration role:** Used by BPF legacy loader (e.g., object UID derivation for pinning paths).
- **Risks:** Macro-heavy crypto code is correctness-sensitive; no runtime self-test in this file.

