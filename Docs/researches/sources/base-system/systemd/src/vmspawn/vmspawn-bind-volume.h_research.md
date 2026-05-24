# Research: sources/base-system/systemd/src/vmspawn/vmspawn-bind-volume.h

Source group: `group-008891-db0d2696a6e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-008891-db0d2696a6e5

### FILE: `sources/base-system/systemd/src/vmspawn/meson.build`
- **Purpose:** Build-gates `vmspawn` on `ENABLE_VMSPAWN`, defines the `systemd-vmspawn` executable and a focused unit test target.
- **Important config:** `conf.get('ENABLE_VMSPAWN') != 1` short-circuits with `subdir_done()`.
- **Important symbols:** `vmspawn_sources`, `vmspawn_extract_sources`, `executables += [...]`, `test_template` referencing object `systemd-vmspawn`.
- **Dependencies:** Meson templates from parent build (`executable_template`, `test_template`) and listed C units.
- **Integration role:** Central compilation manifest for vmspawn features (QMP, varlink, mounts, settings, scope, storage binding).
- **Risks/study notes:** Test coverage appears minimal here (only `test-vmspawn-util.c` explicitly); runtime-heavy code paths rely on broader systemd test infrastructure.

### FILE: `sources/base-system/systemd/src/vmspawn/test-vmspawn-util.c`
- **Purpose:** Unit test for `escape_qemu_value()` behavior.
- **Important symbols:** `ESCAPE_QEMU_VALUE_CHECK` macro pair, `TEST(escape_qemu_value)`, `DEFINE_TEST_MAIN(LOG_INFO)`.
- **Behavior covered:** Comma-escaping logic (`"," -> ",,"`), empty-string passthrough.
- **Dependencies:** systemd test helpers (`tests.h`), string utilities (`streq`), vmspawn util API.
- **Integration role:** Protects CLI/QEMU argument escaping correctness from regressions.
- **Risks/study notes:** No explicit OOM/overflow-path tests even though function includes overflow guard.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-bind-volume.c`
- **Purpose:** Convert bind-volume/storage descriptors or passed FDs into `DriveInfo` objects and prepare them for QMP attach.
- **Important symbols/config:** `disk_type_from_bind_volume_config()`, `vmspawn_bind_volume_acquire()`, `vmspawn_bind_volume_attach_fd()`, `vmspawn_bind_volume_prepare_boot()`.
- **Key behavior:** Rejects directory volumes for block devices; validates fd type/access mode; sets `QMP_DRIVE_*` flags (`READ_ONLY`, `REMOVABLE`, `BLOCK_DEVICE`) from metadata/open mode.
- **Dependencies:** storage acquisition APIs (`storage_acquire_volume`), varlink link refs, stat/fcntl validation helpers, QMP attach entrypoint.
- **Integration role:** Bridge between high-level volume config / runtime fd passing and QMP block-device pipeline.
- **Risks/study notes:** Error-id propagation is conditional; attach path relies on caller fd semantics and may reject O_PATH/WRONLY unexpectedly if caller-side contract is unclear.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-bind-volume.h`
- **Purpose:** Public interface for bind-volume acquisition/cleanup/boot preparation and runtime fd attach.
- **Important symbols:** `BindVolumes`, `vmspawn_bind_volume_acquire`, `vmspawn_bind_volume_prepare_boot`, `vmspawn_bind_volume_attach_fd`.
- **Config semantics:** Empty config defaults to `virtio-blk` via helper.
- **Dependencies:** `DiskType`, `RuntimeScope`, `DriveInfo`, `VmspawnQmpBridge`.
- **Integration role:** Shared contract for CLI/bootstrap and varlink hotplug paths.
- **Risks/study notes:** Header comments clarify ID semantics (`provider:volume`) vs internal QMP IDs, important when correlating API-visible names to QMP graph objects.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-mount.c`
- **Purpose:** Parse and store runtime mount declarations for virtiofs usage.
- **Important symbols:** `runtime_mount_parse`, `runtime_mount_done`, `runtime_mount_context_done`.
- **Key behavior:** Parses `source[:target]`, resolves source to absolute cwd-based path, requires source directory, requires absolute target.
- **Dependencies:** token parsing (`extract_first_word`), path utils, directory checks, dynamic array growth.
- **Integration role:** Pre-QEMU mount model preparation (feeds virtiofs-related setup elsewhere).
- **Risks/study notes:** Strict `:` parsing and absolute-target requirement can reject user input that appears valid superficially.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-mount.h`
- **Purpose:** Data model/API for runtime mounts.
- **Important symbols:** `RuntimeMount`, `RuntimeMountContext`, parse and cleanup functions.
- **Config fields:** includes read-only bit plus source/target UID placeholders (`UID_INVALID` initialized in parser).
- **Dependencies:** forward shared types only.
- **Integration role:** Stable struct contract for mount parsing and downstream mount wiring.
- **Risks/study notes:** UID fields are present but not set here beyond invalid defaults; assignment likely deferred elsewhere.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-qemu-config.c`
- **Purpose:** Safe INI-style writer for QEMU `-readconfig`.
- **Important symbols:** validators (`qemu_config_*_valid`), `qemu_config_key`, `qemu_config_keyf`, `qemu_config_section_impl`.
- **Key behavior:** Rejects unsafe chars in type/id/key/value (newline, quote, `=` as applicable) before writing.
- **Dependencies:** stdio, varargs formatting, systemd logging/errno helpers.
- **Integration role:** Shared low-level config emission utility for vmspawn-generated QEMU configs.
- **Risks/study notes:** Validation is minimal/syntax-focused; semantic key/value validity is deferred to QEMU.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-qemu-config.h`
- **Purpose:** Public API and macro wrapper (`qemu_config_section(...)`) for config writing helpers.
- **Important symbols:** `_printf_` and `_sentinel_` annotated APIs; macro adds `NULL` sentinel automatically.
- **Dependencies:** `macro.h`, `stdio.h`.
- **Integration role:** Prevents repetitive manual formatting and common varargs mistakes in callers.
- **Risks/study notes:** Callers using `qemu_config_section_impl` directly must preserve alternating key/value + sentinel contract.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-qmp.c`
- **Purpose:** Core asynchronous QMP orchestration layer for drive/network/virtiofs/vsock setup, hotplug/remove/replace, feature probing, and lifecycle start.
- **Important symbols/config:**
  - `DriveInfo` allocation/free and registries (`block_devices`, `block_devices_by_qmp_id`).
  - Block-device pipeline callbacks: `on_add_*`, `drive_info_add_fail`, teardown ordering.
  - Ephemeral overlay flow: `qmp_setup_ephemeral_drive`, `blockdev-create` continuation via pending jobs.
  - Runtime mutation flow: `vmspawn_qmp_remove_block_device`, `vmspawn_qmp_replace_block_device`.
  - Feature probes: `probe_io_uring`, `probe_schema`, cached in `bridge->features`.
