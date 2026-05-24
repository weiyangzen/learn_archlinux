# Research: sources/base-system/systemd/src/shared/test-varlink-idl-util.h

Source group: `group-008823-6a36aac5f774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/shift-uid.c`
- **Purpose**: Recursively remap UID/GID high 16 bits for a tree to match container/userns base, including ACL entries.
- **Key symbols/config**: `path_patch_uid()`, `recurse_fd()`, `patch_fd()`, `patch_acls()`, `UID_BUSY_BASE/MASK`; requires `shift` aligned to `0x10000` and `range == 0x10000`.
- **Dependencies**: stat/chown/chmod syscalls, optional libacl (`dlopen_libacl`), fs type checks (`fstatfs`, magic constants), systemd fs/fd helpers.
- **Integration role**: Shared helper for image/tree preparation when entering user namespaces.
- **Risks**: Assumes top-dir UID high bits represent full subtree state; partial failures on RO subtrees are skipped/logged; special fs excluded; interrupted runs rely on “busy UID” marker heuristic.
- **Study notes**: Understand ordering (children first, top-level last), and why mode restoration after `chown` is required.

### `sources/base-system/systemd/src/shared/shift-uid.h`
- **Purpose**: Public API for UID/GID tree patching.
- **Key symbols**: `int path_patch_uid(const char *path, uid_t shift, uid_t range);`
- **Integration role**: Entry point used by higher-level image/runtime code.

---

### `sources/base-system/systemd/src/shared/sleep-config.c`
- **Purpose**: Parse `sleep.conf`, compute defaults, validate state/mode combinations, and probe runtime kernel support.
- **Key symbols/config**: `SleepOperation` string table; `parse_sleep_config()`, `sleep_supported_full()`, `sleep_state_supported()`, `sleep_mode_supported()`, `s2h_supported()`, default suspend estimation.
- **Dependencies**: config parser/drop-ins, `/sys/power/{state,mem_sleep,disk}`, `hibernation_is_safe()`, clock capability checks.
- **Integration role**: Canonical sleep capability gate used before suspend/hibernate/hybrid actions.
- **Risks**: Kernel/sysfs writability assumptions; config may disable operations; suspend-then-hibernate depends on `CLOCK_BOOTTIME_ALARM`.
- **Study notes**: Track `SleepSupport` mapping to specific failure reasons; note legacy keys are warn-compat only.

### `sources/base-system/systemd/src/shared/sleep-config.h`
- **Purpose**: Sleep enums/structs and support API.
- **Key symbols**: `SleepOperation`, `SleepConfig`, `SleepSupport`, `SLEEP_OPERATION_IS_HIBERNATION()`, `sleep_supported_full()`.
- **Integration role**: Shared contract for power-management call sites.

---

### `sources/base-system/systemd/src/shared/smack-util.c`
- **Purpose**: SMACK detection, xattr read/write helpers, process labeling, and `/dev` relabel fixups.
- **Key symbols/config**: `mac_smack_use()`, `mac_smack_apply_at()`, `mac_smack_fix_full()`, `renameat_and_apply_smack_floor_label()`, `_`/`*` labels.
- **Dependencies**: xattr helpers, label hook registration, procfs `attr/current`, compile/runtime SMACK feature gates.
- **Integration role**: LSM abstraction path for SMACK-aware systems.
- **Risks**: Silent no-op when SMACK unavailable; limited relabel scope (only `/dev` dirs/symlinks/char devices); RO/unsupported fs handling is conditional.
- **Study notes**: Distinguish build-time `ENABLE_SMACK` vs runtime `/sys/fs/smackfs` probing.

### `sources/base-system/systemd/src/shared/smack-util.h`
- **Purpose**: SMACK attribute enum + helper API and convenience wrappers.
- **Key symbols**: `SmackAttr`, read/apply wrappers, fix/init functions.
- **Integration role**: Shared interface for socket/filesystem/process labeling.

---

