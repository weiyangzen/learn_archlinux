# Research: sources/base-system/systemd/src/shared/extension-util.h

Source group: `group-008813-9694162ce8c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/shared/ethtool-util.c`
- **Purpose:** Implements ethtool-backed NIC query/config helpers plus config parsers for networkd-style settings.
- **Important symbols/config:** `ethtool_connect()`, `ethtool_get_*`, `ethtool_set_*` families; `UPDATE`/`UPDATE_WITH_MAX` macros; feature/name tables (`netdev_feature_table`, link mode table via `ethtool-link-mode.inc`); `N_ADVERTISE` bitmap handling.
- **Dependencies:** Linux ethtool ioctls (`SIOCETHTOOL`), `socket_ioctl_fd()`, many systemd helpers (`strscpy`, `extract_first_word`, `log_syntax`, `parse_sec`, cleanup macros).
- **Integration role:** Core shared backend used by higher-level netdev/network config code to apply WoL, ring/channel/coalesce/EEE/link/feature settings safely and idempotently.
- **Risks:** Kernel/driver capability variance (`-EOPNOTSUPP`, unsupported bits), legacy vs new link settings API handshake complexity, silent partial application (unsupported features logged and ignored), unit conversion pitfalls (bps/usec↔msec/sec).
- **Study notes:** Pay attention to “no-op if unchanged” logic, handling of `UINT32_MAX` sentinels, and parser semantics (`empty` resets vs `max` special case).

### FILE: `sources/base-system/systemd/src/shared/ethtool-util.h`
- **Purpose:** Public interface/types for ethtool utility layer.
- **Important symbols/config:** `Duplex`, `NetDevFeature`, `NetDevPort`, `u32_opt`, `netdev_*` parameter structs, `N_ADVERTISE=4`; parser prototypes and string-table lookup declarations.
- **Dependencies:** Linux ethtool constants and shared forward types (`hw_addr_data`, `usec_t`).
- **Integration role:** Contract used by config parsing and runtime application layers; defines feature index ordering expected by `.c`.
- **Risks:** Enum/order drift would break table-indexed behavior; `N_ADVERTISE` must match link mode bitmap expectations.
- **Study notes:** `_NET_DEV_FEAT_SIMPLE_MAX` split is important (exact match vs prefix-matching features like `tx-checksum-`).

---

### FILE: `sources/base-system/systemd/src/shared/exec-util.c`
- **Purpose:** Runs executable lists/directories with policy flags, optional serialized stdout callbacks, and helper process isolation.
- **Important symbols/config:** `execute_strv()`, `execute_directories()`, `do_execute()`, `do_spawn()`, `gather_environment[]`, `ExecCommandFlags` conversion, `fexecve_or_execve()`, `shall_fork_agent()`, `_fork_agent()`.
- **Dependencies:** `pidref_safe_fork*`, `conf_files_list_strv`, serialization FD helpers, env/strv helpers, terminal/process utilities.
- **Integration role:** Shared execution engine for generator-style hooks and agent spawning patterns in systemd tools.
- **Risks:** Environment mutation via `putenv()`/`setenv()` in executor child, subtle callback serialization ordering, mixed parallel/serial semantics, fallback exec behavior on scripts/seccomp in `fexecve_or_execve`.
- **Study notes:** Exit code `77` short-circuit (`EXEC_DIR_SKIP_REMAINING`) and callback triad (`GENERATE/COLLECT/CONSUME`) are key control-flow concepts.

### FILE: `sources/base-system/systemd/src/shared/exec-util.h`
- **Purpose:** API/flags for execution helper framework.
- **Important symbols/config:** `ExecDirFlags`, `ExecCommandFlags`, callback enum and `gather_environment`, `fork_agent` macro wrapper.
- **Dependencies:** shared forward types (`PidRef`, `usec_t`).
- **Integration role:** Central header consumed by modules that execute drop-in scripts or external helpers.
- **Risks:** Flag combinations constrained (`PARALLEL` with callbacks/skip logic checked in `.c`).
- **Study notes:** `DECLARE_STRING_TABLE_LOOKUP(exec_command_flags, …)` maps textual options to bit flags.

---