- **Dependencies:** `qmp-client`, `sd-json`, `sd-event`, varlink for hotplug replies, hashmap/set/string helpers, blockdev/stat helpers.
- **Integration role:** Central state machine between vmspawn control plane and QEMU monitor protocol; all dynamic device operations converge here.
- **Risks:** High callback/state complexity with multi-stage async rollback; correctness depends on state flags (`ADD_FAILED`, `REPLACE_PENDING`, etc.) and teardown order. Race handling is explicit but nontrivial.
- **Study notes:** Trace one full path each for regular add, ephemeral add, replace, and DEVICE_DELETED cleanup; those paths encode most invariants.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-qmp.h`
- **Purpose:** Public type/system contract for QMP bridge and device configuration structures.
- **Important symbols/config:** `VmspawnQmpBridge`, `QmpDriveFlags`, `BlockDeviceStateFlags`, `DriveInfo`, `MachineConfig`, feature flags.
- **Design details:** 3-phase lifecycle (`init`/probe/setup/start), dual maps for drives (user ID + QMP ID), hotplug-port pool size constant.
- **Dependencies:** forward declarations for QMP/varlink/shared systemd types.
- **Integration role:** Interface boundary used by varlink layer and vmspawn setup code.
- **Risks/study notes:** Many invariants are encoded as comments (ownership, pending states, mutable-flag mask); callers must respect them to avoid async protocol breakage.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-scope.c`
- **Purpose:** Manage transient systemd scope unit lifecycle for VM process tracking and cleanup.
- **Important symbols:** `allocate_scope`, `terminate_scope`, helper `append_controller_property`.
- **Key behavior:** Builds `StartTransientUnit` call with PID refs (main + auxiliary), fallback retry without pidfd if unknown/read-only property errors, then waits for job completion.
- **Dependencies:** sd-bus stack, job-wait helpers, pidref/event utilities, systemd unit constants.
- **Integration role:** Anchors VM processes under machine scope/slice with controller identity and cleanup semantics.
- **Risks/study notes:** Recursive fallback in `allocate_scope` is controlled (`allow_pidfd` flips false) but worth noting for debugging property compatibility issues.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-scope.h`
- **Purpose:** Scope management API + `SocketServicePair` struct declaration.
- **Important symbols:** `allocate_scope`, `terminate_scope`, `SocketServicePair`.
- **Dependencies:** shared-forward declarations.
- **Integration role:** Exposes bus-scope lifecycle to vmspawn orchestration code.
- **Risks/study notes:** `SocketServicePair` cleanup function is declared but not shown in this group; locate implementation when tracing socket/service helper lifecycle.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-settings.c`
- **Purpose:** Cleanup helper for extra drives and string-table mappings for user-facing vmspawn enum settings.
- **Important symbols:** `extra_drive_context_done`, `DEFINE_STRING_TABLE_LOOKUP` for console mode/transport, firmware, confidential computing.
- **Dependencies:** `string-table.h`, enum definitions from header.
- **Integration role:** Canonical text↔enum conversion for CLI/IPC parsing and serialization.
- **Risks/study notes:** String tables are the compatibility surface; additions must keep table and enum order synchronized.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-settings.h`
- **Purpose:** vmspawn settings model (extra drives, console/firmware/coco enums, selected settings mask bits).
- **Important symbols/config:** `ExtraDrive`, `ConsoleMode`, `ConsoleTransport`, `Firmware`, `ConfidentialComputing`, `SettingsMask`.
- **Notable config:** `SettingsMask` is sparse bitmask, not a dense enum.
- **Dependencies:** `machine-util.h` for `ImageFormat`/`DiskType`.
- **Integration role:** Shared typed configuration substrate for parser and runtime setup code.
- **Risks/study notes:** Sparse bit positions imply protocol/ABI sensitivity; changing them can break persisted/serialized masks.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-util.c`
- **Purpose:** Utility layer for host capability checks, QEMU binary/firmware discovery, OVMF metadata parsing, vsock CID assignment, and QEMU arg escaping.
- **Important symbols/config:**
  - Capability checks: `qemu_check_kvm_support`, `qemu_check_vsock_support`.
  - Firmware discovery/parsing: `list_ovmf_config`, `load_firmware_data`, `find_ovmf_config`.
  - Binary lookup: `find_qemu_binary`.
  - Vsock: `vsock_fix_child_cid` (hash then random fallback retries).
  - Arg escaping: `escape_qemu_value`.
