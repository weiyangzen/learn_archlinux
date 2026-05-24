# Research: sources/virtualization-containers/libvirt/src/qemu/virtqemud.service.extra.in

Source group: `group-029638-cdd57d6e2a4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_virtiofs.c`
- **Purpose:** Implements QEMU-side virtio-fs daemon (`virtiofsd`) handling: domain prep, command-line construction, start/stop, pid/socket management, and cgroup attachment.
- **Important symbols/config:**
  - `qemuVirtioFSBuildCommandLine`: builds `virtiofsd` args from `virDomainFSDef` + capabilities.
  - `QEMU_VHOST_USER_FS_FEATURE_SEPARATE_OPTIONS`: switches between modern `--shared-dir/--cache/...` style and legacy `-o source=...` style.
  - `qemuVirtioFSStart` / `qemuVirtioFSStop` / `qemuVirtioFSSetupCgroup` / `qemuVirtioFSPrepareDomain`.
  - PID file naming supports current and legacy format (`qemuVirtioFSCreatePidFilename*`).
- **Dependencies:** QEMU driver config/private structs, security labeling (`qemuSecurity*`), vhost-user helpers, pidfile/process utils, log manager (`domainLogContext*`), cgroup APIs, `/etc/subuid` + `/etc/subgid` parsing.
- **Integration role:** Called in VM lifecycle around filesystem passthrough setup; bridges domain XML FS settings into an external daemon process and ensures daemon is tracked/contained like other VM-adjacent processes.
- **Risks / edge cases:**
  - Capability-dependent option paths can diverge in behavior (modern path rejects flock/posix_lock options).
  - Cleanup paths unlink pid/socket; races are possible if process/socket state changed externally.
  - Unprivileged idmap preparation depends on host subid files and first matching entry.
  - Start success check is pidfile + `kill(pid,0)`; short-lived crash-after-start is only partially covered.
- **Study notes:** This file encodes backward-compat behavior (legacy CLI + legacy pidfile path), so compatibility constraints are central to maintenance.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_virtiofs.h`
- **Purpose:** Public interface for virtio-fs support routines used by other QEMU driver units.
- **Important symbols/config:** Prototypes for PID filename creation, command build, start/stop, cgroup setup, and per-domain preparation.
- **Dependencies:** Requires types like `virDomainObj`, `virDomainFSDef`, `virQEMUDriver`, `virQEMUDriverConfig`, `virCgroup`, `virCommand`.
- **Integration role:** Contract boundary; keeps `qemu_virtiofs.c` lifecycle logic reusable from orchestration code.
- **Risks:** Header-level API is minimal; behavioral constraints (e.g., `fs->sock` short-circuit semantics) are implicit in implementation, not documented here.
- **Study notes:** Good entry point for call-graph tracing of virtio-fs lifecycle in the QEMU driver.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/test_libvirtd_qemu.aug.in`
- **Purpose:** Augeas lens test fixture validating parse tree for libvirt QEMU daemon config.
- **Important symbols/config:** Large representative config includes TLS knobs, graphics/auth, cgroup lists, migration/backup ports, `virtiofsd_debug`, namespaces, helpers, shared filesystem paths, and many templated defaults (`@...@`).
- **Dependencies:** `Libvirtd_qemu.lns` lens and build-time substitutions in `@CONFIG@` and placeholder tokens.
- **Integration role:** Regression guard for config grammar; ensures config file keys map to expected Augeas tree structure.
- **Risks:** Fixture can drift if new config keys are added/renamed but test data isn’t updated; substitution tokens can hide environment-specific parse issues.
- **Study notes:** Useful canonical map of supported `qemu.conf` keys, including less-common options like `shared_filesystems` and `virtiofsd_debug`.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/virtqemud.init.in`
- **Purpose:** OpenRC init script template for `virtqemud`.
- **Important symbols/config:** `command`, `command_args="-d ..."`, `pidfile`, dependency declarations, and `reload()` via `SIGHUP`.
- **Dependencies:** OpenRC runtime (`openrc-run`, `start-stop-daemon`) and related services (`ceph`, `dbus`, `iscsid`, `virtlockd`, NFS ordering).
- **Integration role:** Packaging/runtime integration on OpenRC systems; controls daemon startup/shutdown/reload semantics.
- **Risks:** `VIRTQEMUD_TIMEOUT` is set but `retry` uses `VIRTQEMUD_TERMTIMEOUT`; possible variable mismatch/confusion.
- **Study notes:** Template placeholders (`@sbindir@`, `@runstatedir@`) indicate build-time distro integration path.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/virtqemud.service.extra.in`
- **Purpose:** Systemd unit fragment merged into a base template to add QEMU-daemon-specific dependencies and install behavior.
- **Important symbols/config:** `Requires/Wants/After` for `virtlogd.socket`, `virtlockd.socket`, `systemd-machined.service`, `remote-fs.target`; `KillMode=process`; install-time `Also=` sockets.
- **Dependencies:** Base systemd unit template and meson merge logic.
- **Integration role:** Ensures runtime ordering/socket activation relationships are present for `virtqemud`.
- **Risks:** Duplicate `After=` entries are harmless but can obscure intent; behavior depends on final merged unit, not this fragment alone.
- **Study notes:** Review alongside base unit to understand effective service policy.

### FILE: `sources/virtualization-containers/libvirt/src/qemu/virtqemud.socket.extra.in`
- **Purpose:** Empty socket-unit fragment placeholder for template merging.
- **Important symbols/config:** None in current content.
- **Dependencies:** Meson/unit-merge pipeline.
- **Integration role:** Reserved extension point; currently no socket overrides.
- **Risks:** Easy to assume socket customization exists when it does not.
- **Study notes:** Effective socket behavior must be read from the base template and other merged fragments.

