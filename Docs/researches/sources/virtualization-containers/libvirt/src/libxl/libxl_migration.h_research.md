# Research: sources/virtualization-containers/libvirt/src/libxl/libxl_migration.h

Source group: `group-029611-b921fd7100ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/libxl/libxl_driver.c`

**Purpose**
- Main libvirt Xen/libxenlight hypervisor driver implementation.
- Owns driver lifecycle (init/reload/cleanup), connection entrypoints, domain CRUD, runtime controls (power/memory/vCPU/devices), stats, events, migration wrappers, and registration tables.

**Important symbols/configuration**
- Global singleton: `static libxlDriverPrivate *libxl_driver`.
- Load gating: `libxlDriverShouldLoad()` checks privileged mode and Xen dom0 signals (`/proc/xen/capabilities`, `/dev/xen/xenstored`).
- Event bridge: `libxl_osevent_callbacks`, `libxl_child_hooks`, `ev_hooks` map libxl async/child events into libvirt event loop.
- Domain-0 guard: `LIBXL_CHECK_DOM0_GOTO` blocks unsupported actions on dom0.
- Migration feature flags delegated via `LIBXL_MIGRATION_FLAGS`/migration helpers.
- Driver vtables: `libxlHypervisorDriver`, `libxlConnectDriver`, `libxlStateDriver`; exported via `libxlRegister()`.

**Dependencies**
- Heavy coupling to libvirt core subsystems: domain object/job/state APIs, ACL checks (`*EnsureACL`), XML parse/format, event queue, locks, hostdev manager, port allocators, virNet/virFile/virURI/typed params.
- Xen/libxl APIs through wrappers and direct calls: domain info/control, suspend/resume, device hotplug, scheduler, NUMA, migration.
- Xenstore/sysfs for some stats (`xs_*`, `/sys/bus/xen-backend/...`).
- Related local modules: `libxl_domain.*`, `libxl_conf.*`, `libxl_capabilities.*`, `libxl_migration.*`, `libxl_api_wrapper.h`.

**Integration role**
- Acts as the concrete Xen backend under libvirt’s generic driver interfaces.
- Converts libvirt API calls into libxl actions while maintaining libvirt’s persistent/live domain model consistency.
- Central coordinator for:
  - reconnection after daemon restart (`libxlReconnectDomain*`),
  - state persistence (`stateDir`, `configDir`, managed-save files),
  - async lifecycle event delivery (`virObjectEventStateQueue`).

**Risks**
- High concurrency/ordering sensitivity: many paths mix domain locks, jobs, and temporary unlocks around blocking libxl calls.
- Partial-failure windows in hotplug/migration/save flows can leave state split across libxl, lock manager, and persistent XML.
- Domain-0 special-case handling is scattered; missing checks in new code paths would be dangerous.
- Stats backends are narrow (`phy`/raw VBD assumptions); unsupported formats/drivers fail hard.
- Large monolithic file increases regression risk when touching shared helpers.

**Study notes**
- Read in this order: lifecycle (`libxlStateInitialize/Cleanup`) → connect open/close → core domain state ops → live/config device modify triad (`Attach/Detach/Update*Flags`) → migration entrypoints.
- Track the recurring pattern: ACL check → `virDomainObjBeginJob` → active/persistent checks → libxl call → update `vm->def`/state → save XML/state → queue event.
- Pay attention to the “live vs config” helper paths (`virDomainLiveConfigHelperMethod`, `virDomainObjUpdateModificationImpact`), as many API semantics hinge on these.

---

## `sources/virtualization-containers/libvirt/src/libxl/libxl_driver.h`

**Purpose**
- Minimal public header exposing libxl driver registration into libvirt driver registry.

**Important symbols/configuration**
- `int libxlRegister(void);`

**Dependencies**
- None beyond C include plumbing; implementation in `libxl_driver.c`.

**Integration role**
- Entrypoint called by libvirt driver-loading path to register connect/state drivers.

**Risks**
- Very low; risk is mostly ABI/signature drift if implementation changes.

**Study notes**
- Treat as boundary marker: all actual behavior is in `libxl_driver.c`.

---

## `sources/virtualization-containers/libvirt/src/libxl/libxl_logger.c`

**Purpose**
- Custom `xentoollog` backend that routes libxl logs into libvirt-managed files, including per-domain log fanout.

**Important symbols/configuration**
- Logger struct: `xentoollog_logger_libvirt` with `minLevel`, `logDir`, domain-file hash map, lock, default file.
- Core callback: `libvirt_vmessage()`:
  - filters by level,
  - parses “`: Domain <id>:`” pattern,
  - redirects to per-domain file if mapped,
  - writes timestamp/context/message/errno text.
- Lifecycle:
  - `libxlLoggerNew()` creates logger + `libxl-driver.log`.
  - `libxlLoggerOpenFile()` opens `<logDir>/<domain>.log`, maps `domid -> FILE*`.
  - `libxlLoggerCloseFile()` unmaps/auto-closes via hash free callback.
  - `libxlLoggerFree()` tears down file handles/map/mutex/logger.

**Dependencies**
- Xen `xentoollog` API and libvirt utility primitives (`virhash`, `virmutex`, `virtime`, alloc/file helpers).

