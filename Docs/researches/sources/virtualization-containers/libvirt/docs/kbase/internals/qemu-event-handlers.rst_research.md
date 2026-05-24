# Research: sources/virtualization-containers/libvirt/docs/kbase/internals/qemu-event-handlers.rst

Source group: `group-029551-0a7ceae341a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/command.rst`
- Purpose: Defines the required libvirt-safe process spawning model (`virCommand`) and explicitly forbids direct use of `fork+exec`, `system`, `popen`, `posix_spawn` in driver code.
- Important symbols/configuration: `virCommandNew*`, `virCommandAddArg*`, `virCommandAddEnv*`, `virCommandPassFD`, `virCommandSet{Input,Output,Error}{FD,Buffer}`, `virCommandRun`, `virCommandRunAsync`, `virCommandWait`, `virCommandFree`, `virCommandDaemonize`, `virCommandSetPidFile`, `virCommandClearCaps`, `virCommandSetPreExecHook`.
- Dependencies: `src/util/vircommand.h`; POSIX process/file descriptor semantics; libvirt error infrastructure.
- Integration role: Standard command lifecycle abstraction used by drivers to unify argument/env construction, I/O handling, privilege reduction, logging, sync/async execution, and cleanup.
- Risks: Deadlocks if using `virCommandRun` with pipe-style fd mappings; unexpected env inheritance if env APIs not used correctly; daemon PID confusion without pidfile; output buffer limitations (no embedded NUL semantics); forgetting `virCommandFree`.
- Study notes: Treat `virCommand` as a builder + execution state machine; choose one I/O model (FD-driven vs buffer-driven) per command and keep it consistent.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/eventloop.rst`
- Purpose: Explains libvirt’s event-driven architecture and why message processing is offloaded from event loop to worker threads.
- Important symbols/configuration: `virEventAdd/Update/RemoveHandle`, `virEventAdd/Update/RemoveTimeout`, `poll(2)`.
- Dependencies: Socket-based communication, libvirt event APIs, worker thread pool.
- Integration role: Event loop handles readiness and packet intake; workers perform heavier RPC/API execution so daemon remains responsive.
- Risks: Blocking work in event loop stalls responsiveness; worker starvation pushes messages into queue and increases latency.
- Study notes: Split responsibilities clearly: event thread for minimal I/O dispatch, workers for actual request processing.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/incremental-backup.rst`
- Purpose: Documents checkpoint-to-bitmap semantics for qemu incremental backups and how bitmap chains must be maintained across snapshot/commit operations.
- Important symbols/configuration: `virDomainBackupBegin`, `block-dirty-bitmap`, bitmap flags `auto` (recording) and `in-use` (inconsistent), `qemuBlockBitmapChainIsValid`, `qemu-img info`, `qemu-img bitmap --add/--remove/--merge`.
- Dependencies: QEMU bitmap support (notably persisted in QCOW2), backing chain topology, block jobs (`block commit/pull/copy`).
- Integration role: Defines practical compatibility contract for external/offline snapshot tooling so future incremental backups remain valid.
- Risks: Invalid bitmap chain (gaps, non-recording, inconsistent) breaks incremental eligibility; out-of-band bitmap edits can silently desync semantics.
- Study notes: Preserve contiguous top-down bitmap chains and propagate valid recording bitmaps during overlay creation/commit merges.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/locking.rst`
- Purpose: Describes lock manager design for exclusive disk/resource access across QEMU instances and hosts.
- Important symbols/configuration: Plugin symbol `virLockDriverImpl`, callbacks in `virLockDriver`, config `lockManager="sanlock"` in `/etc/libvirt/qemu.conf`, APIs `virLockManagerNew/AddResource/Acquire/Release/Inquire`.
- Dependencies: Loadable lock-manager plugins in `/usr/{lib,lib64}/libvirt/lock_manager/$NAME.so`; qemu driver integration.
- Integration role: Enforces runtime resource locking, supports migration lock handover via transferable lock state strings.
- Risks: Default no-op lock manager preserves backward compatibility but weakens protection; incorrect state handover can allow conflicting lock ownership.
- Study notes: Understand object/resource model and migration-time acquire/release/inquire sequence before touching lock flow.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/meson.build`
- Purpose: Build manifest and generation pipeline for internals knowledge-base HTML pages from `.rst` sources.
- Important symbols/configuration: `docs_kbase_internals_files`, `docs_rst2html5_gen.process`, `custom_target`, `xsltproc` params (`pagesrc`, `builddir`, `timestamp`, `link_href_base`, `asset_href_base`, `edit_href_base`), install paths.
- Dependencies: Meson build system, XSLT toolchain (`xsltproc_prog`, `site_xsl`, `page_xsl`), docs timestamp config.
- Integration role: Central registry for which internals docs are transformed and installed under `docs_html_dir/kbase/internals`.
- Risks: Manifest drift or unsynced XSLT block (`keep ... in sync with docs/meson.build`) can break docs generation consistency.
- Study notes: Add/remove internals docs via `docs_kbase_internals_files` and keep shared XSLT logic synchronized.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/migration.rst`
- Purpose: Code-level walkthrough of libvirt migration workflow, especially protocol v3 and virsh entry paths.
- Important symbols/configuration: Protocol phases Begin/Prepare/Perform/Finish/Confirm; APIs `virDomainMigrate3`, `virDomainMigrateToURI3`, `virDomainMigrateVersion3Full`, driver hooks `domainMigrate*3*`; flags like `VIR_MIGRATE_PEER2PEER`, `VIR_MIGRATE_OFFLINE`, `VIR_MIGRATE_CHANGE_PROTECTION`.
- Dependencies: Source/destination libvirtd, remote RPC path, migration cookie handling, driver feature `VIR_DRV_FEATURE_MIGRATION_PARAMS`.
- Integration role: Connects CLI (`virsh migrate`) to protocol selection and hypervisor-driver implementations (QEMU examples included).
- Risks: Many failure points across hosts/phases; wrong flag path can route to wrong API family; version fallback complexity.
- Study notes: Trace regular migration through `virDomainMigrateVersion3Full()` and map each phase to corresponding driver callback.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/overview.rst`
- Purpose: High-level end-to-end call flow from `virsh` through client library, remote driver, daemon, and back.
- Important symbols/configuration: `virConnectOpenAuth`, `virInitialize`, `remoteOpen`/`doRemoteOpen`, `virNetClient*` call chain, daemon-side `virNetDaemonNew`, `virNetServerNew`, `remoteProcs[]`, `remoteDispatchOpen`.
- Dependencies: Driver registration order (`virDriverTab[]`, `virStateDriverTab[]`), RPC procedure mapping, transport choices (`tls`, `unix`, `ssh`, `libssh2`, `ext`, `tcp`).
- Integration role: Architectural map of client/server layers and open/connect path.
- Risks: Document explicitly warns it may be outdated; treat as orientation, not authoritative for current call graph details.
- Study notes: Use to build mental model first, then verify exact code paths in current sources.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/qemu-event-handlers.rst`
- Purpose: Pattern for translating QEMU monitor events into worker-thread handlers, avoiding blocking in monitor event thread.
- Important symbols/configuration: `qemuMonitorJSONIOProcessEvent`, `eventHandlers` (must remain alphabetically sorted for `bsearch`), `qemuMonitorEmit*`, `monitorCallbacks`, `qemuProcessHandle*`, `qemuProcessEventHandler`, `QEMU_PROCESS_EVENT_*`.
- Dependencies: QEMU JSON monitor stack, qemu process event queue, worker threads, domain lifecycle/refcount handling.
- Integration role: Template for adding new QEMU event handling safely with thread-context separation.
- Risks: Blocking or monitor re-entry in event thread; missing table sort order breaks event lookup; insufficient domain ref/active checks can race with domain teardown.
- Study notes: Keep event-thread phase minimal (parse + enqueue), do monitor/system calls only in worker handler.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/qemu-migration.rst`
- Purpose: Summarizes migration protocol phase sequences and QEMU migration job-locking lifecycle rules.
- Important symbols/configuration: Phase APIs for protocol v2/v3; job helpers `qemuMigrationJobStart/Continue/StartPhase/SetPhase/Finish`; job types `VIR_JOB_MIGRATION_{IN,OUT}` and `QEMU_MIGRATION_PHASE_*`.
- Dependencies: QEMU driver job/phase infrastructure and locking model from qemu threading rules.
- Integration role: Defines how migration state is kept consistent across multi-API workflows on source and destination.
- Risks: Incorrect helper sequencing can drop/finish jobs too early or allow concurrent conflicting operations.
- Study notes: First phase starts and continues job, middle phases continue, final phase finishes; phase transitions are explicit via `qemuMigrationJobSetPhase`.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/qemu-threads.rst`
- Purpose: Canonical thread-safety rules for QEMU driver object locks, job conditions, monitor access, and async/agent interaction.
- Important symbols/configuration: Locks on `virQEMUDriver`, `virDomainObj`, `qemuMonitor`; job APIs `virDomainObjBegin/EndJob`, `Begin/EndAsyncJob`, `Begin/EndAgentJob`; monitor enter/exit helpers; remote enter/exit helpers.
- Dependencies: Condition variables and job compatibility rules; monitor and agent socket separation.
- Integration role: Governs safe patterns used throughout qemu driver for state mutation, monitor commands, long-running jobs, and migration coordination.
- Risks: Lock order violations and sleeping with `virDomainObj` lock held can deadlock; holding agent+normal jobs together risks DoS; async monitor entry must revalidate VM liveness.
- Study notes: Follow provided design patterns verbatim when adding or refactoring operations touching domain state and monitor/agent calls.

## FILE: `sources/virtualization-containers/libvirt/docs/kbase/internals/rpc.rst`
- Purpose: Deep overview of libvirt RPC wire protocol, security expectations, and client/server dispatch architecture.
- Important symbols/configuration: Packet framing (length prefix), 6-field header (`program`, `version`, `procedure`, `type`, `serial`, `status`), payload variants (including fd-passing), stream semantics, “buck passing” client I/O model, core `virNet*` objects.
- Dependencies: XDR (`RFC 4506`), transport/security layers (TLS/SASL/SSH/UNIX/TCP), libvirt event loop, worker pool.
- Integration role: Foundation for remote libvirt APIs, asynchronous events, and stream transport between client library and daemon.
- Risks: DoS if size limits/validation order are wrong; semantic validation must stay in API layer, not generic RPC parser; fd-passing framing details are easy to mishandle.
- Study notes: Separate concerns: event thread does socket I/O/framing/routing, workers do payload decode + API execution + reply encode.

