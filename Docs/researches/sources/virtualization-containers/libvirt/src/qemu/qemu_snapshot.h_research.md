# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_snapshot.h

Source group: `group-029635-e2ba627bf58f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_security.c`
- **Purpose:** QEMU-side wrapper layer around `virSecurityManager*` to apply/restore labels for domain resources (images, hostdev, memory, input, chardev, netdev, TPM, paths) with consistent transaction handling.
- **Important symbols/configuration:**  
  - `qemuSecuritySet*` / `qemuSecurityRestore*` family.  
  - `qemuSecurityCommandRun()` for launching helper commands with child process labels.  
  - `cfg->sharedFilesystems`, `priv->rememberOwner`, `priv->chardevStdioLogd`, mount namespace check via `qemuDomainNamespaceEnabled(..., QEMU_DOMAIN_NS_MOUNT)`.  
  - `lockMetadataException` used by TPM label operations.
- **Dependencies:** `qemu_domain.h`, `qemu_namespace.h`, `virSecurityManager` transaction API, `virCommand`.
- **Integration role:** Shared security entrypoint used by multiple QEMU subsystems (storage, device hotplug, helper processes like slirp, snapshot-related disk metadata moves).
- **Risks:**  
  - Highly repetitive wrapper pattern can drift if one call path misses commit/abort conventions.  
  - Namespace PID semantics are subtle (`RestoreAllLabel` intentionally avoids `vm->pid` after QEMU exit).  
  - `qemuSecurityMoveImageMetadata` must avoid type-mismatched metadata moves (explicitly guarded).
- **Study notes:** Focus on transaction lifecycle (`Start` -> operation -> `Commit` -> unconditional `Abort`) and when PID is `-1` vs `vm->pid`.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_security.h`
- **Purpose:** Public QEMU security API surface plus selective macro passthrough aliases to `virSecurityManager`.
- **Important symbols/configuration:**  
  - Prototypes for all wrapper functions in `qemu_security.c`.  
  - Macro aliases (e.g., `qemuSecuritySetSavedStateLabel`, `qemuSecuritySetSocketLabel`, `qemuSecurityPreFork`).
  - Explicit warning comment: do not blindly expose file-touching APIs without proper wrappers.
- **Dependencies:** `qemu_conf.h` and transitive security manager types.
- **Integration role:** Contract used by other QEMU modules; centralizes which security operations are “safe wrappers” vs direct passthrough.
- **Risks:** Header can diverge from implementation; macro aliases can obscure where real logic lives.
- **Study notes:** Track which APIs are true wrappers (transaction-aware) versus plain aliases.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_shim.c`
- **Purpose:** Standalone launcher for embedded libvirt QEMU domain runs from guest XML (`qemu:///embed`), with optional secrets loading.
- **Important symbols/configuration:**  
  - Event loop thread (`qemuShimEventLoop`) and quit coordination flags (`eventQuitFlag`, `eventPreventQuitFlag`, `eventQuitFD`).  
  - Signal handlers trigger domain destroy + event-loop wakeup.  
  - CLI options: `--secret`, `--root`, `--debug`, `--verbose`.  
  - Opens `secret:///embed?root=...` then `qemu:///embed?root=...`; runs `virDomainCreateXML`.
- **Dependencies:** libvirt public APIs (`virConnect*`, `virDomain*`, `virSecret*`, event APIs), GLib threading/options/files.
- **Integration role:** Tooling/runner binary for isolated QEMU instance execution outside the main daemon flow.
- **Risks:**  
  - Signal-path behavior is delicate (global `dom`, asynchronous teardown timing).  
  - Lifecycle correctness depends on event-loop/thread synchronization and pipe wakeups.  
  - Error paths must clean temp root, connections, and thread robustly.
