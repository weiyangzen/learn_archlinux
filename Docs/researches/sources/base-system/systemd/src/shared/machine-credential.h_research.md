# Research: sources/base-system/systemd/src/shared/machine-credential.h

Source group: `group-008818-aa02138aa8fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/shared/loop-util.c`
- **Purpose:** Full lifecycle manager for loop devices: create/configure, open existing, lock/unlock, resize, sync, metadata updates, and teardown.
- **Important symbols/config:** `loop_configure*()` (fast path `LOOP_CONFIGURE` + fallback), `loop_device_make*()`, `loop_device_open*()`, `loop_device_refresh_size()`, `loop_device_set_autoclear()`, `loop_device_set_filename()`, env knob `SYSTEMD_LOOP_DIRECT_IO`.
- **Dependencies/integration:** Heavy kernel ioctl usage (`LOOP_*`, `BLKPG`), `sd_device`, blockdev helpers, udev-race mitigations via BSD `flock`, sysfs tuning for discard limits, GPT sector probing helpers.
- **Risks:** Many kernel-version workarounds and race windows (udev, async `LOOP_CLR_FD`, partscan races). Behavior differs by filesystem/kernel for `O_DIRECT` and partition scanning.
- **Study notes:** This file encodes compatibility policy; when debugging loop attach failures, follow error paths `-ENOANO/-EUCLEAN/-EBUSY` and fallback transitions first.

## FILE: `sources/base-system/systemd/src/shared/loop-util.h`
- **Purpose:** Public API and object model (`LoopDevice`) for loop/foreign block-device handling.
- **Important symbols/config:** `LoopDevice` fields (`fd`, `lock_fd`, `nr`, `diskseq`, `created`, backing metadata), `LOOP_DEVICE_IS_FOREIGN`, make/open/refresh/flock/sync/autoclear/filename APIs.
- **Dependencies/integration:** Used by image/mount/dissect flows that need robust loop setup and metadata tracking.
- **Risks:** Callers must honor ownership/cleanup semantics (`relinquished`, ref/unref) to avoid leaked or prematurely-cleared devices.
- **Study notes:** Read alongside `loop-util.c` to map struct fields to lifecycle transitions.

## FILE: `sources/base-system/systemd/src/shared/loopback-setup.c`
- **Purpose:** Ensures loopback netdev is up and has `127.0.0.1/8` and `::1/128`.
- **Important symbols/config:** `loopback_setup()`, async netlink requests (`RTM_NEWADDR`, `RTM_SETLINK`), state tracking with `n_messages`, timeout `LOOPBACK_SETUP_TIMEOUT_USEC`.
- **Dependencies/integration:** `sd-netlink`/rtnl helpers; intended for early boot/network baseline.
- **Risks:** Permission failures in unprivileged contexts; code treats many failures as warnings and proceeds.
- **Study notes:** Explicitly races kernel’s implicit address setup by design to get synchronous completion guarantees.

## FILE: `sources/base-system/systemd/src/shared/loopback-setup.h`
- **Purpose:** Declares `loopback_setup(void)`.
- **Integration role:** Small boundary for components that need loopback readiness without pulling netlink details.
- **Risk/study note:** Behavior is intentionally non-fatal; callers should not expect strict enforcement.

## FILE: `sources/base-system/systemd/src/shared/lsm-util.c`
- **Purpose:** Detects whether a named LSM appears in `/sys/kernel/security/lsm`.
- **Important symbols/config:** `lsm_supported(const char *name)`.
- **Dependencies/integration:** `read_one_line_file`, `extract_first_word`, `path_is_mount_point` for securityfs availability checks.
- **Risks:** Returns `-ENOPKG`-style uncertainty when securityfs is unmounted; callers must distinguish “unsupported” vs “undetectable”.
- **Study notes:** Parsing is simple comma tokenization; useful helper for feature gating.

## FILE: `sources/base-system/systemd/src/shared/lsm-util.h`
- **Purpose:** Public declaration for `lsm_supported`.
- **Integration role:** Shared feature probe API.
- **Risk/study note:** Return value is tri-state-ish (`true/false/<0`), not pure boolean.

