# Research: sources/virtualization-containers/qemu/qapi/block-export.json

Source group: `group-036564-88db6242916d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/qapi/accelerator.json`
- **Purpose:** Defines QMP schema for accelerator capability/status reporting.
- **Key symbols:** `KvmInfo`, `query-kvm` (deprecated), `x-accel-stats` (unstable debug), `Accelerator` enum, `AcceleratorInfo`, `query-accelerators`.
- **Configuration surface:** `Accelerator` currently enumerates `hvf`, `kvm`, `mshv`, `nvmm`, `qtest`, `tcg`, `whpx`, `xen`.
- **Dependencies:** Includes `common.json`; uses `HumanReadableText` return type for debug stats.
- **Integration role:** Management layers can discover active accelerator and compiled-in accelerators to adapt launch policy and observability.
- **Risks/study notes:** Prefer `query-accelerators` over `query-kvm`; treat `x-accel-stats` output as unstable/non-contractual.

## FILE: `sources/virtualization-containers/qemu/qapi/acpi-hest.json`
- **Purpose:** Adds GHESv2 CPER error injection API for ACPI error-path testing.
- **Key symbols:** `inject-ghes-v2-error` with `cper: str` (base64 raw CPER payload), marked `unstable`.
- **Dependencies:** Tied to ACPI 6.1 GHESv2 and UEFI CPER record format semantics (external spec dependency).
- **Integration role:** Test/debug interface for injecting platform hardware error records into guest-visible ACPI machinery.
- **Risks:** Payload correctness is entirely caller-driven; malformed/incorrect CPER content can make tests misleading.
- **Study notes:** Treat as experimental API surface; verify caller-side CPER construction separately from QMP transport.

## FILE: `sources/virtualization-containers/qemu/qapi/acpi.json`
- **Purpose:** Defines ACPI table injection options plus ACPI _OST status query/event reporting.
- **Key symbols:** `AcpiTableOptions`, `ACPISlotType`, `ACPIOSTInfo`, `query-acpi-ospm-status`, `ACPI_DEVICE_OST` event.
- **Configuration surface:** ACPI table header override fields (`sig`, OEM fields, compiler fields) and mutually exclusive `file` vs `data` table sources.
- **Dependencies:** Uses QAPI primitive types and event/command model; no explicit include in this snippet.
- **Integration role:** Supports custom ACPI table provisioning and host-side visibility into guest OSPM status indication flows.
- **Risks:** `file`/`data` misuse and header override truncation behavior can produce invalid tables silently.
- **Study notes:** For hotplug/status workflows, pair `query-acpi-ospm-status` polling with `ACPI_DEVICE_OST` event handling.

## FILE: `sources/virtualization-containers/qemu/qapi/audio.json`
- **Purpose:** Full QAPI model for audio backend configuration and runtime introspection.
- **Key symbols:** `AudiodevPerDirectionOptions`, backend-specific option structs, `AudioFormat`, `AudiodevDriver`, discriminated union `Audiodev`, `query-audiodevs`.
- **Configuration surface:** Common in/out stream knobs (mixing, fixed settings, frequency/channels/format, buffering), plus per-backend knobs (ALSA/JACK/PA/PipeWire/SDL/CoreAudio/etc.).
- **Dependencies:** Heavy compile-time gating via `if` conditions such as `CONFIG_AUDIO_*`, `CONFIG_DBUS_DISPLAY`, `CONFIG_SPICE`.
- **Integration role:** Canonical schema behind `-audiodev`/QMP-style audio configuration; `query-audiodevs` exposes effective config state.
- **Risks:** Backend availability is build-dependent; invalid option combinations are documented (`mixing-engine`/`fixed-settings` and fixed-format fields).
- **Study notes:** Focus on union discriminator `driver` and backend-gated members when building portable management tooling.

## FILE: `sources/virtualization-containers/qemu/qapi/authz.json`
- **Purpose:** Defines object property schemas for user authorization backends.
- **Key symbols:** `QAuthZListPolicy`, `QAuthZListFormat`, `QAuthZListRule`, `AuthZListProperties`, `AuthZListFileProperties`, `AuthZPAMProperties`, `AuthZSimpleProperties`.
- **Configuration surface:** Rule-based allow/deny matching (`exact`/`glob`), file-backed policy loading with optional live refresh, PAM service binding, single-identity allowlist.
- **Dependencies:** Implicitly consumed by object creation flows (e.g., authz objects referenced by other subsystems).
- **Integration role:** Shared authz policy model used by services needing identity authorization decisions.
- **Risks:** `authz-listfile` refresh can fail closed (all auth fails until next successful reload); policy defaults to deny.
- **Study notes:** Treat match format and default policy as security-critical; validate rule order and fallback behavior.

