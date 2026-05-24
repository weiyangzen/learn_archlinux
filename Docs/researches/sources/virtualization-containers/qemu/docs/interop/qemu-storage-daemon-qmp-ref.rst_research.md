# Research: sources/virtualization-containers/qemu/docs/interop/qemu-storage-daemon-qmp-ref.rst

Source group: `group-036170-cab69406bcd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/interop/barrier.rst`
- **Purpose:** Documents QEMU `input-barrier` client-side protocol for interoperating with Barrier KVM software.
- **Important symbols/config:** Length-prefixed framing (`uint32` network byte order), initial `"Barrier"` handshake, command set (`CINN`, `DMMV`, `DKDN`, `CALV`, error codes like `EICV`).
- **Dependencies:** Barrier protocol definitions (`barrier/src/lib/barrier/protocol_types.h`), QEMU input subsystem.
- **Integration role:** Contract between external Barrier server and QEMU client device; drives remote keyboard/mouse/clipboard and state sync.
- **Risks:** Version negotiation mismatch (`EICV`), sequence-number misuse around `CEnter`/clipboard, resolution change race (`DINF`/`CIAK`), keepalive timeout handling.
- **Study notes:** Track command directionality carefully; many semantics depend on prior state (entered screen, active seq, screen geometry).

### `sources/virtualization-containers/qemu/docs/interop/bitmaps.rst`
- **Purpose:** Full conceptual and operational guide for dirty bitmaps and incremental backup workflows.
- **Important symbols/config:** Bitmap granularity/size formula, status flags (`recording`, `busy`, `persistent`, `inconsistent`), core QMP APIs (`block-dirty-bitmap-*`, `blockdev-backup`, `transaction` with `completion-mode`).
- **Dependencies:** QMP (`qemu-qmp-ref`), qcow2 persistence semantics, block jobs/event model (`BLOCK_JOB_*`).
- **Integration role:** Central interoperability layer for backup management stacks to build full/incremental chains safely.
- **Risks:** Disabled bitmap data loss risk, persistent bitmap inconsistency after unclean close, partial transactional backup outcomes, typo risk in examples (`blockev-backup` appears once).
- **Study notes:** Separate “transaction accepted” from “jobs succeeded”; grouped completion mode is critical for VM-wide crash-consistent multi-disk policy.

### `sources/virtualization-containers/qemu/docs/interop/dbus-display.rst`
- **Purpose:** Entry doc for exporting QEMU display over D-Bus (`-display dbus`).
- **Important symbols/config:** Object path prefix `/org/qemu/Display1/`, standard introspection support, generated API from `ui/dbus-display1.xml`.
- **Dependencies:** D-Bus runtime and Sphinx4 for rendered interface docs.
- **Integration role:** Enables out-of-process UIs and display protocol bridges.
- **Risks:** Without Sphinx4, readers only see XML include fallback; interface understanding depends on XML schema details.
- **Study notes:** Pair with `dbus.rst` for security model and with XML file for actual methods/signals/properties.

### `sources/virtualization-containers/qemu/docs/interop/dbus-vmstate.rst`
- **Purpose:** Describes D-Bus VMState helper-data migration mechanism.
- **Important symbols/config:** Interface `org.qemu.VMState1`, unique helper `Id`, `id-list` property, 1MB transfer cap, strict timing expectations.
- **Dependencies:** QEMU migration stream, D-Bus helper processes, `backends/dbus-vmstate1.xml`.
- **Integration role:** Lets auxiliary processes checkpoint/restore their own state during VM migration.
- **Risks:** Non-unique IDs, slow state save replies causing migration failure, size cap overflow.
- **Study notes:** Treat it as a helper synchronization bus protocol, not general bulk-state transport.

### `sources/virtualization-containers/qemu/docs/interop/dbus-vnc.rst`
- **Purpose:** D-Bus management/monitoring interface doc for standalone `qemu-vnc`.
- **Important symbols/config:** Bus name `org.qemu.vnc`, object root `/org/qemu/Vnc1/`, schema `tools/qemu-vnc/qemu-vnc1.xml`.
- **Dependencies:** D-Bus stack, Sphinx4 doc generation.
- **Integration role:** External control plane for VNC connection lifecycle and observability.
- **Risks:** Interface details hidden if XML not consulted; security policy left to deployment.
- **Study notes:** Read alongside generic D-Bus security guidance in `dbus.rst`.