### `sources/base-system/systemd/src/shared/smbios11.c`
- **Purpose**: Read SMBIOS type 11 OEM string raw fields from sysfs.
- **Key symbols**: `read_smbios11_field(i, max_size, ret_data, ret_size)`, internal packed DMI header validation.
- **Dependencies**: `/sys/firmware/dmi/entries/11-*/raw`, container detection, full-file read helper.
- **Integration role**: Firmware metadata ingestion for host context.
- **Risks**: Refuses in containers; strict header checks (`type==11`, header length) can reject malformed/changed data.
- **Study notes**: Returns read status from full-file helper; caller should treat `ret_size` as authoritative payload length.

### `sources/base-system/systemd/src/shared/smbios11.h`
- **Purpose**: Public declaration of SMBIOS type-11 reader API.

---

### `sources/base-system/systemd/src/shared/snapshot-util.c`
- **Purpose**: Create ephemeral snapshot/copy of a directory with locking.
- **Key symbols**: `create_ephemeral_snapshot()`, btrfs snapshot flags including recursive/quota/sigint/fallback copy.
- **Dependencies**: mountpoint detection, temp name generation, image lock APIs, btrfs utility.
- **Integration role**: Safe private mutable copy for transient operations.
- **Risks**: Lock acquisition failures block operation; behavior differs by mountpoint status.
- **Study notes**: Path placement differs for mountpoint vs non-mountpoint input.

### `sources/base-system/systemd/src/shared/snapshot-util.h`
- **Purpose**: API + usage contract (caller cleanup responsibility).

---

### `sources/base-system/systemd/src/shared/socket-forward.c`
- **Purpose**: Event-driven full-duplex forwarding using `splice()` and pipe buffers, zero-copy where possible.
- **Key symbols/config**: `SimplexForward`, `SocketForward`, `socket_forward_new[_pair]()`, `SOCKET_FORWARD_BUFFER_SIZE`, completion callback semantics.
- **Dependencies**: `sd-event`, `splice`, `pipe2`, epoll/defer sources, fd duplication/shutdown behavior.
- **Integration role**: Shared transport bridge for proxy/tunnel-like paths.
- **Risks**: Non-pollable fds rely on defer loop; partial close semantics differ sockets vs pipes; transient errors retried, hard errors terminate direction.
- **Study notes**: Each direction owns distinct read/write fds; all four fds must be unique.

### `sources/base-system/systemd/src/shared/socket-forward.h`
- **Purpose**: Public API and lifecycle/ownership contract for socket forwarding.

---

### `sources/base-system/systemd/src/shared/socket-label.c`
- **Purpose**: Socket creation/bind/listen with SELinux/SMACK labeling and network socket options.
- **Key symbols/config**: `socket_address_listen()`, `SocketAddressBindIPv6Only`, boolean-or-enum parser helper.
- **Dependencies**: address verification, SELinux prepare/bind hooks, SMACK xattrs, bind-to-device, `SO_REUSE*`, freebind/transparent options.
- **Integration role**: Centralized listener setup path with policy labeling.
- **Risks**: Some options degrade to warnings; unix socket stale path unlink retry only on `EADDRINUSE`; labeling failures may be ignored for SMACK path/fd.
- **Study notes**: For UNIX paths, parent dirs are created and umask-scoped mode is enforced around bind.

### `sources/base-system/systemd/src/shared/socket-label.h`
- **Purpose**: Bind IPv6-only enum and listener API declaration.

---

### `sources/base-system/systemd/src/shared/socket-netlink.c`
- **Purpose**: Parse socket address syntaxes, netlink helpers, netns NSID query, AF_UNIX queue length query via sock_diag.
- **Key symbols**: `socket_address_parse*()`, `in_addr_port_ifindex_name_from_string_auto()`, `netns_get_nsid()`, `af_unix_get_qlen()`, `make_socket_fd()`.
- **Dependencies**: netlink/sock_diag, interface resolution via rtnl, address/string helpers, listener creation from socket-label layer.
- **Integration role**: Shared low-level network endpoint parsing/introspection.
- **Risks**: Rich parser has many `-EINVAL` branches; ipv6 availability checks can reject parsed addresses; NSID may legitimately be unassigned (`-ENODATA`).
- **Study notes**: Input supports `ip:port%if#name` patterns; careful distinction between syntactic invalidity vs missing interface.

