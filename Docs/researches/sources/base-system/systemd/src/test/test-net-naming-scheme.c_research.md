# Research: sources/base-system/systemd/src/test/test-net-naming-scheme.c

Source group: `group-008855-dfbd581eaa39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/test-log.c`
- Purpose: broad regression suite for `log.h` + log context/prefix/target behavior, including errno synthesis, structured logging, and iovec formatting.
- Important symbols/config: `SYNTHETIC_ERRNO`, `ERRNO_VALUE`, `log_once*`, `log_format_iovec`, `LOG_MESSAGE/LOG_ITEM`, `LOG_CONTEXT_PUSH*`, `LOG_SET_PREFIX`, `log_set_target`, `DEFINE_TEST_MAIN(LOG_DEBUG)`.
- Dependencies: core logging stack (`log.h`, `log-context.h`), iovec helpers, string/strv utilities, process helpers.
- Integration role: validates common logging primitives used across systemd units/libraries, especially context stacking and structured fields.
- Risks: behavior is stateful (global log target, assert-return critical mode, context stack), so ordering/isolation matters; environment-specific output backends can hide subtle regressions.
- Study notes: this is the canonical “contract test” for how message fields are generated and how repeated log calls are de-duplicated/downgraded.

### `sources/base-system/systemd/src/test/test-logarithm.c`
- Purpose: verifies integer log2 and popcount helpers/macros for constant and runtime paths.
- Important symbols/config: `LOG2ULL`, `CONST_LOG2ULL`, `NONCONST_LOG2ULL`, `log2u64`, `log2u`, `log2i`, `popcount`.
- Dependencies: `logarithm.h`, generic test framework.
- Integration role: protects bit/math helper correctness used in sizing/bitset code.
- Risks: macro/type-generic behavior (`_Generic`) can reject literals of unexpected type; platform word-size assumptions appear in `INT_MAX` expectations.
- Study notes: includes explicit note about why `popcount(0x10)` is intentionally not used.

### `sources/base-system/systemd/src/test/test-login-util.c`
- Purpose: validates session ID syntax acceptance/rejection.
- Important symbols/config: `session_id_valid`.
- Dependencies: `login-util.h`.
- Integration role: guards user/session identifier validation paths.
- Risks: only format-level checks are tested; semantic/session-manager constraints are out of scope.
- Study notes: good quick reference for allowed character class (alnum only in these cases).

### `sources/base-system/systemd/src/test/test-loop-util.c`
- Purpose: heavy integration tests for loop device creation, partition scanning, dissection, mount/unmount, sector-size selection logic, and concurrency stress.
- Important symbols/config: `loop_device_make`, `dissect_loop_device`, `dissected_image_mount`, `LO_FLAGS_PARTSCAN`, sector-size scenarios (`0`, `UINT32_MAX`, explicit `512/4096`), threaded `thread_func`, intro args (`threads`, `iterations`, `timeout`).
- Dependencies: loop, gpt/dissect-image, mkfs, mount, capability/container detection, blkid-conditional build.
- Integration role: validates storage/image plumbing used by image-based workflows and mount orchestration.
- Risks: privilege/container-sensitive; races with udev/partition probing; relies on external tools (`sfdisk`, mkfs binaries), kernel ioctls, and timing.
- Study notes: comments explain lock transitions (`LOCK_EX`→`LOCK_SH`→`LOCK_UN`) and cache flush (`BLKFLSBUF`) rationale.

### `sources/base-system/systemd/src/test/test-loopback.c`
- Purpose: verifies `loopback_setup()` in isolated user+net namespaces.
- Important symbols/config: `unshare(CLONE_NEWUSER|CLONE_NEWNET)`, `loopback_setup`, route table dumps via `ip`.
- Dependencies: namespace support, loopback setup helper, shell `ip` command.
- Integration role: checks network namespace initialization behavior expected by sandboxed services/tests.
- Risks: kernel namespace support and privilege gating; uses `system()` commands (external tool dependence).
- Study notes: interprets `system()` return as process-launch success, not route content verification.

