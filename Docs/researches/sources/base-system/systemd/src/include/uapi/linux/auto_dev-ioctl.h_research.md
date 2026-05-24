# Research: sources/base-system/systemd/src/include/uapi/linux/auto_dev-ioctl.h

Source group: `group-008670-729bd1e11f75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/include/uapi/linux/.clang-format`
- **Purpose:** Disables clang-format for this directory subtree (`DisableFormat: true`), preserving imported UAPI header formatting.
- **Important configuration:** Single YAML key `DisableFormat: true`.
- **Dependencies:** None.
- **Integration role:** Prevents automated formatting tools from rewriting kernel-sourced headers.
- **Risks:** Local style/lint tools may appear inconsistent with repo formatting norms.
- **Study notes:** Treat files here as ABI-source artifacts, not style-normalized project code.

### `sources/base-system/systemd/src/include/uapi/linux/auto_dev-ioctl.h`
- **Purpose:** Userspace ABI for autofs device ioctls (`/dev/autofs`) with one common request struct.
- **Important symbols/config:** `struct autofs_dev_ioctl`, `init_autofs_dev_ioctl()`, `AUTOFS_DEV_IOCTL_*` command constants/macros, version fields `*_VERSION_MAJOR/MINOR`.
- **Dependencies:** `<linux/auto_fs.h>`, `<linux/string.h>`, ioctl macros via `AUTOFS_IOCTL`.
- **Integration role:** Control plane between automount daemon and kernel (open mount fd, ready/fail, timeout, expire, ismountpoint checks).
- **Risks:** ABI strictness (`size`, union member choice, flexible `path[]`) and version mismatch handling; incorrect `size`/fd causes ioctl failures.
- **Study notes:** Track command namespace overlap with legacy autofs ioctls and verify struct sizing/alignment in mixed 32/64-bit userspace.

### `sources/base-system/systemd/src/include/uapi/linux/auto_fs.h`
- **Purpose:** Core autofs protocol and legacy ioctl ABI definitions.
- **Important symbols/config:** protocol versions (`AUTOFS_PROTO_*`), packet structs (`autofs_packet_*`, v5 packet unions), ioctl commands (`AUTOFS_IOC_*`), type flags (`AUTOFS_TYPE_*`), expire behavior flags.
- **Dependencies:** `<linux/types.h>`, `<linux/limits.h>`, `<sys/ioctl.h>`.
- **Integration role:** Defines daemon<->kernel message formats and mount/expire control operations.
- **Risks:** `autofs_wqt_t` size compatibility across architectures is ABI-critical; protocol version/subversion handling can break daemon interoperability.
- **Study notes:** Separate “pipe packet protocol” vs “ioctl control” paths when tracing autofs behavior.

### `sources/base-system/systemd/src/include/uapi/linux/batman_adv.h`
- **Purpose:** UAPI for batman-adv mesh networking via generic netlink/rtnetlink attributes and commands.
- **Important symbols/config:** `BATADV_NL_NAME`, multicast groups, large enums for attrs (`batadv_nl_attrs`), commands (`batadv_nl_commands`), TT/multicast/gateway flags, tp-meter statuses, IFLA attrs.
- **Dependencies:** None directly in this header.
- **Integration role:** Stable contract for userspace tools to query/modify mesh state, interfaces, translation tables, multicast/gateway settings.
- **Risks:** Enum growth requires strict policy synchronization (`update policy in netlink.c` comments); userspace must tolerate unknown attrs/commands.
- **Study notes:** Prioritize attr/command mapping tables when auditing tool compatibility.

### `sources/base-system/systemd/src/include/uapi/linux/bpf_common.h`
- **Purpose:** Classic BPF opcode class/field macros shared by socket filter style BPF consumers.
- **Important symbols/config:** `BPF_CLASS/SIZE/MODE/OP/SRC`, opcode constants, `BPF_MAXINSNS` default `4096`.
- **Dependencies:** None.
- **Integration role:** Bitfield decode/encode helpers used by cBPF/eBPF-related headers and code generators.
- **Risks:** Mixing cBPF vs eBPF opcode expectations; relying on default `BPF_MAXINSNS` when kernel policy may differ.
- **Study notes:** Use as low-level opcode vocabulary; higher-level eBPF helpers live elsewhere.