### `sources/base-system/systemd/src/shared/socket-netlink.h`
- **Purpose**: Exposes socket parse/introspection APIs and `in_addr_full` helper object.

---

### `sources/base-system/systemd/src/shared/specifier.c`
- **Purpose**: Generic `%x`-style specifier expansion framework plus standard system/user/tmp specifier callbacks.
- **Key symbols**: `specifier_printf()`, callbacks (`specifier_machine_id`, `specifier_os_id`, `specifier_user_*`, etc.), `specifier_escape[_strv]()`, `system_and_tmp_specifier_table`.
- **Dependencies**: host/os identity APIs, `os-release`, machine-id, boot-id, user/group/name lookup, path chase helpers.
- **Integration role**: Widely reused templating primitive across unit/config path expansion.
- **Risks**: Unknown alnum specifier returns `-EBADSLT`; max-length hard stop; some callbacks can trigger NSS depending on UID/scope.
- **Study notes**: Missing `os-release`/`machine-id` translated to `-EUNATCH` for stronger diagnostics.

### `sources/base-system/systemd/src/shared/specifier.h`
- **Purpose**: Specifier types, callback declarations, and common table macros (`COMMON_*_SPECIFIERS`).
- **Integration role**: Compile-time table composition for feature-specific expansion sets.

---

### `sources/base-system/systemd/src/shared/ssl-util.c`
- **Purpose**: Runtime `dlopen` loader for libssl symbols instead of hard link dependency.
- **Key symbols**: `dlopen_libssl()`, exported `sym_*` OpenSSL function pointers.
- **Dependencies**: `sd-dlopen` infra, OpenSSL 3 soname (`libssl.so.3`), compile flag `HAVE_OPENSSL`.
- **Integration role**: Optional TLS feature enablement in shared components.
- **Risks**: Version/soname mismatch at runtime disables TLS path; if not compiled, returns `-EOPNOTSUPP`.
- **Study notes**: Macro mirrors in header avoid direct linkage for macro-like OpenSSL controls.

### `sources/base-system/systemd/src/shared/ssl-util.h`
- **Purpose**: TLS loader declaration and symbol externs/macro shims for dlopen’d calls.

---

### `sources/base-system/systemd/src/shared/storage-util.c`
- **Purpose**: Varlink client helper to acquire storage volumes from `io.systemd.StorageProvider`.
- **Key symbols/config**: enums `VolumeType/CreateMode`; `storage_acquire_volume()`, `StorageAcquireReply`, provider-name validation.
- **Dependencies**: runtime directory lookup, varlink connection/call, JSON dispatch, fd passing.
- **Integration role**: Shared plumbing between callers and storage provider services.
- **Risks**: Provider/path safety critical (`storage_provider_name_is_valid`); protocol mismatch returns mapped errors; reply fd index must be valid and transferable.
- **Study notes**: `reterr_error_id` preserves varlink domain error string for caller-specific handling.

### `sources/base-system/systemd/src/shared/storage-util.h`
- **Purpose**: Enums, validation helpers, reply struct/init, and acquire API contract.
- **Integration role**: Strongly typed frontend to storage provider protocol.

---

### `sources/base-system/systemd/src/shared/switch-root.c`
- **Purpose**: Implement root switch with mount transfer, `pivot_root`/`MS_MOVE` fallback, and optional old-root cleanup.
- **Key symbols/config**: `switch_root(new_root, old_root_after, flags)`, `SwitchRootFlags`, transfer table for `/dev,/sys,/proc,/run`.
- **Dependencies**: mount namespace operations, chase/path resolution, base filesystem setup, recursive unmount helpers.
- **Integration role**: Core transition mechanism for initrd handoff and soft reboot style flows.
- **Risks**: Complex mount topology edge cases; propagation must be set private; cleanup of old root only on tmpfs-like fs and specific path.
- **Study notes**: `/run` recursion is flag-dependent; `sync()` is intentionally pre-switch unless disabled.