### `sources/virtualization-containers/qemu/docs/interop/dbus.rst`
- **Purpose:** Architectural/security guidance for using D-Bus among QEMU and helper processes.
- **Important symbols/config:** Private-per-VM bus recommendation, UID/GID isolation patterns, example `dbus-daemon` policy, `org.qemu.*` namespace guidance.
- **Dependencies:** `dbus-daemon`, optional SELinux/AppArmor, referenced docs `dbus-vmstate`, `dbus-display`.
- **Integration role:** Baseline trust model and policy design for all QEMU D-Bus interfaces.
- **Risks:** Shared UID deployments provide weak isolation; D-Bus transport-level controls alone are insufficient without method-level validation.
- **Study notes:** Treat this as threat-model guidance, not protocol schema; enforce least privilege by identity and MAC labels.

### `sources/virtualization-containers/qemu/docs/interop/firmware.json`
- **Purpose:** QAPI schema defining firmware descriptors consumed by management software.
- **Important symbols/config:** Enums (`FirmwareOSInterface`, `FirmwareDevice`, `FirmwareArchitecture`, `FirmwareFeature`, `FirmwareFlashMode`), discriminated union `FirmwareMapping`, top-level `Firmware` struct and descriptor search/override precedence rules.
- **Dependencies:** QAPI tooling, machine/arch compatibility, command-line mappings (`-drive`, `-machine pflash*`, `-bios`, `-kernel`, `uefi-vars-*` devices).
- **Integration role:** Standard metadata contract for selecting compatible firmware binaries/NVRAM templates and platform requirements.
- **Risks:** Mis-declaring features (`secure-boot` without `requires-smm` implications), wrong flash mode handling, stale search precedence assumptions, typo risk in docs (“recommened”).
- **Study notes:** The schema encodes policy-relevant semantics (security, migration compatibility, machine matching), not just filenames.

### `sources/virtualization-containers/qemu/docs/interop/index.rst`
- **Purpose:** Toctree index for system emulation interoperability docs.
- **Important symbols/config:** Ordered toctree includes protocol/spec references (barrier, bitmaps, dbus*, qmp, storage, vfio/vhost, etc.).
- **Dependencies:** Sphinx documentation build.
- **Integration role:** Navigation hub connecting operator/developer-facing interop specifications.
- **Risks:** Index drift can hide docs from rendered manual if not listed.
- **Study notes:** Use it to map conceptual areas (control plane, storage formats, device protocols).

### `sources/virtualization-containers/qemu/docs/interop/live-block-operations.rst`
- **Purpose:** Operational guide for live block jobs (`stream`, `commit`, `mirror`, `backup`) with practical QMP flows.
- **Important symbols/config:** Core commands (`block-stream`, `block-commit`, `drive-mirror`/`blockdev-mirror`, `blockdev-backup`), job lifecycle events (`BLOCK_JOB_READY`, `BLOCK_JOB_COMPLETED`, `BLOCK_JOB_CANCELLED`), sync modes.
- **Dependencies:** QMP, block graph concepts (`node-name`, backing chains), NBD for migration example.
- **Integration role:** Procedure-level bridge between raw APIs and real maintenance/migration/backup workflows.
- **Risks:** Terminology confusion (file name vs point-in-time), dangerous cancellation timing, deprecated command usage (`drive-backup`), example inconsistencies (one `device=node-B` typo where `node-D` expected).
- **Study notes:** Distinguish operations that pivot active layer (`mirror/active commit`) from one-shot copy jobs (`backup`).