### `sources/base-system/systemd/src/test/test-luo.c`
- Purpose: helper tool for live-update testing: stores memfds and LUO session FD in fdstore, then verifies persistence after kexec.
- Important symbols/config: `do_store`, `do_check`, `memfd_new_and_seal`, `sd_pid_notify*_with_fds`, `sd_notify_barrier`, `luo_*` session APIs, `SESSION_MEMFD_TOKEN`.
- Dependencies: sd-daemon fdstore protocol, LUO device/session utilities, memfd utilities, env parsing of `LISTEN_FDS`/`LISTEN_FDNAMES`.
- Integration role: validates fdstore + liveupdate session continuity across reboot/kexec boundaries.
- Risks: depends on PID1 behavior/timing; name-based fd matching must stay aligned with env; assumes LUO device support.
- Study notes: explicit cleanup via `FDSTOREREMOVE` avoids fdstore accumulation across repeated runs.

### `sources/base-system/systemd/src/test/test-machine-util.c`
- Purpose: parser tests for machine bind-volume spec grammar and storage-name splitting.
- Important symbols/config: `bind_volume_parse`, `machine_storage_name_split`, extras keys (`create`, `template`, `size`, `ro/read-only`, `request-as`).
- Dependencies: `machine-util.h` parsing and enum types.
- Integration role: protects CLI/config parsing compatibility for VM/container volume bindings.
- Risks: grammar/alias collisions (`size` vs `create-size`, `ro` vs `read-only`) are strict and easy to regress.
- Study notes: invalid-case matrix is extensive and useful as normative parser behavior.

### `sources/base-system/systemd/src/test/test-macro.c`
- Purpose: exhaustive macro semantics/overflow/alignment/flags utility tests.
- Important symbols/config: `MAX/MIN/CMP/CLAMP`, safe arithmetic (`ADD_SAFE` etc.), alignment macros, `IN_SET`, `FOREACH_ARGUMENT/ARRAY`, `ONCE`, `ROUND_UP`, pointer-int conversions.
- Dependencies: core macro/util headers pulled via `tests.h`.
- Integration role: foundational safety net for macro-heavy codebase behavior and compile-time checks.
- Risks: compiler/architecture sensitivity (diagnostic pragmas, pointer ordering assumptions, type-generic expansions).
- Study notes: large macro `TEST_OVERFLOW_MATH_BY_TYPE` is central for signed/unsigned overflow contracts.

### `sources/base-system/systemd/src/test/test-math-util.c`
- Purpose: tests floating-point helpers (`iszero_safe`, `fp_equal`, `xexp10i`) including x87 excess-precision corner cases.
- Important symbols/config: `one_tenth_via_division()` noinline/volatile trick, infinities/NaN behavior, `xexp10i` overflow/underflow and DBL_MAX reconstruction guard.
- Dependencies: `math-util.h`, libc FP behavior.
- Integration role: stabilizes FP comparisons/scaling used in parsing/serialization logic.
- Risks: architecture/FPU-mode differences; precision behavior can vary across toolchains.
- Study notes: comments document a specific GCC/x87 precision pitfall and why tests exist.

### `sources/base-system/systemd/src/test/test-memfd-util.c`
- Purpose: verifies memfd size and sealing operations.
- Important symbols/config: `memfd_new_full(MFD_ALLOW_SEALING)`, `memfd_get_size`, `memfd_set_size`, `memfd_get_sealed`, `memfd_set_sealed`.
- Dependencies: memfd kernel feature availability, fd/memfd helpers.
- Integration role: ensures runtime assumptions for sealed in-memory files hold.
- Risks: unsupported kernels skipped; relies on seal semantics and writable memfd behavior.
- Study notes: confirms size grow/shrink before sealing and sealed-state transition.

### `sources/base-system/systemd/src/test/test-memory-util.c`
- Purpose: tests memory helpers for zero checks, scoped cleanup arrays, and page align/offset macros.
- Important symbols/config: `eqzero`, `CLEANUP_ARRAY`, `PAGE_ALIGN*`, `PAGE_ALIGN_DOWN*`, `PAGE_OFFSET*`.
- Dependencies: `memory-util.h`, page size queries.
- Integration role: validates low-level memory/page arithmetic used in alloc/mmap logic.
- Risks: boundary/overflow behavior near `SIZE_MAX` and `UINT64_MAX` is critical.
- Study notes: destructor test verifies deferred cleanup mutates and nulls metadata correctly.