- **Study notes:** Read the critical section around `qemuShimEventLoopPreventQuit/AllowQuit` to understand Ctrl-C safety during VM creation.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_slirp.c`
- **Purpose:** Manages external slirp-helper lifecycle/capabilities for user-mode networking.
- **Important symbols/configuration:**  
  - `qemuSlirp` object (`fd[2]`, feature bitmap, `pid`).  
  - Capability probing via `helper --print-capabilities` JSON (`qemuSlirpNewForHelper`).  
  - Feature enum mapping (`ipv4`, `ipv6`, `dbus-address`, `migrate`, `exit-with-parent`, etc.).  
  - `qemuSlirpStart()` builds helper command, passes fd, configures guest IP args, optional DBus migration state integration.
- **Dependencies:** DBus helpers (`qemu_dbus.h`), extdevice logging, security wrappers (`qemuSecurityCommandRun`, socket labeling), pidfile helpers, virCommand/json/bitmap.
- **Integration role:** Bridges domain NIC definition to a separate helper process and feeds resulting FD into QEMU (`qemuFDPassDirectNew`).
- **Risks:**  
  - Capability mismatch (incoming migration without `migrate` support) is fatal.  
  - DBus daemon startup/rollback handling is conditional and error-sensitive.  
  - PID file and process cleanup must stay correct to avoid orphan helpers.
- **Study notes:** Follow `qemuSlirpOpen` (socket label boundary) and `qemuSlirpStart` error path (`killDBusDaemon`, pid cleanup).

## `sources/virtualization-containers/libvirt/src/qemu/qemu_slirp.h`
- **Purpose:** Type and API declarations for slirp helper integration.
- **Important symbols/configuration:**  
  - `qemuSlirpFeature` enum and `VIR_ENUM_DECL(qemuSlirpFeature)`.  
  - `struct qemuSlirp { int fd[2]; virBitmap *features; pid_t pid; }`.  
  - Lifecycle APIs: `qemuSlirpNew*`, `qemuSlirpStart/Stop`, `qemuSlirpSetupCgroup`.
- **Dependencies:** `qemu_conf.h`, `virbitmap.h`, `virenum.h`.
- **Integration role:** Shared interface used by network setup/teardown code in QEMU driver.
- **Risks:** Feature enum and helper capability strings must stay synchronized.
- **Study notes:** Keep header enum order aligned with `VIR_ENUM_IMPL` in `.c`.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_snapshot.c`
- **Purpose:** Core snapshot orchestration for QEMU domains: create, redefine, revert, delete, metadata management, and disk/memory handling across active/inactive/internal/external/manual modes.
- **Important symbols/configuration:**  
  - Entry points: `qemuSnapshotCreateXML`, `qemuSnapshotRevert`, `qemuSnapshotDelete`, `qemuSnapshotDiscardAllMetadata`.  
  - Preparation/validation: `qemuSnapshotCreateXMLValidateDef`, `qemuSnapshotPrepare`, disk-type checks, snapshot mode constraints.  
  - Disk pipeline types: `qemuSnapshotDiskContext`, `qemuSnapshotDiskData`, bitmap propagation, blockdev transaction actions.  
  - Revert/delete helpers: `qemuSnapshotRevertExternalPrepare`, `qemuSnapshotDiscardExternal`, block-job state waiters, metadata reparent/update routines.
  - Extensive flag/state handling (`VIR_DOMAIN_SNAPSHOT_CREATE_*`, `...REVERT_*`, `...DELETE_*`; running/paused/shutoff/pmsuspended transitions).
- **Dependencies:** Very broad: monitor/QMP layer, block job layer, migration/save-image code, process control, security wrapper (`qemuSecurityMoveImageMetadata`), storage source APIs, domain snapshot/checkpoint object lists, lock manager, audit/events.
- **Integration role:** One of the highest-complexity coordination modules, connecting VM runtime state, storage chains, QMP transactions, persistent metadata, and user-facing snapshot semantics.
- **Risks:**  
  - Large branching surface with many partial-failure rollback paths (image create/unlink, block jobs, metadata rewrite).  
  - Known unsupported combinations are heavily guarded (mixed internal/external, certain external delete topologies, inactive+checkpoints, protocol/type constraints).  
  - Metadata-vs-on-disk drift is tolerated in places with warnings, which can mask latent inconsistency.
- **Study notes:**  
  - Trace flows separately: create(active external), create(active internal), revert(external vs internal), delete(external merge path).  
  - Pay attention to async job masks and monitor-entry boundaries.  
  - The transition comments in `qemuSnapshotRevert` are a good map for expected lifecycle events.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_snapshot.h`
- **Purpose:** Public snapshot API for QEMU driver plus disk-context helpers reused across snapshot operations.
- **Important symbols/configuration:**  
  - Core APIs: create/revert/delete/discard metadata and agent fs freeze/thaw wrappers.  
  - `qemuSnapshotDiskContext` API (`New`, `PrepareOne`, `Create`, cleanup autoptr macro).  
  - `qemuSnapshotGetTransientDiskDef` and `qemuSnapshotInternalRevert`.
- **Dependencies:** `virconftypes.h`, `qemu_conf.h`, `qemu_domainjob.h`.
- **Integration role:** Defines callable boundaries from other QEMU components into snapshot subsystem internals.
- **Risks:** Exposes both high-level and lower-level disk-prep interfaces; misuse could bypass expected sequencing.
- **Study notes:** Treat `.h` as map of stable entrypoints; most behavioral complexity is in `.c` helper graph.