### `sources/virtualization-containers/qemu/docs/interop/nbd.rst`
- **Purpose:** QEMU-specific behavior notes for NBD protocol support.
- **Important symbols/config:** `base:allocation`, `qemu:dirty-bitmap:<name>`, `qemu:allocation-depth`, feature-by-version matrix.
- **Dependencies:** NBD spec upstream, QEMU internal/external NBD components (`block/nbd.c`, `blockdev-nbd.c`, `qemu-nbd.c`).
- **Integration role:** Interop compatibility planning between QEMU versions and NBD clients/servers.
- **Risks:** Cross-version assumptions for advanced options/flags; metadata context negotiation failures.
- **Study notes:** Version table is key for rollout planning; bitmap export ties directly to incremental-backup ecosystems.

### `sources/virtualization-containers/qemu/docs/interop/parallels.rst`
- **Purpose:** Binary spec for Parallels expandable image file format.
- **Important symbols/config:** Header fields (`magic`, `data_off`, `ext_off`, flags), BAT semantics, Format Extension framework, dirty bitmap feature encoding.
- **Dependencies:** Sector/cluster arithmetic, extension parsing, checksum verification.
- **Integration role:** Enables read/write and bitmap interoperability with Parallels disk artifacts.
- **Risks:** Header variant handling (`WithoutFreeSpace` vs `WithouFreSpacExt`), offset unit differences (sectors vs clusters), extension flag misinterpretation (`NECESSARY`, `TRANSIT`).
- **Study notes:** Validate BAT uniqueness/alignment constraints early; extension parsing determines forward-compat behavior.

### `sources/virtualization-containers/qemu/docs/interop/pr-helper.rst`
- **Purpose:** Socket protocol between QEMU `pr-manager-helper` and external persistent-reservation helper.
- **Important symbols/config:** Big-endian framing, feature negotiation dwords, single-command-at-a-time per socket, 16-byte CDB constraints for `0x5E/0x5F`, max 8KiB payloads.
- **Dependencies:** SCSI PR IN/OUT semantics, Unix FD passing via ancillary data.
- **Integration role:** Security/privilege separation for SCSI persistent reservations in `scsi-block`/`scsi-generic`.
- **Risks:** Protocol violation causes socket close; concurrent command misuse on same socket; malformed CDB lengths.
- **Study notes:** Reply always includes status + size + 96-byte sense block; parse sense validity only on CHECK CONDITION.

### `sources/virtualization-containers/qemu/docs/interop/prl-xml.rst`
- **Purpose:** Minimal XML descriptor spec (`DiskDescriptor.xml`) for Parallels disk/snapshot chains.
- **Important symbols/config:** `Disk_Parameters`, `StorageData/Storage/Image`, `Snapshots/Shot`, `TopGUID`, predefined GUID semantics (top and backup IDs), strict `Padding=0` requirement.
- **Dependencies:** Underlying image files (plain/compressed), snapshot GUID graph consistency.
- **Integration role:** Metadata interoperability layer for opening/managing Parallels disks in QEMU.
- **Risks:** Unsupported split-image cases, unspecified vendor nodes must be preserved, incorrect top snapshot interpretation.
- **Study notes:** Treat unknown XML fields as passthrough; do not mutate nodes outside documented subset.

### `sources/virtualization-containers/qemu/docs/interop/qcow2.rst`
- **Purpose:** Authoritative on-disk qcow2 format specification.
- **Important symbols/config:** Header fields/features, extension types, refcount/L1/L2 mapping, compressed/extended L2 entries, snapshots, bitmap extension and directory/table/data layouts, encryption (AES legacy, LUKS).
- **Dependencies:** Big-endian parsing, feature-bit compatibility rules, crypt/LUKS metadata format.
- **Integration role:** Core storage interoperability contract for tooling, migration, backups, and metadata integrity.
- **Risks:** Mis-handling incompatible/autoclear bits, cluster/refcount limits, external data file constraints, bitmap consistency bit semantics, encryption-mode pitfalls.
- **Study notes:** Keep clear separation between logical guest mapping and host cluster management; extension bits gate safe write behavior.