### `sources/base-system/systemd/src/include/uapi/linux/bpf_insn.h`
- **Purpose:** Macro mini-library to build `struct bpf_insn` instruction sequences.
- **Important symbols/config:** `BPF_ALU*`, `BPF_MOV*`, `BPF_LD_IMM64*`, `BPF_LD_MAP_FD`, load/store/jump/atomic macros, `BPF_EXIT_INSN`.
- **Dependencies:** Requires `struct bpf_insn` and opcode constants from other BPF headers.
- **Integration role:** Lets userspace construct verifier-ready instruction arrays without manual bit packing.
- **Risks:** Macro misuse (wrong size/op combinations, off-by-one jump offsets) creates verifier rejects; pseudo-instructions (`BPF_PSEUDO_MAP_FD`) are context-sensitive.
- **Study notes:** Validate generated instruction streams against kernel verifier logs.

### `sources/base-system/systemd/src/include/uapi/linux/btrfs.h`
- **Purpose:** Primary userspace ioctl ABI for Btrfs filesystem management and advanced operations.
- **Important symbols/config:** ioctl magic `0x94`; many ioctl structs for subvol/snapshot, scrub, balance, qgroups, send/receive, dedupe, encoded I/O, feature flags; `BTRFS_IOC_*` command set.
- **Dependencies:** `<linux/types.h>`, `<linux/ioctl.h>`, `<linux/fs.h>`.
- **Integration role:** Contract used by tools (`btrfs-progs`, admins, services) for operational control and metadata queries.
- **Risks:** Large ABI surface with fixed-size/padded structs; flag masks must match per-ioctl supported bits; capability requirements (e.g., encoded I/O) and kernel-version feature drift.
- **Study notes:** Group ioctls by subsystem (balance/scrub/quota/send) before tracing behavior; watch comments about introduced kernel versions.

### `sources/base-system/systemd/src/include/uapi/linux/btrfs_tree.h`
- **Purpose:** On-disk Btrfs tree/key/structure definitions exposed for tree-search and low-level tooling.
- **Important symbols/config:** object IDs, key types, packed structs (`btrfs_super_block`, `btrfs_header`, `btrfs_root_item`, extent/chunk/dev items), feature flags and block-group profile bits.
- **Dependencies:** `<linux/btrfs.h>`, `<linux/types.h>`, `<stddef.h>`.
- **Integration role:** Defines wire/disk layout semantics for metadata parsing and compatibility checks.
- **Risks:** Endianness (`__le*`) and packed-layout assumptions are critical; changing constants/struct interpretation risks filesystem corruption or parser bugs.
- **Study notes:** Treat as schema, not ordinary structs; verify any parser against key-type/objectid combinations.

### `sources/base-system/systemd/src/include/uapi/linux/capability.h`
- **Purpose:** Linux process/file capability UAPI and versioned data formats.
- **Important symbols/config:** `_LINUX_CAPABILITY_VERSION_{1,2,3}`, `__user_cap_*` structs, VFS xattr cap revisions, `CAP_*` enumeration up to `CAP_CHECKPOINT_RESTORE`, helpers `CAP_TO_INDEX/MASK`.
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Used by libc/libcap/security tooling and kernel interfaces (`capget/capset`, file xattrs).
- **Risks:** Version/revision mismatches and namespace-rootid semantics (v3 file caps) can cause privilege handling bugs.
- **Study notes:** Distinguish process capability sets vs file capabilities on xattrs.

### `sources/base-system/systemd/src/include/uapi/linux/cfm_bridge.h`
- **Purpose:** Constants and basic enums/headers for bridge CFM (Connectivity Fault Management) CCM handling.
- **Important symbols/config:** CFM frame/TLV lengths and offsets, `br_cfm_common_hdr`, opcode/domain/direction/interval enums.
- **Dependencies:** `<linux/types.h>`, `<linux/if_ether.h>`.
- **Integration role:** Shared definitions for kernel/userspace bridge CFM control and frame interpretation.
- **Risks:** Hard-coded offsets/lengths are protocol-sensitive; misuse can produce malformed CCM frames.
- **Study notes:** Map constants to IEEE 802.1ag/CFM frame fields during packet analysis.

### `sources/base-system/systemd/src/include/uapi/linux/const.h`
- **Purpose:** Cross C/assembly constant typing and arithmetic helper macros.
- **Important symbols/config:** `_AC/_AT`, `_UL/_ULL`, `_BITUL/_BITULL/_BIT128`, alignment and division helpers (`__ALIGN_KERNEL*`, `__KERNEL_DIV_ROUND_*`).
- **Dependencies:** compiler/`__ASSEMBLY__` context.
- **Integration role:** Foundation macros used widely across UAPI/kernel headers for portable constants.
- **Risks:** Macro side effects/type promotions if used with expressions having side effects.
- **Study notes:** Understand C-vs-asm branches before reusing in shared headers.