### `sources/base-system/systemd/src/shared/switch-root.h`
- **Purpose**: Flags + API declaration for root switching behavior.

---

### `sources/base-system/systemd/src/shared/swtpm-util.c`
- **Purpose**: Initialize software TPM state by orchestrating `swtpm_setup`/`swtpm_localca` and selecting best TPM profile.
- **Key symbols**: `manufacture_swtpm()`, internal `swtpm_find_best_profile()`.
- **Dependencies**: external executables, memfd capture, JSON parse of `--print-profiles`, fork/exec helpers, state-dir config file generation.
- **Integration role**: Shared utility for TPM provisioning in VM/image workflows.
- **Risks**: External tool behavior drift (notably broken exit status for profile print); dependency on executable presence; secret handling via keyfile arg.
- **Study notes**: Profile selection prefers highest `default-v*`; if JSON parse fails, gracefully assumes old swtpm.

### `sources/base-system/systemd/src/shared/swtpm-util.h`
- **Purpose**: Public entrypoint for swtpm manufacturing.

---

### `sources/base-system/systemd/src/shared/tar-util.c`
- **Purpose**: Archive unpack/create helpers with metadata fidelity (uid/gid/mode/mtime/xattr/ACL/chattr), hardlink tracking, sparse files, OCI whiteouts.
- **Key symbols/config**: `tar_x()`, `tar_c()`, `TarFlags`; `OpenInode` deferred-finalization stack; whiteout helpers; hardlink DB via file handles.
- **Dependencies**: libarchive (optional), ACL/chattr/xattr helpers, recurse-dir, tmpfile/atomic replace helpers, fsopen/fsmount tmpfs for transient hardlink DB.
- **Integration role**: Canonical shared archival backend for image/import/export style features.
- **Risks**: Large attack surface for malformed archives; depth limit `DEPTH_MAX=128`; behavior varies when ACL/libarchive/xattr features unavailable; hardlink reconstruction depends on file-handle support.
- **Study notes**: Metadata applied late to avoid permission/mtime races; root inode in archive is explicit and must be directory.

### `sources/base-system/systemd/src/shared/tar-util.h`
- **Purpose**: Tar flags and pack/unpack API declarations.

---

### `sources/base-system/systemd/src/shared/test-tables.h`
- **Purpose**: Macros to verify enum/string lookup round-trip behavior in tests.
- **Key symbols**: `_test_table`, `test_table`, `test_table_sparse`.
- **Integration role**: Reusable unit-test utility for string table correctness.
- **Risks**: Macro-heavy; assumes enum bounds style (`_##upper##_MAX`).

### `sources/base-system/systemd/src/shared/test-varlink-idl-util.h`
- **Purpose**: Test helpers to validate enum mapping consistency between C string tables and varlink IDL symbols.
- **Key symbols**: `TEST_IDL_ENUM_*` macros, `test_enum_to_string_name()`.
- **Integration role**: Prevent drift between protocol schema and implementation enum strings.
- **Risks**: Relies on naming transforms (`dashify`/`underscorify`) matching conventions.

### `sources/base-system/systemd/src/shared/tests.c`
- **Purpose**: Shared test runtime utilities: env/data setup, logging, cgroup scope setup, namespace/capability probes, selective test runner.
- **Key symbols**: `test_prepare()`, `run_test_table()`, `enter_cgroup_*()`, `have_namespaces()`, `ci_environment()`, assertion helpers.
- **Dependencies**: sd-bus/systemd transient scope APIs, cgroup helpers, env-file loader, pidref/process helpers.
- **Integration role**: Common foundation for systemd shared/unit tests across binaries.
- **Risks**: Environment-sensitive behavior (bus/cgroup availability, CI vars, permissions); some helpers exit on fatal setup issues.
- **Study notes**: `TESTFUNCS` filtering and skip semantics are central for targeted/conditional CI execution.