## FILE: `sources/base-system/systemd/src/shared/luo-util.c`
- **Purpose:** Wraps Linux Live Update (`/dev/liveupdate`) session API and systemd FD-store preservation mapping.
- **Important symbols/config:** `luo_open_device`, session create/retrieve/finish, preserve/retrieve FD by token, `luo_parse_serialization`, `luo_preserve_fd_stores`, `LUO_MAPPING_INDEX` logic.
- **Dependencies/integration:** Kernel liveupdate ioctls, `sd-json` parsing/building, memfd for mapping payload, env `SYSTEMD_LUO_SERIALIZE_FD`.
- **Risks:** Single-owner `/dev/liveupdate`; partial preserve failures are tolerated per-FD (warn + continue), so recovery may be incomplete.
- **Study notes:** Token 0 is reserved for mapping memfd; remaining tokens assigned sequentially.

## FILE: `sources/base-system/systemd/src/shared/luo-util.h`
- **Purpose:** Declares LUO API and documents mapping schema semantics.
- **Important symbols/config:** `LUO_SESSION_NAME` (`"systemd"`), `LUO_MAPPING_INDEX` (`0`).
- **Integration role:** Contract between current PID1 serialization and post-kexec restore path.
- **Risk/study note:** Schema/documentation here is critical to compatibility across boots.

## FILE: `sources/base-system/systemd/src/shared/machine-bind-user.c`
- **Purpose:** Prepares host user/group records to be injected/mapped into a machine/container context.
- **Important symbols/config:** collision checks against target `/etc/passwd` and `/etc/group`, `find_free_uid()` in `MAP_UID_MIN..MAP_UID_MAX`, `machine_bind_user_prepare()`.
- **Dependencies/integration:** `userdb`/`groupdb` resolution, JSON-backed `UserRecord`/`GroupRecord` builders, path/home mapping.
- **Risks:** Refuses root/nobody and non-private-group users; depends on target passwd/group state at prepare time (possible drift).
- **Study notes:** Preserves sensitive JSON variants (hashed passwords/SSH keys) by reusing source variant nodes.

## FILE: `sources/base-system/systemd/src/shared/machine-bind-user.h`
- **Purpose:** Data model (`MachineBindUserData`, `MachineBindUserContext`) and preparation API.
- **Integration role:** Consumer-facing structure for later injection and mount/table updates.
- **Risk/study note:** Context owns multiple refcounted records; cleanup must use provided destructor.

## FILE: `sources/base-system/systemd/src/shared/machine-credential.c`
- **Purpose:** Parses and stores machine credentials from inline values or files/credential store.
- **Important symbols/config:** `machine_credential_add/set/load/find`, secure erase in teardown, name validation via `credential_name_valid`.
- **Dependencies/integration:** escape parsing (`cunescape`), secure file loading (`READ_FULL_FILE_SECURE` + optional socket connect), credentials-dir lookup.
- **Risks:** Duplicate IDs are fatal for add path; input parsing format is strict (`id:value`).
- **Study notes:** Loaded data is copied into context-managed memory and erased on cleanup.

## FILE: `sources/base-system/systemd/src/shared/machine-credential.h`
- **Purpose:** Credential structs and API declarations.
- **Integration role:** Shared container for CLI/options processing and runtime credential injection.
- **Risk/study note:** Callers must invoke `machine_credential_context_done()` for secret cleanup.

## FILE: `sources/base-system/systemd/src/shared/machine-id-setup.c`
- **Purpose:** Establishes and commits `/etc/machine-id` with fallback sources and transient bind-mount strategy.
- **Important symbols/config:** `machine_id_setup()`, `machine_id_commit()`, source order: `/run/machine-id` → `/var/lib/dbus/machine-id` → credential → container UUID/firmware UUID → random.
- **Dependencies/integration:** `sd-id128`, mount/namespace helpers, credentials API (`system.machine_id`), `sd_notify` export of resolved machine ID.
- **Risks:** Complex mount/namespace flow; writeability and initrd/chroot/container conditions materially alter behavior.
- **Study notes:** Transient mode writes `"uninitialized\n"` then bind-mounts runtime ID file over `/etc/machine-id`.