### `sources/base-system/systemd/src/include/uapi/linux/coredump.h`
- **Purpose:** Defines kernel<->userspace coredump socket negotiation protocol.
- **Important symbols/config:** request/ack structs (`coredump_req`, `coredump_ack`), feature masks (`COREDUMP_*`), protocol size constants, result markers (`enum coredump_mark`).
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Allows coredump server to choose kernel/userspace dump behavior and reject/ack policies safely.
- **Risks:** Size/mask validation strictness; invalid ack size or conflicting mask leads marker-based failure.
- **Study notes:** Follow handshake order: read req, bound ack size to `size_ack`, only set supported mask bits.

### `sources/base-system/systemd/src/include/uapi/linux/dm-ioctl.h`
- **Purpose:** Device-mapper ioctl ABI for creating/managing dm devices and tables.
- **Important symbols/config:** core structs (`dm_ioctl`, `dm_target_spec`, `dm_name_list`, etc.), command enums/macros (`DM_*`), version tuple (`4.27.0`), extensive flag bits (`DM_*_FLAG`).
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Control interface used by LVM, cryptsetup, multipath, and dm tooling.
- **Risks:** Buffer layout/offset fields (`data_size`, `data_start`, `next`) are easy to misuse; flag semantics vary by ioctl; uevent cookie/event number dual-use can confuse clients.
- **Study notes:** Parse command lifecycle by level (top/device/table) when tracing dm state transitions.

### `sources/base-system/systemd/src/include/uapi/linux/ethtool.h`
- **Purpose:** Large UAPI for network device feature/link/settings/stats/configuration via ioctl commands.
- **Important symbols/config:** deprecated vs modern link APIs (`ethtool_cmd` vs `ethtool_link_settings`), command IDs `ETHTOOL_*`, many structs for coalesce/rings/channels/RSS/FEC/module/flow rules, link mode bit index enum.
- **Dependencies:** `<linux/const.h>`, `<linux/typelimits.h>`, `<linux/types.h>`, `<linux/if_ether.h>`.
- **Integration role:** Primary userspace contract for NIC capabilities, tuning, telemetry, and feature negotiation.
- **Risks:** Very high ABI complexity; reserved fields must be zeroed; legacy/new API mixing can break compatibility; variable-length struct handshakes are error-prone.
- **Study notes:** Start from command families (link, offload, stats, RSS, module, PSE/FEC) and explicitly track deprecated pathways.

### `sources/base-system/systemd/src/include/uapi/linux/fib_rules.h`
- **Purpose:** Netlink policy-routing rule header (FIB rules).
- **Important symbols/config:** `fib_rule_hdr`, UID/port range structs, rule flags (`FIB_RULE_*`), attribute enum (`FRA_*`), actions (`FR_ACT_*`).
- **Dependencies:** `<linux/types.h>`, `<linux/rtnetlink.h>`.
- **Integration role:** Used by `ip rule` and routing daemons to program route selection policies.
- **Risks:** Attribute/action mismatches and detached-interface flags can create hard-to-debug routing outcomes.
- **Study notes:** Correlate `FRA_*` selectors with lookup order and table selection (`FR_ACT_TO_TBL`, `FRA_GOTO`).

### `sources/base-system/systemd/src/include/uapi/linux/filter.h`
- **Purpose:** Classic socket filter (cBPF) program structures and ancillary-load definitions.
- **Important symbols/config:** `sock_filter`, `sock_fprog`, `BPF_STMT/BPF_JUMP`, `BPF_MEMWORDS`, ancillary offsets (`SKF_AD_*`, `SKF_NET_OFF`, `SKF_LL_OFF`).
- **Dependencies:** `<linux/types.h>`, `<linux/bpf_common.h>`.
- **Integration role:** ABI for `SO_ATTACH_FILTER` and classic packet filtering paths.
- **Risks:** cBPF limitations (jump logic, fixed scratch memory) and ancillary offset misuse can cause verifier/runtime reject.
- **Study notes:** Distinguish this cBPF interface from eBPF program loading APIs.

### `sources/base-system/systemd/src/include/uapi/linux/fou.h`
- **Purpose:** Auto-generated generic netlink UAPI for FOU/GUE encapsulation configuration.
- **Important symbols/config:** family name/version (`FOU_GENL_NAME`, `FOU_GENL_VERSION`), encapsulation types, attrs (`FOU_ATTR_*`), commands (`FOU_CMD_*`).
- **Dependencies:** Generated from `Documentation/netlink/specs/fou.yaml`.
- **Integration role:** Stable message schema for userspace tools configuring fou ports/endpoints.
- **Risks:** Auto-generated schema drift if userspace assumes fixed attr sets; must handle unknown attrs/commands forward-compatibly.
- **Study notes:** Treat YAML netlink spec as authoritative source when reconciling behavior.