### `sources/base-system/systemd/src/test/test-mempool.c`
- Purpose: exercises mempool allocation/free/trim under randomized partial frees and full reclamation.
- Important symbols/config: `DEFINE_MEMPOOL(test_mempool, struct element, 8)`, `mempool_alloc_tile`, `mempool_free_tile`, `mempool_trim`.
- Dependencies: mempool + random utility.
- Integration role: checks freelist/pool lifecycle correctness and leak-free trim behavior.
- Risks: stochastic free pattern may hide deterministic bugs if not broad enough; global static pool state must end clean.
- Study notes: final assertions require `first_pool` and `freelist` return to `NULL`.

### `sources/base-system/systemd/src/test/test-memstream-util.c`
- Purpose: validates in-memory stream init/finalize/dump and buffer reuse.
- Important symbols/config: `MemStream`, `memstream_init`, `memstream_finalize`, `memstream_dump`.
- Dependencies: `memstream-util.h`, UTF-8 handling.
- Integration role: verifies utility used for staged text assembly and logging dumps.
- Risks: ownership/finalization ordering; Unicode content length correctness.
- Study notes: explicitly tests reinitializing same `MemStream` instance for second use.

### `sources/base-system/systemd/src/test/test-mkdir.c`
- Purpose: validates safe directory creation APIs with root constraints, symlinks, permissions, and timestamps.
- Important symbols/config: `mkdir_p_safe`, `mkdir_safe`, `mkdir_p_root`, `mkdir_p_root_full`, safety flags (`MKDIR_*`), timestamp arg in usec.
- Dependencies: fs/path/stat/process/capability utilities.
- Integration role: protects path-creation hardening used by service/runtime setup.
- Risks: symlink traversal behavior and privilege-drop branch are security-sensitive.
- Study notes: includes explicit negative tests for outside-root paths and zero-mode parent accessibility.

### `sources/base-system/systemd/src/test/test-modhex.c`
- Purpose: tests normalization and validation of recovery-key (modhex-style) strings.
- Important symbols/config: `normalize_recovery_key`, fixed 8-group normalized output format.
- Dependencies: `recovery-key.h`, string helpers.
- Integration role: guards input normalization for recovery/auth workflows.
- Risks: strict length/charset handling; mixed-case and separator handling must remain stable.
- Study notes: test table documents accepted transformations and invalid character patterns.

### `sources/base-system/systemd/src/test/test-mount-util.c`
- Purpose: large mount utility integration suite: option parsing, remounting, mountpoint inode creation, switch-root, recursive umount, submount bind, mount-fd clone, etc.
- Important symbols/config: `mount_option_mangle`, `mount_flags_to_string`, `bind_remount_*`, `make_mount_point_*`, `mount_switch_root_full`, `umount_recursive_full`, `mount_fd_clone`, privilege macro `CHECK_PRIV`.
- Dependencies: mount/mountpoint/libmount wrappers, process fork helpers, namespace isolation, random/tmp utilities.
- Integration role: validates core mount orchestration behavior used by sandboxing, root switching, and namespace setup.
- Risks: highly kernel/privilege dependent; many tests run in child mount namespaces and can race with host mount state if isolation fails.
- Study notes: `FORK_COMMON_FLAGS` centralizes safe fork+mountns setup for destructive mount operations.

### `sources/base-system/systemd/src/test/test-mountpoint-util.c`
- Purpose: tests mountpoint detection, mount propagation string conversions, mount-id lookups, mount option support probing, and related fs capability helpers.
- Important symbols/config: `path_is_mount_point_full`, `is_mount_point_at`, `path_get_mnt_id_at`, `mount_propagation_flag_from/to_string`, `mount_option_supported`.
- Dependencies: mountpoint/path/fileio/hashmap/libmount utilities; optional new mount API paths.
- Integration role: ensures mountpoint introspection correctness across symlink/path/fd variants.
- Risks: mount topology can change during test; old kernels/new mount API differences; partial privilege branches.
- Study notes: intro optionally unshares mount namespace and sets `/` private to stabilize `mountinfo`.