## FILE: `sources/base-system/systemd/src/shared/machine-id-setup.h`
- **Purpose:** Declares machine-id setup/commit APIs and flags.
- **Important symbols/config:** `MACHINE_ID_SETUP_FORCE_TRANSIENT`, `MACHINE_ID_SETUP_FORCE_FIRMWARE`.
- **Integration role:** Used in early boot / first-boot flows.
- **Risk/study note:** Flag combinations change persistence guarantees.

## FILE: `sources/base-system/systemd/src/shared/machine-register.c`
- **Purpose:** Registers/unregisters machines with machined using varlink first, D-Bus fallback.
- **Important symbols/config:** `register_machine()`, `register_machine_with_fallback_and_log()`, `unregister_machine*()`, D-Bus `RegisterMachineEx` compatibility fallback.
- **Dependencies/integration:** `sd-varlink`, `sd-bus`, runtime scope paths (`system` vs `user`), `PidRef` metadata.
- **Risks:** Feature mismatch between varlink and legacy D-Bus (notably `allocateUnit` semantics).
- **Study notes:** Context tracks successful registrations per scope for symmetric unregister.

## FILE: `sources/base-system/systemd/src/shared/machine-register.h`
- **Purpose:** Defines registration payload/context and API.
- **Important symbols/config:** `MachineRegistration` fields include networking, SSH/control addresses, PID leader data.
- **Integration role:** Shared contract between nspawn/vm tooling and machined registration layer.
- **Risk/study note:** Optional fields map differently across varlink/D-Bus paths.

## FILE: `sources/base-system/systemd/src/shared/machine-util.c`
- **Purpose:** Parsing/lookup helpers for machine image, disk, and bind-volume specs.
- **Important symbols/config:** enum string tables (`image_format`, `disk_type`, `block_driver`, `qemu_device_driver`), `parse_disk_spec`, `bind_volume_parse`, `machine_storage_name_split`.
- **Dependencies/integration:** parsing helpers, `storage-util` validators, size/boolean parsers.
- **Risks:** Prefix parsing is permissive/order-agnostic; unknown prefixes become path segment silently by design.
- **Study notes:** `BindVolume` extra options are strict one-time setters; duplicates/error fallback to `-EINVAL`.

## FILE: `sources/base-system/systemd/src/shared/machine-util.h`
- **Purpose:** Declares machine parsing enums/APIs and `BindVolume` schema.
- **Important symbols/config:** `ReadOnlyMode`, tristate mapper, `BIND_VOLUME_INIT`.
- **Integration role:** Used by machinectl/vmspawn/nspawn argument handling.
- **Risk/study note:** In-out semantics of `parse_disk_spec()` mean caller defaults matter.

## FILE: `sources/base-system/systemd/src/shared/macvlan-util.c`
- **Purpose:** String table mapping for `MacVlanMode`.
- **Important symbols/config:** `macvlan_mode_to_string/from_string` via table.
- **Integration role:** Shared parser/formatter for netdev config.
- **Risk/study note:** Minimal logic; correctness tied to enum/table synchronization.

## FILE: `sources/base-system/systemd/src/shared/macvlan-util.h`
- **Purpose:** Defines `MacVlanMode` enum (kernel values) and lookup declarations.
- **Integration role:** Type-safe bridge between config strings and `linux/if_link.h` constants.
- **Risk/study note:** Directly aliases kernel constants; kernel header drift could impact build compatibility.

## FILE: `sources/base-system/systemd/src/shared/main-func.c`
- **Purpose:** Common main() lifecycle helpers (prepare/finalize/exit mapping).
- **Important symbols/config:** `main_prepare`, `main_finalize`, `exit_failure_if_negative`, `exit_failure_if_nonzero`.
- **Dependencies/integration:** closes shared agents/pager, emits `sd_notify` status fields.
- **Risks:** Assumes global subsystems are safe to close in finalize path.
- **Study notes:** Used through macros in `main-func.h` for consistent program wrappers.

