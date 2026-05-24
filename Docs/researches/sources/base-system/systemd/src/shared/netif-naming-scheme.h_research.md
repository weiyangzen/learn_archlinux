# Research: sources/base-system/systemd/src/shared/netif-naming-scheme.h

Source group: `group-008819-a5adb2c9ef16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/mount-util.c`
- Purpose: Core mount/unmount utility implementation for systemd shared code, including recursive unmount/remount, root switching, mount namespace injection, idmapped remounts, submount cloning/binding, credentials FS setup, and mount metadata queries.
- Important symbols/config: `umount_recursive_full()`, `bind_remount_recursive_with_mountinfo()`, `mount_switch_root_full()`, `mount_in_namespace()` (+ legacy path), `mount_fd_clone()`, `make_userns()`, `remount_idmap_fd()`, `get_sub_mounts()`, `make_fsmount()`, `path_get_mount_info_at()`; compile-time gates like `HAVE_LIBMOUNT`; mount API helpers (`open_tree`, `mount_setattr`, `move_mount`, `fsopen/fsmount`).
- Dependencies/integration: Heavy integration with libmount, namespace/pid helpers (`PidRef`, `namespace_fork`), image dissection/verity (`dissect-image`), filesystem/path helpers, and logging/error wrappers. This file is a central backend used by higher-level container/rootfs/network namespace setup code.
- Risks: Many race-prone operations over live mount trees; fallback paths depend on kernel feature level; mixed strict-vs-lenient error handling can hide partial failures (especially submount remounts); static `skip_mount_set_attr` mutates process-global behavior after first unsupported error.
- Study notes: Trace the major flows separately: (1) remount recursion, (2) namespace mount injection (new API vs legacy), (3) idmapped remount sequence, and (4) overlay-related submount transfer helpers.

## `sources/base-system/systemd/src/shared/mount-util.h`
- Purpose: Public/shared interface for mount utility operations implemented in `mount-util.c`.
- Important symbols/config: `SubMount`, `MountInNamespaceFlags`, `RemountIdmapping`; wrappers like `umount_recursive()`, `bind_remount_recursive()`, `mount_switch_root()`, `mount_follow_verbose()` vs `mount_nofollow_verbose()`.
- Dependencies/integration: Exposes APIs to many subsystems (container/runtime setup, image mounting, namespace code, credential fs handling).
- Risks: API surface is large and low-level; callers must understand ownership/lifetime, required kernel features, and semantics around read-only/idmap flags.
- Study notes: Read this first as the map of capabilities, then dive into corresponding implementation blocks in `mount-util.c`.

## `sources/base-system/systemd/src/shared/mstack.c`
- Purpose: Implements “mount stack” assembly from a directory specification (`layer@*`, `rw`, `bind@*`, `robind@*`, `root`) into concrete detached mounts/overlayfs, then attaches to a target root.
- Important symbols/config: `mstack_load_one()`, `mstack_normalize()`, `mstack_open_images()`, `mstack_make_overlayfs()`, `mstack_make_mounts()`, `mstack_bind_mounts()`, `mstack_apply()`; mount type sorting via `mount_compare_func()`.
- Dependencies/integration: Uses image tooling (`dissect-image`, loop devices, `mountfsd` varlink path for userns cases), mount helpers (`mount-util`), directory recursion/pick logic, and overlayfs new mount API (`fsopen/fsconfig/fsmount`).
- Risks: Complex normalization rules can silently transform layout intent (e.g., collapsing single-layer overlay to bind); overlay setup has strong kernel/version constraints and namespace ownership constraints; writable `rw/data` + `rw/work` assumptions are critical.
- Study notes: Understand lifecycle phases: discover entries -> normalize semantics -> open/clone mounts -> build overlay/root -> attach + finalize flags.

## `sources/base-system/systemd/src/shared/mstack.h`
- Purpose: Type definitions and API for mount-stack orchestration.
- Important symbols/config: `MStackFlags` (`MSTACK_MKDIR`, `MSTACK_RDONLY`), `MStackMountType`, `MStackMount`, `MStack`, `MSTACK_INIT`, plus staged API (`load/open_images/make_mounts/bind_mounts/apply`).
- Dependencies/integration: Contract used by callers that need composable rootfs assembly (including image-based layers).
- Risks: Call-order sensitive API; misuse can leave partial mount state or leaked detached mounts if not cleaned.
- Study notes: Treat as a state machine interface; each stage consumes assumptions from the previous stage.

## `sources/base-system/systemd/src/shared/net-condition.c`
- Purpose: Parses and evaluates network matching conditions for config-driven link selection.
- Important symbols/config: `NetMatch` lifecycle (`net_match_clear()`, `net_match_is_empty()`), pattern evaluators (`net_condition_test_strv()`, `net_condition_test_ifname()`, `net_condition_test_property()`), main matcher `net_match_config()`, parser hooks `config_parse_match_*`.
- Dependencies/integration: Relies on `sd-device` properties, fnmatch globbing, net type conversion (`netif-util`), and conf parser callback conventions.
- Risks: Inversion semantics (`!`) and positive-rule logic can be subtle; property parsing requires valid `KEY=VALUE`; wildcard matching may be broader than operators expect.
- Study notes: Validate matching behavior with mixed allow/deny patterns and alternative interface names.