- **Dependencies:** JSON dispatch (`sd-json`), XDG/path/conf search helpers, siphash/random utilities, ioctl vhost-vsock APIs.
- **Integration role:** Supplies environment- and platform-dependent decisions consumed by vmspawn launch setup.
- **Risks:** Firmware matching uses substring logic for machine globs; practical but heuristic. Vsock CID assignment has bounded retries and may fail under heavy collisions.
- **Study notes:** Firmware selection path is policy-heavy; map include/exclude feature precedence before changing boot defaults.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-util.h`
- **Purpose:** Architecture capability macros, QEMU machine-type constants, shared utility API declarations.
- **Important symbols/config:** `ARCHITECTURE_SUPPORTS_*`, `QEMU_MACHINE_TYPE`, `ARCHITECTURE_NEEDS_PCIE_ROOT_PORTS`, `KERNEL_CMDLINE_SIZE`, `QEMU_SERIAL_CONSOLE_NAME`.
- **Dependencies:** compile-time architecture macros and shared-forward types.
- **Integration role:** Compile-time feature gating and runtime helper interface contract across vmspawn modules.
- **Risks/study notes:** Macro decisions directly affect QMP topology assumptions (notably PCIe hotplug needs); keep synchronized with QEMU backend expectations.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-varlink.c`
- **Purpose:** Expose VM control API over varlink and translate requests/events to/from QMP.
- **Important symbols/config:**
  - Context/state: `VmspawnVarlinkContext`, subscriber hashmap with per-link event filters.
  - Method handlers: terminate/pause/resume/power/reboot/describe, plus storage add/remove/replace.
  - QMP event bridge: `on_qmp_event`, pending job dispatch (`JOB_STATUS_CHANGE`), `DEVICE_DELETED` forwarding.
- **Dependencies:** sd-varlink server/runtime, qmp-client, bind-volume and qmp modules, JSON dispatch helpers.
- **Integration role:** External control plane endpoint (`runtime_dir/control`) for live VM operations and event streaming.
- **Risks:** Async lifetime/refcount handling is delicate (links retained for callbacks/subscriptions). Disconnect handling intentionally differentiates subscribers vs one-shot method callers.
- **Study notes:** Storage methods are thin wrappers over qmp/bind-volume logic; review error mapping to varlink IDs for API stability.

### FILE: `sources/base-system/systemd/src/vmspawn/vmspawn-varlink.h`
- **Purpose:** Public API for initializing and freeing varlink control context over an existing QMP bridge.
- **Important symbols:** opaque `VmspawnVarlinkContext`, `vmspawn_varlink_setup`, `vmspawn_varlink_context_free`.
- **Dependencies:** cleanup utilities and QMP bridge API.
- **Integration role:** Connects transport/control setup into vmspawn startup sequence.
- **Risks/study notes:** Ownership transfer is explicit (`vmspawn_varlink_context_free` frees bridge too in implementation); callers must avoid double-free patterns.