## FILE: `sources/base-system/systemd/src/shared/main-func.h`
- **Purpose:** Macros to generate standardized `main()` functions.
- **Important symbols/config:** `_DEFINE_MAIN_FUNCTION`, `DEFINE_MAIN_FUNCTION`, `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE`.
- **Integration role:** Enforces uniform startup/shutdown and exit code policy across binaries.
- **Risk/study note:** Positive return values may mean failure under the “positive failure” variant.

## FILE: `sources/base-system/systemd/src/shared/meson.build`
- **Purpose:** Build manifest for `src/shared`: source list, generated targets, optional feature-gated files, and libshared assembly.
- **Important symbols/config:** `shared_sources`, custom targets (`syscall-list.inc`, protocol/dns tables, ethtool data), `libshared_static`, `libshared`.
- **Dependencies/integration:** Large dependency matrix (`libkmod`, `libmicrohttpd`, SELinux, etc.) and compile-time feature flags (`ENABLE_*`, `HAVE_*`).
- **Risks:** Misconfigured feature flags alter API surface/compiled units; generated artifacts are build-critical.
- **Study notes:** Confirms all files in this work item are part of `libshared` source aggregation.

## FILE: `sources/base-system/systemd/src/shared/metrics.c`
- **Purpose:** Generic varlink metrics server wiring and helper methods for listing/describing metric families.
- **Important symbols/config:** `metrics_setup_varlink_server`, `metrics_method_list`, `metrics_method_describe`, `metric_build_send_*`, `MetricFamilyType` table.
- **Dependencies/integration:** varlink interface `io.systemd.Metrics`, `sd-json` builders, event-loop attachment.
- **Risks:** Requires `SD_VARLINK_METHOD_MORE` semantics; generator callback failures abort stream.
- **Study notes:** “List” only emits families with `generate` handlers; others are metadata-only.

## FILE: `sources/base-system/systemd/src/shared/metrics.h`
- **Purpose:** Defines metric family types/struct and helper API.
- **Integration role:** Reusable contract for daemons exposing metrics via varlink.
- **Risk/study note:** Caller-supplied `MetricFamily` arrays are sentinel-terminated (`name == NULL` convention in C side).

## FILE: `sources/base-system/systemd/src/shared/microhttpd-util.c`
- **Purpose:** Runtime-loaded libmicrohttpd integration plus optional GnuTLS permission/cert checks.
- **Important symbols/config:** `dlopen_microhttpd`, response helpers (`mhd_respond*`), `check_permissions`, `setup_gnutls_logger`.
- **Dependencies/integration:** dynamic symbols from libmicrohttpd and libgnutls, systemd logging bridge.
- **Risks:** Many compile/runtime feature branches (`HAVE_MICROHTTPD`, `HAVE_GNUTLS`, version conditionals); TLS auth failures must propagate as HTTP responses.
- **Study notes:** Uses symbol indirection everywhere, so troubleshooting requires checking both compile flags and runtime `dlopen` results.

## FILE: `sources/base-system/systemd/src/shared/microhttpd-util.h`
- **Purpose:** Compatibility macros, symbol declarations, and HTTP/TLS helper APIs for microhttpd.
- **Important symbols/config:** renamed-option compatibility defines, cleanup helpers for daemon/response objects, `mhd_respond` macros.
- **Integration role:** Shields callers from libmicrohttpd API/version churn.
- **Risk/study note:** Macro compatibility layer is dense; verify resulting symbol names for target microhttpd version.

## FILE: `sources/base-system/systemd/src/shared/mkdir.c`
- **Purpose:** Labeled directory creation wrappers that combine SELinux prepare/clear and SMACK fixups.
- **Important symbols/config:** `mkdirat_label`, `mkdir*_safe_label`, `mkdir*_parents_label`, `mkdir_p_label`.
- **Dependencies/integration:** `mkdir` internals from basic library, SELinux/SMACK helpers.
- **Risks:** Labeling failures can differ from plain mkdir behavior; callers should handle security-context-specific errors.
- **Study notes:** Core primitive is `mkdirat_label`; others delegate to generic recursive/safe helpers.