## FILE: `sources/virtualization-containers/qemu/qapi/block-core.json`
- **Purpose:** Core block-layer QAPI schema: image/node metadata, stats, block graph ops, jobs, snapshots, backup/mirror/stream, create/amend, and events.
- **Major dependencies:** Includes `common.json`, `crypto.json`, `job.json`, `sockets.json`; many types depend on crypto/job/socket enums and structs.
- **Key model anchors:** `BlockdevOptions` (large discriminated union over `BlockdevDriver`), `BlockDeviceInfo`, `ImageInfo`, `BlockStats`, `BlockJobInfo`, `BlockdevCreateOptions`, `BlockdevAmendOptions`.
- **Operational command families:** Query (`query-block`, `query-blockstats`, `query-named-block-nodes`), graph mutations (`blockdev-add/reopen/del/set-active`), data movement jobs (`blockdev-backup`, `blockdev-mirror`, `block-stream`, `block-commit`), bitmap lifecycle, internal snapshots, threshold/throttle/debug ops.
- **Event surface:** Rich async events (`BLOCK_IO_ERROR`, `BLOCK_JOB_*`, `BLOCK_IMAGE_CORRUPTED`, `BLOCK_WRITE_THRESHOLD`, quorum events) for orchestration and failure handling.
- **Compatibility/feature flags:** Extensive `deprecated` members/commands (`drive-backup`, legacy job commands, filename-based `top/base`), and many `unstable` debug/experimental interfaces (`x-*` commands, unstable fields).
- **Build/config gating:** Many drivers/options are conditional (`CONFIG_BLKIO`, `CONFIG_REPLICATION`, `HAVE_HOST_BLOCK_DEVICE`, `CONFIG_ZSTD`, Linux-only fields), so schema capability is binary-dependent.
- **High-risk knobs:** Unvalidated metadata edits (`change-backing-file`), assumptions like `target-is-zero`, forced amend operations (`x-blockdev-amend` + `force`), and error-policy choices that can trade correctness vs availability.
- **Integration role:** This is the central contract between management plane and QEMU block graph lifecycle.
- **Study notes:** Learn this file by slices: 1) graph/type system, 2) job lifecycle, 3) bitmap/incremental backup semantics, 4) create/amend paths, 5) event-driven error handling.

## FILE: `sources/virtualization-containers/qemu/qapi/block-export.json`
- **Purpose:** QAPI for exporting block nodes to external protocols/interfaces.
- **Key symbols:** NBD server lifecycle (`nbd-server-start/add/remove/stop`), generic export API (`block-export-add/del`, `query-block-exports`), `BlockExportOptions` union, `BlockExportInfo`, `BLOCK_EXPORT_DELETED`.
- **Export types/config:** `nbd`, `vhost-user-blk`, `fuse`, `vduse-blk` with type-specific option structs and compile-time gating.
- **Dependencies:** Includes `sockets.json` and `block-core.json`; reuses block node references and bitmap types.
- **Integration role:** Bridges internal block graph nodes to client-facing storage endpoints with lifecycle and threading controls.
- **Risks:** Legacy NBD commands are deprecated; removal mode `hard` drops active clients; `safe` may fail under active use.
- **Study notes:** Pay attention to `iothread`/`fixed-iothread`/multi-thread constraints and `allow-inactive` semantics for migration-oriented flows.

## FILE: `sources/virtualization-containers/qemu/qapi/block.json`
- **Purpose:** VM-facing block control layer built on top of `block-core.json`.
- **Key symbols:** Media/tray commands (`eject`, `blockdev-open-tray`, `blockdev-close-tray`, `blockdev-remove-medium`, `blockdev-insert-medium`, `blockdev-change-medium`), enums (`BiosAtaTranslation`, `FloppyDriveType`, `BlockdevChangeReadOnlyMode`), events (`DEVICE_TRAY_MOVED`, `PR_MANAGER_STATUS_CHANGED`), throttle/histogram commands.
- **Dependencies:** Includes `block-core.json` and reuses core block structs (`BlockIOThrottle`, histogram types, PR manager info).
- **Integration role:** Guest-device-centric operational APIs (removable media UX, throttle tuning, latency instrumentation, PR manager visibility).
- **Compatibility notes:** Several commands still accept deprecated `device` while preferring `id` (QOM/device path style).
- **Risks:** Tray operations are stateful and guest-lock sensitive; combined medium-change behavior depends on force/read-only mode choices.
- **Study notes:** For automation, treat media workflows as event-driven (`DEVICE_TRAY_MOVED`) and validate throttle-group side effects before applying per-device limits.