## `sources/base-system/systemd/src/shared/net-condition.h`
- Purpose: Public definitions for network match criteria and parser entry points.
- Important symbols/config: `NetMatch` fields (HW addresses, path/driver/iftype/kind/ifname/property, WLAN attrs), `net_match_config()`, parser prototypes.
- Dependencies/integration: Included by network config consumers and parser registration paths.
- Risks: Matching correctness depends on callers populating all runtime attributes consistently.
- Study notes: Use as schema reference for supported match keys.

## `sources/base-system/systemd/src/shared/netif-naming-scheme.c`
- Purpose: Runtime selection and helper logic for versioned network interface naming schemes.
- Important symbols/config: static `naming_schemes[]` map (`v238`..`v261` + extensions), `naming_scheme_from_name()`, cached `naming_scheme()`, `NAMEPOLICY` lookup tables, filtered sysattr getters honoring `ID_NET_NAME_ALLOW*`.
- Dependencies/integration: Reads kernel cmdline (`net.naming_scheme`) and env (`NET_NAMING_SCHEME`), uses device properties via `device-private`.
- Risks: Global cache means scheme is chosen once per process; precedence rules (`:`-prefixed env) are easy to misread.
- Study notes: Track exactly how unknown schemes fall back and how “latest” is resolved.

## `sources/base-system/systemd/src/shared/netif-naming-scheme.h`
- Purpose: Declares naming-scheme feature flags, cumulative scheme versions, and policy enums.
- Important symbols/config: `NamingSchemeFlags` feature bits and cumulative `NAMING_V*` masks, `naming_scheme_has()`, `NamePolicy` enum, filtered sysattr APIs.
- Dependencies/integration: Central compile-time contract for udev/net_id naming behavior toggles.
- Risks: Changing feature bits impacts persistent naming stability; comments note partial stability due to kernel-side changes.
- Study notes: Read cumulative mask definitions to understand behavioral deltas between scheme versions.

## `sources/base-system/systemd/src/shared/netif-sriov.c`
- Purpose: SR-IOV config model + parser + application helpers (sysfs VF count and netlink VF attributes).
- Important symbols/config: `SRIOV` allocation/indexing by `ConfigSection`, `sr_iov_set_netlink_message()` per attribute, `sr_iov_set_num_vfs()`, validation/dedup (`sr_iov_drop_invalid_sections()`), parser callbacks for VF/VLAN/MAC/link/bools.
- Dependencies/integration: Uses `sd-device` sysattrs, `sd-netlink` message composition, conf parser infra, hash/set containers.
- Risks: VF count changes can be disruptive; behavior differs across drivers (`-EBUSY`/`-ENOENT` handling); conflicting sections are dropped with warnings, which may hide intended config.
- Study notes: Separate concerns: parsing and normalization first, then runtime programming paths (sysfs vs netlink).

## `sources/base-system/systemd/src/shared/netif-sriov.h`
- Purpose: Public SR-IOV types, enums, and APIs.
- Important symbols/config: `SRIOVAttribute`, `SRIOVLinkState`, `SRIOV` struct fields, parser prototypes, setters/getters.
- Dependencies/integration: Used by network link configuration modules that translate `.network`/equivalent settings into kernel operations.
- Risks: Sentinel values (`UINT32_MAX`, `-1`, invalid enums) are semantically meaningful and must be preserved.
- Study notes: Treat struct defaults as part of protocol; many fields are tri-state (unset vs set false/zero).

## `sources/base-system/systemd/src/shared/netif-util.c`
- Purpose: General network interface utility helpers (carrier detection, naming seeds, MAC generation/validation, ifname shortening).
- Important symbols/config: `netif_has_carrier()`, `net_get_type_string()`, `net_get_persistent_name()`, `net_get_unique_predictable_data*()`, `net_verify_hardware_address()`, `net_generate_mac()`, `net_shorten_ifname()`.
- Dependencies/integration: Uses `sd-device`, ARPHRD utilities, machine-id hashing (`sd-id128`, siphash), naming-scheme feature gate (`NAMING_NSPAWN_LONG_HASH`).
- Risks: MAC validation mutates input (clears multicast bit / sets local bit), InfiniBand rules are special-case strict, ifname shortening changes externally visible names.
- Study notes: Focus on deterministic identity generation inputs (machine-id + stable name) and compatibility path for old naming schemes.

## `sources/base-system/systemd/src/shared/netif-util.h`
- Purpose: Header for network utility functions.
- Important symbols/config: Declares carrier, type/name lookup, predictable hash data, MAC handling, and ifname shortening APIs.
- Dependencies/integration: Shared by networkd/udev-related components.
- Risks: Caller must pass correct iftype/address lengths and mutable buffers where required.
- Study notes: Pairs directly with `netif-util.c`; no extra policy beyond signatures.