**Integration role**
- Used by driver runtime to attach domain-specific log streams (notably on reconnect/start) while preserving a default shared log.

**Risks**
- Domain ID extraction relies on message format heuristics; format changes could silently bypass per-domain routing.
- File-handle lifecycle depends on correct map operations; missed close/remove may leak descriptors.
- Concurrent logging correctness depends on `tableLock` discipline around hash accesses.

**Study notes**
- Verify where `libxlLoggerOpenFile/CloseFile` are called from domain lifecycle to understand log ownership boundaries.
- If extending, avoid heavy parsing in hot log path; keep lock scope minimal.

---

## `sources/virtualization-containers/libvirt/src/libxl/libxl_logger.h`

**Purpose**
- Public interface for the libxl logger wrapper type and management functions.

**Important symbols/configuration**
- Opaque type alias: `typedef struct xentoollog_logger_libvirt libxlLogger;`
- API:
  - `libxlLoggerNew`
  - `libxlLoggerFree`
  - `libxlLoggerOpenFile`
  - `libxlLoggerCloseFile`

**Dependencies**
- `util/virlog.h` for `virLogPriority`.

**Integration role**
- Shared contract used by config/driver modules that initialize and control logging.

**Risks**
- API is small; main risk is mismatch between opaque-type expectations and concrete struct layout in `.c`.

**Study notes**
- Keep this header stable; consumers should not depend on internals.

---

## `sources/virtualization-containers/libvirt/src/libxl/libxl_migration.c`

**Purpose**
- Implements Xen/libxl migration control flow for libvirt migration v3 parameterized APIs, including direct, tunnelled, and peer-to-peer variants.

**Important symbols/configuration**
- Cookie model: `libxlMigrationCookie` carries source host, stream version, guest identity.
- Cookie serialization/parsing:
  - `libxlMigrationBakeCookie()` emits XML cookie.
  - `libxlMigrationEatCookie()` parses/validates; supports legacy no-cookie stream version fallback.
- Destination receive context object: `libxlMigrationDstArgs` (`virObject`-based) bundles connection, vm, receive FD, sockets, flags, cookie.
- Core phase functions:
  - Source begin: `libxlDomainMigrationSrcBegin()`
  - Destination prepare: `libxlDomainMigrationDstPrepare()` / `...PrepareTunnel3()`
  - Source perform: `libxlDomainMigrationSrcPerform()` / `...PerformP2P()`
  - Destination finish: `libxlDomainMigrationDstFinish()`
  - Source confirm: `libxlDomainMigrationSrcConfirm()`
- Policy check: `libxlDomainMigrationIsAllowed()` currently blocks domains with hostdevs.

**Dependencies**
- libvirt RPC/network/thread infra (`virNetSocket`, `virThread`, `virFDStream`, URI parsing, typed params, hooks).
- libxl suspend/restore primitives for migration data transfer.
- Domain lock manager for pause/resume lock-state handling across migration.

**Integration role**
- Backend implementation used by driver migration entrypoints in `libxl_driver.c`.
- Bridges libvirt multi-phase migration protocol and libxl save/restore transport.
- Ensures destination startup paused, then unpauses at finish unless `VIR_MIGRATE_PAUSED`.

**Risks**
- Multi-phase job semantics are fragile: begin/prepare/perform/finish/confirm must end jobs exactly once on all error paths.
- Threaded receive/tunnel paths plus socket callback cleanup are complex; leaks or races are possible.
- Cookie/version compatibility failures are hard-stop points; stream-version mismatch blocks migration.
- Hook-filtered XML can alter domain definitions; tainting is tracked but semantic validation is intentionally limited.
- Lock-state pause/resume on source must remain consistent to avoid stale leases after failures.

**Study notes**
- Map each migration mode separately:
  - non-P2P direct TCP,
  - P2P non-tunnel,
  - P2P tunnel (pipe + stream + thread).
- Trace cancellation behavior (`cancelled` flag) across finish/confirm to understand rollback vs finalize paths.
- Cross-check how `priv->migrationPort` and receive thread pointers are released in both success and failure paths.

---

## `sources/virtualization-containers/libvirt/src/libxl/libxl_migration.h`

**Purpose**
- Declares migration feature flags, supported migration parameter schema, and public migration helper APIs used by the libxl driver.

**Important symbols/configuration**
- `LIBXL_MIGRATION_FLAGS`: supported libvirt migration bits (`LIVE`, `PEER2PEER`, `TUNNELLED`, `PERSIST_DEST`, `UNDEFINE_SOURCE`, `PAUSED`, `CHANGE_PROTECTION`).
- `LIBXL_MIGRATION_PARAMETERS`: accepted typed params (`URI`, `DEST_NAME`, `DEST_XML`).
- Prototypes for all source/destination phase helpers and P2P/direct perform functions.

**Dependencies**
- Includes `libxl_conf.h` for driver-private types and libvirt integration types.

**Integration role**
- Contract between `libxl_driver.c` API entrypoints and `libxl_migration.c` implementation.

**Risks**
- Flag/parameter definitions must stay synchronized with implementation validation logic and libvirt API expectations.

**Study notes**
- Use this header as the migration capability boundary; changes here imply client-visible behavior shifts.