### `sources/virtualization-containers/qemu/docs/interop/qed_spec.rst`
- **Purpose:** QED image format spec (legacy/alternate copy-on-write format).
- **Important symbols/config:** Header (`cluster_size`, `table_size`, feature bitmaps, `l1_table_offset`), two-level tables, special offsets (`0` unallocated, `1` zero cluster), `QED_F_NEED_CHECK`.
- **Dependencies:** Little-endian parsing, consistency checker logic.
- **Integration role:** Documents compatibility and recovery semantics for QED images.
- **Risks:** Unknown mandatory feature bits, dirty image reopening without check, offset alignment/duplication corruption.
- **Study notes:** `QED_F_NEED_CHECK` is operationally critical; consistency scan invariants are explicit and strict.

### `sources/virtualization-containers/qemu/docs/interop/qemu-ga-ref.rst`
- **Purpose:** Generated QGA protocol reference anchor.
- **Important symbols/config:** `.. qapi-doc:: qga/qapi-schema.json` with `QGA` namespace.
- **Dependencies:** QAPI schema/doc generation pipeline.
- **Integration role:** Canonical command/event schema source for guest-agent clients.
- **Risks:** Human-readable detail not present here; consumers must inspect generated output/schema.
- **Study notes:** Use with `qmp-spec.rst` for transport/protocol framing and with `qemu-ga.rst` for daemon runtime config.

### `sources/virtualization-containers/qemu/docs/interop/qemu-ga.rst`
- **Purpose:** User/admin manual for running and configuring `qemu-ga`.
- **Important symbols/config:** Transport methods (`virtio-serial`, `isa-serial`, `unix-listen`, `vsock-listen`), RPC allow/block lists, fsfreeze hook, config precedence (file then CLI, lists accumulate).
- **Dependencies:** Guest OS device paths, config parser (Desktop Entry style), host-hypervisor RPC callers.
- **Integration role:** Operational endpoint that exposes guest-side management actions to host tooling.
- **Risks:** Misconfigured RPC policy can overexpose or block needed actions; fsfreeze restrictions override general policy.
- **Study notes:** Explicitly model allow/block interaction order; default transport path assumptions vary by method.

### `sources/virtualization-containers/qemu/docs/interop/qemu-qmp-ref.rst`
- **Purpose:** Generated QMP API reference anchor for full machine protocol command/event schema.
- **Important symbols/config:** `.. qapi-doc:: qapi/qapi-schema.json` under `QMP` namespace.
- **Dependencies:** QAPI schema and Sphinx generation.
- **Integration role:** Canonical command/event type reference consumed by management applications.
- **Risks:** This file alone has no inline details; schema drift requires regenerated docs.
- **Study notes:** Pair with `qmp-spec.rst` for wire/protocol behavior.

### `sources/virtualization-containers/qemu/docs/interop/qemu-storage-daemon-qmp-ref.rst`
- **Purpose:** Generated QMP reference for QEMU Storage Daemon (`QSD`) namespace.
- **Important symbols/config:** `.. qapi-doc:: storage-daemon/qapi/qapi-schema.json`.
- **Dependencies:** Storage daemon QAPI schema generation.
- **Integration role:** Separate control API surface for storage-daemon deployments vs full system emulator.
- **Risks:** Users may confuse QSD vs QMP namespaces/command availability.
- **Study notes:** Treat as distinct API contract even when command names look similar.

### `sources/virtualization-containers/qemu/docs/interop/qmp-spec.rst`
- **Purpose:** Wire-level QMP specification shared by QEMU and QGA endpoints.
- **Important symbols/config:** Greeting/capability negotiation (`qmp_capabilities`), command forms (`execute`, `exec-oob`), response/error envelopes, async event format, parser recovery strategy, downstream `__` extension policy.
- **Dependencies:** JSON (UTF-8 input, ASCII output behavior), command schemas in QMP/QGA refs.
- **Integration role:** Base interoperability contract for all QMP clients/servers and transport-agnostic tooling.
- **Risks:** Not handling OOB reordering correctly, assuming member order, poor ID correlation, parser desync on broken transports.
- **Study notes:** Capability negotiation is mandatory state transition; strict argument validation is part of compatibility guarantees.