## `sources/base-system/systemd/src/shared/notify-recv.c`
- Purpose: Setup and receive logic for `sd_notify`-style datagrams, including credential/pidfd/fd handling.
- Important symbols/config: `notify_socket_prepare_full()` (autobind socket + event source + SO_PASSCRED/SO_PASSPIDFD/SO_PASSRIGHTS tuning), `notify_recv_with_fds()`, `notify_recv_with_fds_strv()`.
- Dependencies/integration: Integrates with `sd-event`, unix socket ancillary data parsing (`SCM_CREDENTIALS`, `SCM_PIDFD`, `SCM_RIGHTS`), `FDSet`, `PidRef`.
- Risks: Intentionally drops malformed/truncated messages with `-EAGAIN`; if caller doesn’t expect FDs, received FDs are asynchronously closed; credential requirements are strict.
- Study notes: Important for secure worker signaling paths; review cmsg parsing and validation decisions.

## `sources/base-system/systemd/src/shared/notify-recv.h`
- Purpose: Public interface for notify socket setup and receive helpers.
- Important symbols/config: `notify_socket_prepare_full()` + convenience wrapper, receive functions for raw text and newline-split `strv`.
- Dependencies/integration: Used by event-loop components handling child/service notifications.
- Risks: Wrapper defaults (`accept_fds=false`) matter for behavior and security.
- Study notes: Use wrapper selection based on whether FD passing is expected.

## `sources/base-system/systemd/src/shared/nsflags.c`
- Purpose: Conversion helpers between namespace flag sets and textual names.
- Important symbols/config: `namespace_flags_from_string()`, `namespace_flags_to_string()`, `namespace_flags_to_strv()`, `namespace_single_flag_to_string()`.
- Dependencies/integration: Uses `namespace_info[]` metadata from `namespace-util`.
- Risks: Unknown token parsing returns `-EINVAL`; string conversion includes only known flags.
- Study notes: Useful glue for CLI/config serialization and debug output.

## `sources/base-system/systemd/src/shared/nsflags.h`
- Purpose: Namespace flag constants and function declarations.
- Important symbols/config: `NAMESPACE_FLAGS_ALL`, `NAMESPACE_FLAGS_INITIAL`, conversion function declarations.
- Dependencies/integration: Shared by code that manipulates clone/setns/unshare related flag sets.
- Risks: Type-width mismatch concern is documented (`int` vs `unsigned long`) and handled by API choice.
- Study notes: Keep this as canonical combined-flag definition source.

## `sources/base-system/systemd/src/shared/nsresource.c`
- Purpose: Varlink client for `systemd-nsresourced` to allocate/register user namespaces and attach mounts/cgroups/netifs.
- Important symbols/config: `nsresource_connect()`, `nsresource_allocate_userns_full()`, `nsresource_register_userns()`, `nsresource_add_mount()`, `nsresource_add_cgroup()`, `nsresource_add_netif_veth()`, `nsresource_add_netif_tap()`, internal `make_pid_name()`.
- Dependencies/integration: Strongly tied to `sd-varlink`, JSON dispatch, namespace FD helpers, and server-side `io.systemd.NamespaceResource.*` methods.
- Risks: Behavior depends on server support and specific varlink errors; fallback semantics differ per API (`UserNamespaceNotRegistered` often treated non-fatal); fd-index handling must stay synchronized with varlink transport.
- Study notes: Model this as RPC boundary code: local validation + fd passing + error-id translation + reply field extraction.

## `sources/base-system/systemd/src/shared/nsresource.h`
- Purpose: Public API for namespace resource manager client operations.
- Important symbols/config: constants `NSRESOURCE_UIDS_64K`/`NSRESOURCE_UIDS_1`, function declarations, wrapper for default delegation flag.
- Dependencies/integration: Consumer-facing contract for namespace resource lifecycle and resource attachment.
- Risks: Commented credential pinning behavior of long-lived varlink connections is security-relevant.
- Study notes: Header comments are important operational guidance, not just declarations.

## `sources/base-system/systemd/src/shared/nss-util.c`
- Purpose: NSS-module-specific logging/json-dispatch setup with one-time initialization.
- Important symbols/config: global `nss_json_dispatch_flags` defaulting to `SD_JSON_ALLOW_EXTENSIONS`; `log_setup_nss()` guarded by `pthread_once`; `SYSTEMD_NSS_LOG_LEVEL` env override.
- Dependencies/integration: Uses shared logging stack and JSON dispatch flags, but scoped to NSS plugin TLS logging context.
- Risks: Global mutable dispatch/log behavior can affect parsing verbosity; env-driven log level can unexpectedly increase output.
- Study notes: Small file but critical for safe initialization in NSS plugin context (reentrancy and one-time setup).