### FILE: `sources/base-system/systemd/src/shared/exit-status.c`
- **Purpose:** Maps numeric exit codes to names/classes and provides “clean exit”/status-set helpers.
- **Important symbols/config:** `exit_status_mappings[256]`, `exit_status_to_string()`, `exit_status_from_string()`, `is_clean_exit()`, `exit_status_set_*`.
- **Dependencies:** signal constants, BSD `sysexits.h`, bitmap helpers, parse/string utils.
- **Integration role:** Shared interpretation layer for service/process termination reporting and policy checks.
- **Risks:** Only explicitly mapped codes have names; class-filtered lookup may return `NULL`; signal-cleanliness rules differ for daemon vs command.
- **Study notes:** `EXIT_EXCEPTION=255` is used as propagated abnormal/signal-style sentinel.

### FILE: `sources/base-system/systemd/src/shared/exit-status.h`
- **Purpose:** Declares systemd/private, LSB, BSD exit-code taxonomy and status-set types.
- **Important symbols/config:** Exit code enum (`200+` systemd range), `ExitStatusClass`, `ExitStatusSet`, `ExitClean`.
- **Dependencies:** bitmap and shared-forward headers.
- **Integration role:** Canonical shared definitions for execution, service manager, and logging components.
- **Risks:** Reserved holes (`_EXIT_RESERVED*`) must not be reused.
- **Study notes:** API supports both code-name mapping and bitmap-based success overrides.

---

### FILE: `sources/base-system/systemd/src/shared/extension-util.c`
- **Purpose:** Validates sysext/confext release compatibility, hierarchy env parsing, and forbidden-content checks.
- **Important symbols/config:** `extension_release_validate()`, `parse_env_extension_hierarchies()`, `extension_has_forbidden_content()`.
- **Dependencies:** os-release/env-pair parsing, architecture detection, `chase()`, string/strv/log helpers.
- **Integration role:** Admission control for attaching extension images to host systems.
- **Risks:** Matching depends on multiple optional fields (`ID`, `ID_LIKE`, `VERSION_ID`, `*_LEVEL`, scope); subtle behavior for rolling-release hosts.
- **Study notes:** `_any` ID bypasses version checks; default scope is `system portable` if unset.

### FILE: `sources/base-system/systemd/src/shared/extension-util.h`
- **Purpose:** Public API for extension validation and hierarchy parsing.
- **Important symbols/config:** `extension_release_validate`, `parse_env_extension_hierarchies`, `extension_has_forbidden_content`.
- **Dependencies:** shared forward type `ImageClass`.
- **Integration role:** Used by sysext/confext management code paths.
- **Risks:** Callers must provide host os-release fields consistently for deterministic matching.
- **Study notes:** Header comment captures the core compatibility rule (ID + level/version).

---

### FILE: `sources/base-system/systemd/src/shared/factory-reset.c`
- **Purpose:** Determines factory-reset mode from env override, cmdline, EFI variable, and completion marker.
- **Important symbols/config:** `factory_reset_mode()`, `factory_reset_mode_efi_variable()`, JSON dispatch table for EFI `FactoryResetRequest`.
- **Dependencies:** EFI var access, os-release parsing, boot ID (`sd_id128_get_boot`), cmdline parser, `sd-json`.
- **Integration role:** Shared state resolver consumed by reset workflows and status reporting.
- **Risks:** EFI JSON/schema mismatch leads to “unspecified”; boot-id semantics are intentionally inverted for “pending next boot”; unsupported mode controlled by env var.
- **Study notes:** Precedence is: unsupported check → `/run/...complete` marker → cmdline bool → EFI variable fallback.

### FILE: `sources/base-system/systemd/src/shared/factory-reset.h`
- **Purpose:** Declares factory reset mode enum/string mapping and resolver API.
- **Important symbols/config:** `FactoryResetMode` values incl. `PENDING`, `COMPLETE`, `_ERRNO_MAX` bound.
- **Dependencies:** shared-forward declarations.
- **Integration role:** Type-safe state interface across components.
- **Risks:** Distinguish `UNSPECIFIED` vs `OFF` vs `UNSUPPORTED` in callers.
- **Study notes:** String-table lookup enables config/status formatting.

---