### `sources/base-system/systemd/src/test/test-mstack.c`
- Purpose: tests layered mount stack (`mstack`) discovery and attachment (overlay/bind/robind composition).
- Important symbols/config: `mstack_load`, `mstack_open_images`, `mstack_make_mounts`, `mstack_bind_mounts`; kernel feature probe `overlayfs_set_fd_lowerdir_plus_supported`.
- Dependencies: new mount API (`fsopen/fsconfig/open_tree`), overlayfs support, CAP_SYS_ADMIN.
- Integration role: validates advanced image/layer mounting pipeline behavior.
- Risks: strong kernel feature gating; chroot/new-mountns caveats; detached mount fd semantics are subtle.
- Study notes: test verifies specific marker paths from multiple layers (`check1..check5`) post-bind.

### `sources/base-system/systemd/src/test/test-namespace-util.c`
- Purpose: verifies entering another process’s namespaces via namespace fds, including with dropped `CAP_SYS_ADMIN`.
- Important symbols/config: `pidref_safe_fork` with `FORK_NEW_USERNS|FORK_NEW_MOUNTNS`, `pidref_namespace_open`, `namespace_enter`.
- Dependencies: pidref/process/fd/capability helpers.
- Integration role: confirms namespace transition helper correctness for sandbox/container operations.
- Risks: userns privileges vary by system policy; reliance on fd-based namespace access.
- Study notes: second child explicitly drops cap to confirm non-root namespace entry path.

### `sources/base-system/systemd/src/test/test-namespace.c`
- Purpose: broad namespace utility tests: tempdir setup, shareable ns election, namespace fd typing/open-by-id, ownership checks, leader discovery, idmapping support.
- Important symbols/config: `setup_tmp_dir_one`, `setup_shareable_ns`, `namespace_open_by_id`, `process_is_owned_by_uid`, `namespace_get_leader`, `detach_mount_namespace_harder`.
- Dependencies: nsfs ioctls (`NS_GET_ID`), pidref/userns helpers, libmount gating, container/chroot checks.
- Integration role: cross-cuts core namespace management used by service sandboxing and resource isolation.
- Risks: many kernel/LSM policy branches (`EPERM`, `EOPNOTSUPP`, `ESTALE`); root/userns context affects expected outcomes.
- Study notes: tests intentionally accept “skip” outcomes for unsupported/security-restricted kernels.

### `sources/base-system/systemd/src/test/test-net-naming-scheme.c`
- Purpose: validates network naming scheme lookup and configured default identifier validity.
- Important symbols/config: `_DEFAULT_NET_NAMING_SCHEME` compile-time check, `DEFAULT_NET_NAMING_SCHEME`, `naming_scheme_from_name("latest"/"v238")`.
- Dependencies: `netif-naming-scheme.h`.
- Integration role: protects naming scheme configuration consistency across builds.
- Risks: compile-time config mismatch breaks via assert/identifier resolution.
- Study notes: small but important guard against invalid configured default strings.

### `sources/base-system/systemd/src/test/test-netlink-manual.c`
- Purpose: manual rtnetlink test creating IP tunnel interfaces (`ipip`, `sit`) after module loading.
- Important symbols/config: dynamic `libkmod` load/insert, `sd_rtnl_message_new_link`, nested `IFLA_LINKINFO/IFLA_INFO_DATA`, tunnel attrs (`IFLA_IPTUN_*`).
- Dependencies: root privileges, kernel modules, sd-netlink APIs.
- Integration role: sanity-checks low-level netlink message construction for tunnel devices.
- Risks: mutates host network state (interface creation), module availability and privilege constraints.
- Study notes: returns skip if module load fails; not isolated in network namespace here.

### `sources/base-system/systemd/src/test/test-nft-set.c`
- Purpose: CLI-like helper to add/remove nft set elements through netfilter netlink socket.
- Important symbols/config: args: `add|del`, `nfproto`, `table`, `set`, element type (`uint32|uint64|in_addr|network`), `nft_set_element_modify_*`.
- Dependencies: root, `sd_nfnl_socket_open`, addr parsing helpers.
- Integration role: exercises firewall util wrappers for nft set element updates.
- Risks: destructive to real nftables state if pointed at active tables/sets.
- Study notes: expects exact `argc == 7`; no friendly argument validation beyond assertions.