## FILE: `sources/base-system/systemd/src/shared/mkdir.h`
- **Purpose:** Public labeled mkdir API and convenience inline wrappers.
- **Integration role:** Standard way for shared code to create directories with MAC labeling.
- **Risk/study note:** Exports basic mkdir header too (`../basic/mkdir.h`), so namespace overlap awareness is needed.

## FILE: `sources/base-system/systemd/src/shared/mkfs-util.c`
- **Purpose:** Filesystem creation orchestration across many FS types (ext*, btrfs, f2fs, xfs, vfat, swap, squashfs, erofs).
- **Important symbols/config:** `make_filesystem`, `mkfs_exists`, `mkfs_supports_root_option`, label mangling helpers, `mkfs_options_from_env`.
- **Dependencies/integration:** external mkfs tools, fork/exec sandbox flags, optional copy-in for vfat via `mcopy`, reproducibility env handling.
- **Risks:** Tool availability/version quirks and per-FS option differences; some quiet modes rely on stdout redirection hacks.
- **Study notes:** Extensive per-filesystem argument crafting; this is policy-heavy and a common portability hotspot.

## FILE: `sources/base-system/systemd/src/shared/mkfs-util.h`
- **Purpose:** Declares mkfs capability/provisioning API and flags.
- **Important symbols/config:** `MKFS_QUIET`, `MKFS_DISCARD`, `MKFS_FS_VERITY`.
- **Integration role:** Consumer interface for image/build/partition provisioning flows.
- **Risk/study note:** `make_filesystem()` behavior strongly depends on `fstype` string and external binary semantics.

## FILE: `sources/base-system/systemd/src/shared/module-util.c`
- **Purpose:** Runtime libkmod loader + kernel module insertion helper with denylist awareness.
- **Important symbols/config:** `dlopen_libkmod`, `module_setup_context`, `module_load_and_warn`, proc-cmdline parse of `module_blacklist`.
- **Dependencies/integration:** libkmod dynamic symbols, kernel cmdline helpers, structured logging policy by error class.
- **Risks:** Feature compiled out path returns `-EOPNOTSUPP`; blacklist handling differs between kmod-layer and kernel-layer enforcement.
- **Study notes:** Return aggregation preserves non-benign insertion failures while downgrading expected misses (`-ENODEV/-ENOENT`) in logs.

## FILE: `sources/base-system/systemd/src/shared/module-util.h`
- **Purpose:** Exposes libkmod symbol wrappers and module helper APIs with stub fallbacks.
- **Important symbols/config:** conditional `HAVE_KMOD` API surface, cleanup macros, list iteration macro.
- **Integration role:** Lets callers compile regardless of libkmod availability.
- **Risk/study note:** Stubbed inline versions always return `-EOPNOTSUPP`; callers must branch accordingly.

## FILE: `sources/base-system/systemd/src/shared/mount-setup.c`
- **Purpose:** Boot-time API filesystem mount orchestration (`/proc`, `/sys`, `/dev`, `/run`, cgroup2, etc.) plus relabeling and default runtime dirs.
- **Important symbols/config:** `mount_table`, `mount_setup_early`, `mount_setup`, `mount_cgroupfs`, mount option probes (`memory_hugetlb_accounting`, `usrquota`), container-aware modes.
- **Dependencies/integration:** mount/mountpoint helpers, SELinux/SMACK relabeling, `dev_setup`, inaccessible-node setup, propagation mode adjustment.
- **Risks:** Early-boot critical path with environment-dependent behavior (container, EFI, SMACK/SELinux); mount failures can be fatal or ignored per-entry.
- **Study notes:** `MountMode` flags define reliability contract; `N_EARLY_MOUNT` is curated for pre-policy boot needs.

## FILE: `sources/base-system/systemd/src/shared/mount-setup.h`
- **Purpose:** Public API for mount setup and mount-point classification helpers.
- **Important symbols/config:** `mount_point_is_api`, `mount_point_ignore`, `mount_setup_early`, `mount_setup`, `mount_cgroupfs`.
- **Integration role:** Used by init and container/mount logic to standardize API FS handling.
- **Risk/study note:** Classification helpers encode policy; consumers should not duplicate path lists independently.