### FILE: `sources/base-system/systemd/src/shared/fdisk-util.c`
- **Purpose:** Runtime-loads libfdisk symbols and provides thin wrappers/helpers for context and GPT attribute conversions.
- **Important symbols/config:** `dlopen_fdisk()`, `fdisk_new_context_at()`, `fdisk_partition_get_*_as_id128()`, `fdisk_partition_get/set_attrs_as_uint64()`.
- **Dependencies:** `sd-dlopen`, numerous `DLSYM_PROTOTYPE` bindings, libfdisk API, image/parse helpers.
- **Integration role:** Optional partition-table manipulation backend without hard link-time dependency.
- **Risks:** Feature absent when `HAVE_LIBFDISK` false; dynamic symbol mismatch risk; attribute parsing tolerates unknown flags (debug-log + ignore).
- **Study notes:** `UINT32_MAX` sector size triggers probe; attributes map textual tokens (including `GUID:<bit>`) to 64-bit mask.

### FILE: `sources/base-system/systemd/src/shared/fdisk-util.h`
- **Purpose:** Exposes dynamically resolved libfdisk symbols and wrapper APIs.
- **Important symbols/config:** Extensive `extern DLSYM_PROTOTYPE(...)`, cleanup helpers (`fdisk_unref_*p`), helper function declarations.
- **Dependencies:** gated by `#if HAVE_LIBFDISK`, includes `<libfdisk.h>`.
- **Integration role:** Shared bridge for modules that may use fdisk features conditionally.
- **Risks:** Consumers must call `dlopen_fdisk()` before using `sym_fdisk_*`.
- **Study notes:** API remains available partly even without libfdisk (`dlopen_fdisk()` returns `-EOPNOTSUPP` path).

---

### FILE: `sources/base-system/systemd/src/shared/fdset.c`
- **Purpose:** FD set abstraction on top of generic `Set`, with lifecycle, enumeration, cloexec, and discovery helpers.
- **Important symbols/config:** `fdset_new_fill()`, `fdset_new_listen_fds()`, `fdset_close_others()`, `fdset_put_dup()`, `fdset_close(async)`.
- **Dependencies:** `/proc/self/fd`, `sd_listen_fds`, fd/path/stat helpers, async close helper.
- **Integration role:** Common utility for passing/retaining/closing fd collections across process transitions.
- **Risks:** Integer-to-pointer encoding guard (`INT_MAX` invalid), `/proc` dependency for fill, possible racey fd state during enumeration.
- **Study notes:** `fdset_new_fill(filter_cloexec)` can both filter and enforce CLOEXEC to sanitize inherited descriptors.

### FILE: `sources/base-system/systemd/src/shared/fdset.h`
- **Purpose:** Declares FDSet API and iteration macros.
- **Important symbols/config:** `FDSET_FOREACH`, constructors (`new_array/new_fill/new_listen_fds`), close/free variants.
- **Dependencies:** iterator/shared forward headers.
- **Integration role:** Public facade for fd-set operations across shared and manager code.
- **Risks:** Iterator-based traversal assumes stable set during iteration.
- **Study notes:** Distinct `fdset_free_async()` path exists for non-blocking descriptor teardown.

---

### FILE: `sources/base-system/systemd/src/shared/fido2-util.c`
- **Purpose:** Generates random FIDO2 salts and reads fixed-size salts from file/socket-like sources.
- **Important symbols/config:** `fido2_generate_salt()`, `fido2_read_salt_file()`, `FIDO2_SALT_SIZE` enforcement.
- **Dependencies:** random generator, secure file reading (`read_full_file_full` with strict flags), iovec helpers.
- **Integration role:** Cryptographic support utility for FIDO2 credential-related flows.
- **Risks:** Strict size requirement (exact bytes), world-readable warning path, socket read path uses generated abstract bind name.
- **Study notes:** Offset behavior: `offset==0` means “read full” mode bound to requested salt size.

### FILE: `sources/base-system/systemd/src/shared/fido2-util.h`
- **Purpose:** Minimal API surface for FIDO2 salt helpers.
- **Important symbols/config:** Two function declarations only.
- **Dependencies:** shared-forward (`iovec`).
- **Integration role:** Included by components needing salt bootstrap.
- **Risks:** Callers must manage sensitive memory lifecycle of returned iovec.
- **Study notes:** Generation and read paths are intentionally separate to support deterministic external salt files.

---