### `sources/base-system/systemd/src/test/test-notify-recv.c`
- Purpose: tests notify socket receiver parsing messages, sender credentials/pidref, and passed file descriptors.
- Important symbols/config: `notify_socket_prepare_full`, `notify_recv_with_fds_strv`, `sd_notify`, `sd_pid_notify_with_fds`, event loop callbacks `on_recv`/`on_sigchld`.
- Dependencies: sd-event, sd-daemon notify protocol, pidref/fdset utilities.
- Integration role: validates manager-side notify reception contract including FD passing.
- Risks: event ordering and child lifecycle synchronization; strict expectations on message content order.
- Study notes: checks both plain notification and notification-with-2-fds path.

### `sources/base-system/systemd/src/test/test-ns.c`
- Purpose: interactive/manual namespace setup exerciser for path protections, bind mounts, tmpfs, private `/dev`, and proc restrictions.
- Important symbols/config: `NamespaceParameters` with `read_write_paths`, `read_only_paths`, `inaccessible_paths`, `exec/no_exec`, bind mounts, temporary filesystems, `protect_*`, `protect_proc`.
- Dependencies: `setup_namespace`, optional env (`TEST_NS_CHROOT`, `TEST_NS_PROJECTS`), then `execl("/bin/sh")`.
- Integration role: end-to-end sanity test for service namespace policy composition.
- Risks: requires elevated privileges and can be environment-specific; intended for manual debugging more than hermetic CI.
- Study notes: includes suggested invocation patterns in failure message.

### `sources/base-system/systemd/src/test/test-nsresource.c`
- Purpose: verifies nsresource varlink service integration for delegating TAP interfaces into registered user namespaces.
- Important symbols/config: `nsresource_connect`, `nsresource_register_userns`, `nsresource_add_netif_tap`, `userns_acquire_self_root`.
- Dependencies: `systemd-nsresourced` availability, varlink, userns support.
- Integration role: checks control-plane path for namespace-aware network resource delegation.
- Risks: external daemon availability/version support; host networking permissions.
- Study notes: treats disconnect/unsupported as skip rather than failure.

### `sources/base-system/systemd/src/test/test-nss-hosts.c`
- Purpose: dynamic NSS module test harness for host/address lookups across multiple NSS entrypoints and families.
- Important symbols/config: loads `_nss_<module>_*` symbols via `dlsym`, tests `gethostbyname*` and `gethostbyaddr*`, optional seccomp-fault-injection branch, configurable buffer `SYSTEMD_TEST_NSS_BUFSIZE`.
- Dependencies: NSS modules (`myhostname/resolve/mymachines` etc.), local-address enumeration, seccomp optional.
- Integration role: validates ABI-level behavior and graceful failure handling of systemd NSS host modules.
- Risks: environment-sensitive outputs (resolver config, IPv6 enabled, local addresses); symbol presence varies per module/build.
- Study notes: strong logging for status/errno/h_errno/ttl makes it useful as differential diagnostics tool.

### `sources/base-system/systemd/src/test/test-nss-users.c`
- Purpose: dynamic NSS module harness for passwd/group/shadow-group name/id lookups.
- Important symbols/config: `_nss_<module>_{getpwnam,getpwuid,getgrnam,getgrgid,getsgnam}_r`, configurable buf size env var.
- Dependencies: NSS modules (`systemd`, `mymachines`), dynamic symbol loading.
- Integration role: ABI/runtime behavior checks for systemd-provided NSS user/group modules.
- Risks: module-dependent symbol coverage; returned records vary by system/user database state.
- Study notes: prints structured passwd/group/sgrp fields to support manual comparison across modules.

### `sources/base-system/systemd/src/test/test-nulstr-util.c`
- Purpose: tests conversions between `strv` and NUL-separated string blobs, including binary edge cases and set conversion.
- Important symbols/config: `strv_split_nulstr`, `strv_parse_nulstr_full`, `strv_make_nulstr`, `set_make_nulstr`, `NULSTR_FOREACH`.
- Dependencies: strv/set/nulstr/memory utilities.
- Integration role: protects parsing/serialization routines used in env-like binary payload handling.
- Risks: boundary semantics for trailing empty entries can be subtle (`drop_trailing_nuls` mode differences).
- Study notes: binary fixtures are comprehensive and useful for understanding exact wire-format behavior.

