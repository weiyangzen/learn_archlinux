# Research: sources/virtualization-containers/libvirt/src/qemu/libvirt-qemu.sysusers.conf

Source group: `group-029625-da4a86050107`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/qemu/libvirt-qemu.sysusers.conf`
- **Purpose:** Systemd sysusers definition for libvirt’s QEMU runtime identity and group membership.
- **Important symbols/configuration:** `g qemu 107` (group), `u qemu 107:qemu` (user with fixed UID/GID), `m qemu kvm` (adds `qemu` user to `kvm` group).
- **Dependencies:** Consumed by `systemd-sysusers` at install/boot time; assumes group IDs don’t conflict with distro policy.
- **Integration role:** Ensures predictable service account setup for QEMU driver permissions (especially `/dev/kvm` access via `kvm` group).
- **Risks:** Static UID/GID `107` may collide on some systems; missing/incorrect `kvm` group membership breaks acceleration.
- **Study notes:** Cross-check how packaging overrides UID/GID and whether non-systemd builds provide equivalent account provisioning.

### `sources/virtualization-containers/libvirt/src/qemu/libvirt_qemu_probes.d`
- **Purpose:** DTrace/SystemTap probe provider spec for QEMU monitor lifecycle and monitor I/O tracing.
- **Important symbols/configuration:** `provider libvirt`, probe names like `qemu_monitor_send_msg`, `qemu_monitor_recv_event`, `qemu_monitor_io_*`.
- **Dependencies:** Built only when DTrace probe support is enabled; tied to monitor implementation (`qemu_monitor.c`) and module loading.
- **Integration role:** Generates trace headers/objects and optional `.stp` script used for observability/debugging in production/test environments.
- **Risks:** Probe argument schema drift vs call sites can break tracing builds; event/message probes may expose sensitive data in traces.
- **Study notes:** Map each probe to emit point in `qemu_monitor.c` to understand exact timing and payload fidelity.

### `sources/virtualization-containers/libvirt/src/qemu/libvirtd_qemu.aug`
- **Purpose:** Augeas lens for parsing/editing `/etc/libvirt/qemu.conf`.
- **Important symbols/configuration:** Core grammar combinators (`str_entry`, `bool_entry`, `int_entry`, `str_array_entry`), grouped entries (`vnc_entry`, `security_entry`, etc.), compatibility parser `obsolete_entry`.
- **Dependencies:** Augeas runtime (`Util.stdexcl`, `transform`), file format assumptions (key/value and array syntax).
- **Integration role:** Enables structured config management/testing (including old keys) without breaking comments/whitespace semantics.
- **Risks:** Lens must track `qemu.conf` key evolution; mismatched grammar can reject valid configs or silently ignore new settings.
- **Study notes:** Compare key coverage against current `qemu.conf.in`; verify array parsing edge cases and quote handling.

### `sources/virtualization-containers/libvirt/src/qemu/meson.build`
- **Purpose:** Build/install orchestration for the QEMU driver module, helper binaries, probes, config templates, and runtime directories.
- **Important symbols/configuration:** `qemu_driver_sources`, `WITH_DTRACE_PROBES`, `WITH_QEMU`, `qemu_conf` generation, sysusers install/rename (`libvirt-qemu.conf`), daemon/module/unit registration.
- **Dependencies:** Meson toolchain, optional dtrace/systemtap conversion tools, many libs (`gnutls`, `libnbd`, `libnl`, `selinux`, etc.).
- **Integration role:** Central wiring between source files and libvirt’s modular daemon layout (`virtqemud`, driver module, helper `virt-qemu-run`).
- **Risks:** Feature-flag combinations can produce missing artifacts; generated-file chaining hack (`@CONFIG@`) is brittle if template flow changes.
- **Study notes:** Track which outputs are gated by `WITH_QEMU` vs always generated; confirm install paths for distro packaging expectations.

### `sources/virtualization-containers/libvirt/src/qemu/qemu.conf.in`
- **Purpose:** Canonical template and documentation for QEMU driver runtime config (`/etc/libvirt/qemu.conf`).
- **Important symbols/configuration:** Extensive keys for TLS, VNC/SPICE/RDP/chardev, migration/backup, security labeling, cgroups, process limits, storage, namespaces, logging, helper paths, debug knobs.
- **Dependencies:** Runtime components like `virtlogd`, `swtpm`, `qemu-pr-helper`, TLS cert/key layout, host security stack (SELinux/AppArmor/seccomp/cgroups).
- **Integration role:** Operator-facing control surface consumed by QEMU driver config parser; defaults and comments encode operational policy.
- **Risks:** Misconfiguration can cause startup failures, insecure remote access, backup/migration failures, or conflicting shutdown behavior with `libvirt-guests.service`.
- **Study notes:** Focus on interactions among `default_tls_*` and per-feature TLS overrides, plus migration/backup port policies and ownership/security options.

### `sources/virtualization-containers/libvirt/src/qemu/qemu_alias.c`
- **Purpose:** Device alias generation and normalization for domain devices, ensuring stable QEMU object IDs and cross-subsystem references.
- **Important symbols/configuration:** `qemuAssignDeviceAliases` orchestrator; per-device alias functions; constants like `QEMU_DRIVE_HOST_PREFIX`; helper alias builders (`qemuAliasForSecret`, `qemuAliasTLSObjFromSrcAlias`, etc.).
- **Dependencies:** Domain model types (`virDomain*Def`), capability checks (`qemuDomainSupportsPCIMultibus`, `qemuDomainIsQ35`), utility/string helpers.
- **Integration role:** Feeds IDs used in command-line/QMP object graphs, block jobs, secrets/TLS objects, PR helpers, vhost-user chardev naming.
- **Risks:** Alias collisions or legacy naming mismatches can break hotplug, blockdev paths, or monitor operations; backcompat branches increase complexity.
- **Study notes:** Trace alias consumers in command generation and monitor paths, especially disk `qomName` logic and controller special-casing.

### `sources/virtualization-containers/libvirt/src/qemu/qemu_alias.h`
- **Purpose:** Public interface for alias assignment and alias-derived helper naming in QEMU driver code.
- **Important symbols/configuration:** Declarations for all alias assignment functions and object-specific alias constructors; `ATTRIBUTE_NONNULL` on selected helpers.
- **Dependencies:** Includes domain/capabilities/address headers; used by multiple QEMU driver translation units.
- **Integration role:** Contract layer that keeps alias semantics centralized while enabling reuse across backup, block, command, and hotplug paths.
- **Risks:** Header/API drift from implementation can create compile/runtime inconsistency; weak typing (`char *` aliases) relies on caller discipline.
- **Study notes:** Audit call graph to find which APIs assume aliases are preassigned vs lazy-generated.

### `sources/virtualization-containers/libvirt/src/qemu/qemu_backup.c`
- **Purpose:** End-to-end implementation of domain backup lifecycle (prepare, start, monitor, cancel, finalize) for push and pull modes.
- **Important symbols/configuration:** `qemuBackupBegin`, `qemuBackupPrepare`, `qemuBackupDiskPrepareData*`, `qemuBackupJobTerminate`, `qemuBackupNotifyBlockjobEnd`; TLS setup via `qemuBackupBeginPrepareTLS`; NBD pull export handling.
- **Dependencies:** QMP monitor transaction APIs, block job framework, checkpoint subsystem, security labeling, storage source creation, port allocator, fd-passing.
- **Integration role:** Coordinates backup XML semantics with running VM state, creates per-disk block jobs, optional checkpoints, optional NBD export, and job accounting/events.
- **Risks:** Multi-step failure paths are complex (checkpoint rollback, object cleanup, label restore, port release); partial success states can be subtle, especially pull mode + export/TLS.
- **Study notes:** Study error/cleanup paths around `job_started`, `nbd_running`, and checkpoint creation; verify state transitions for mixed disk outcomes.

### `sources/virtualization-containers/libvirt/src/qemu/qemu_backup.h`
- **Purpose:** External interface for backup operations and backup job event/stat handling.
- **Important symbols/configuration:** Entry points (`qemuBackupBegin`, `qemuBackupGetXMLDesc`, cancellation/notification/termination functions, stats query); test-exported bitmap-chain helper.
- **Dependencies:** Depends on domain/job/blockjob types from broader QEMU/libvirt internals.
- **Integration role:** Allows other QEMU driver components (job handling, monitor event handlers, APIs) to control and observe backup workflow.
- **Risks:** Lifecycle correctness depends on callers invoking cancel/notify/terminate in valid async job contexts.
- **Study notes:** Pair with callers in job/event code to confirm ordering guarantees and async job type usage (`VIR_ASYNC_JOB_BACKUP`).