### FILE: `sources/base-system/systemd/src/shared/find-esp.c`
- **Purpose:** Locates and validates ESP/XBOOTLDR mountpoints and underlying partition metadata.
- **Important symbols/config:** `find_esp_and_warn*_full`, `find_xbootldr_and_warn*_full`, verification pipeline (`verify_esp`, `verify_xbootldr`, `verify_fsroot_dir`), relax env vars.
- **Dependencies:** blkid (optional), udev (`sd-device`), statx, btrfs helper, path chasing, partition GUID constants.
- **Integration role:** Boot tooling backend (e.g., operations needing authoritative ESP/XBOOTLDR path/device details).
- **Risks:** Privilege/container differences alter checks; env overrides can bypass strict validation; ENOKEY used for “not found” outcome.
- **Study notes:** Two metadata backends: blkid for privileged recovery contexts, udev for unprivileged mode.

### FILE: `sources/base-system/systemd/src/shared/find-esp.h`
- **Purpose:** Declares full and convenience wrappers for ESP/XBOOTLDR discovery.
- **Important symbols/config:** `_full` variants return path/fd/partition offsets/UUID/devid; inline wrappers expose simpler forms.
- **Dependencies:** shared forward types (`sd_id128_t`, `dev_t`).
- **Integration role:** Shared callable interface for boot-related commands/libraries.
- **Risks:** Callers must handle `-ENOKEY` distinctly from hard failures.
- **Study notes:** `*_at_full` supports root-fd-relative searches for chroot-like contexts.

---

### FILE: `sources/base-system/systemd/src/shared/firewall-util.c`
- **Purpose:** nftables/netfilter management utilities for masquerade, local DNAT, generic nft set operations, and config parsing.
- **Important symbols/config:** table/set names (`io.systemd.nat`, `map_port_ipport`, `masq_saddr`), `fw_nftables_add_masquerade`, `fw_nftables_add_local_dnat`, `fw_nftables_init_family`, `config_parse_nft_set`.
- **Dependencies:** `sd-netlink` nft message APIs, netfilter kernel headers, addr/socket parsing helpers.
- **Integration role:** Programmatic firewall backend for systemd networking features requiring NAT/DNAT and dynamic set updates.
- **Risks:** External `nft flush ruleset` destroys state (code retries on `-ENOENT`), strict protocol/AF checks, manual key/data packing and endian handling are error-prone.
- **Study notes:** DNAT map key is `(l4proto, dport)`; data is `(remote address, remote port)` with family-dependent register layout.

### FILE: `sources/base-system/systemd/src/shared/firewall-util.h`
- **Purpose:** Exposes nftables operation APIs and NFT set context model.
- **Important symbols/config:** `NFTSetSource`, `NFTSet`, `NFTSetContext`, modify helpers (`iprange`, `ip`, `any`), parser flags (`NETWORK` vs `CGROUP`).
- **Dependencies:** config parser forward and netlink/shared types.
- **Integration role:** Used by config readers/runtime enforcers to map declarative nft set directives into netlink actions.
- **Risks:** Caller must pass valid nft identifiers and protocol families; source-type restrictions depend on parse mode.
- **Study notes:** Includes string-table lookups for both nfproto and set source, enabling human-readable config surface.

---

### FILE: `sources/base-system/systemd/src/shared/fork-notify.c`
- **Purpose:** Fork/exec helper that waits for `sd_notify` readiness from child, plus utilities to manage spawned helper lifecycles.
- **Important symbols/config:** `fork_notify()`, `on_child_notify()`, `on_child_exit()`, `fork_notify_terminate*()`, `journal_fork()`, `fork_journal_remote()`.
- **Dependencies:** `sd-event`, notify socket helpers, pidref/process helpers, runtime scope/output mode, executable discovery, filesystem attrs.
- **Integration role:** Reliable “spawn and wait until READY=1” primitive for auxiliary processes (journal tailing, journal-remote).
- **Risks:** Child exits before notify yields protocol error; notification sender PID is validated; child pre-exec handler runs in constrained post-fork state.
- **Study notes:** Event priorities favor notify reception before child-exit handling; `fork_journal_remote` also prepares output path and attempts `NOCOW` flag.

### FILE: `sources/base-system/systemd/src/shared/fork-notify.h`
- **Purpose:** Public declarations for notify-aware forking and helper wrappers.
- **Important symbols/config:** `fork_notify_handler_t`, `fork_notify`, terminate helpers, `journal_fork`, `fork_journal_remote`.
- **Dependencies:** output mode and shared forward types.
- **Integration role:** Interface consumed by components that need supervised helper subprocess startup.
- **Risks:** Callers must retain/terminate returned `PidRef` appropriately.
- **Study notes:** API cleanly separates generic fork-notify from journal-specific convenience routines.

