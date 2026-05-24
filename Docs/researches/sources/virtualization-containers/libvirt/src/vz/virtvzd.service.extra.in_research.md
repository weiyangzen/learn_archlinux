# Research: sources/virtualization-containers/libvirt/src/vz/virtvzd.service.extra.in

Source group: `group-029669-086d745f8fa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/vz/meson.build`
- **Purpose**: Build wiring for the Virtuozzo/Parallels (`vz`) libvirt driver and daemon packaging bits.
- **Important symbols/config**:
  - `vz_driver_sources` (`vz_driver.c`, `vz_utils.c`, `vz_sdk.c`).
  - `if conf.has('WITH_VZ')`: feature gate for compiling and installing VZ support.
  - `virt_driver_vz_impl` static library with deps: `access_dep`, `libnl_dep`, `parallels_sdk_dep`, `src_dep`.
  - Module/daemon registration via `virt_modules`, `virt_daemons`, `virt_daemon_confs`, `virt_daemon_units`, `openrc_init_files`.
- **Dependencies**: Meson build framework, libvirt core build vars, Parallels SDK dependency.
- **Integration role**: Connects source files to libvirt driver/module system and emits systemd/OpenRC artifacts for `virtvzd`.
- **Risks**: If `WITH_VZ` is off, all runtime/service artifacts disappear; packaging must match this gate.
- **Study notes**: This file is the top-level switch for whether VZ support exists at all in a build.

## FILE: `sources/virtualization-containers/libvirt/src/vz/virtvzd.init.in`
- **Purpose**: OpenRC service script template for `virtvzd`.
- **Important symbols/config**:
  - `command="@sbindir@/virtvzd"`, `command_args="-d ${VIRTVZD_OPTS}"`.
  - `pidfile="@runstatedir@/virtvzd.pid"`.
  - `depend()` includes `ceph`, `dbus`, `iscsid`, `virtlockd`; orders after `nfs`, `nfsmount`.
  - `reload()` sends `SIGHUP`.
- **Dependencies**: OpenRC runtime + generated path substitutions.
- **Integration role**: Non-systemd service management path.
- **Risks**:
  - Variable inconsistency: defines `VIRTVZD_TIMEOUT` but `retry` uses `VIRTVZD_TERMTIMEOUT`.
  - `VIRTVZD_OPTS` self-referential default is odd and easy to misread.
- **Study notes**: Compare with other libvirt OpenRC scripts for timeout/env var naming consistency.

## FILE: `sources/virtualization-containers/libvirt/src/vz/virtvzd.service.extra.in`
- **Purpose**: Systemd unit fragment merged into a base template.
- **Important symbols/config**: `[Unit] After=remote-fs.target`.
- **Dependencies**: libvirt’s unit merge template flow.
- **Integration role**: Ensures daemon starts after remote filesystems are available.
- **Risks**: Only ordering is defined here; all core service behavior is inherited from the base template.
- **Study notes**: Check generated final unit to understand full dependency chain.

## FILE: `sources/virtualization-containers/libvirt/src/vz/virtvzd.socket.extra.in`
- **Purpose**: Placeholder socket unit fragment.
- **Important symbols/config**: No additional directives.
- **Dependencies**: Base socket template.
- **Integration role**: Exists to participate in merge pipeline even with no overrides.
- **Risks**: Easy to assume custom socket settings exist when they do not.
- **Study notes**: Behavior comes entirely from shared libvirt socket template.

## FILE: `sources/virtualization-containers/libvirt/src/vz/vz_driver.c`
- **Purpose**: Main libvirt hypervisor/state driver for `vz:///system` and legacy `parallels:///system`.
- **Important symbols/config**:
  - Global driver lifecycle: `vz_driver_privileged`, `vz_driver_lock_fd`, `vz_driver_lock`, `vz_driver`, `vz_conn_list`.
  - Capability build: `vzBuildCapabilities()`, supported OS types (`HVM`, `EXE`), virt types (`VZ`, `PARALLELS`), migration transport `vzmigr`.
  - Domain XML/parser hooks: `vzDomainDefParserConfig`, post-parse defaults for NIC/video/input devices.
  - Full `virHypervisorDriver` table (`vzHypervisorDriver`) wiring domain lifecycle, stats, snapshots, migration, job control.
  - State driver init/cleanup (`vzStateInitialize`, `vzStateCleanup`) + PID file lock in `RUNSTATEDIR/libvirt/vz`.
  - Registration entrypoint: `vzRegister()`.
- **Dependencies**:
  - libvirt core subsystems (ACL, domain object list, stats, snapshots, migration APIs, event framework).
  - `vz_sdk.c` for all Parallels SDK actions (`prlsdk*` calls).
  - `vz_utils.c` helpers (jobs, compatibility checks, defaults).
- **Integration role**: API-facing control plane layer; validates ACL/flags, manages domain objects/jobs, translates libvirt operations into `prlsdk` backend calls.
- **Risks**:
  - Migration cookie bitmask issue: `VZ_MIGRATION_COOKIE_DOMAIN_UUID` and `VZ_MIGRATION_COOKIE_DOMAIN_NAME` share `(1 << 1)`, so flag distinction is broken.
  - Strong reliance on cached domain objects + async SDK events; stale state races are possible if refresh paths fail.
  - Many operations require both config/live flags on active domains (`vzCheckConfigUpdateFlags`), which may surprise callers.
- **Study notes**:
  - Common operation pattern: ACL check -> `vzDomainObjBeginJob` -> existence check -> `prlsdk*` action -> `prlsdkUpdateDomain`.
  - Migration flow is split across Begin/Prepare/Perform/Finish with optional P2P orchestration and cookie handoff.

## FILE: `sources/virtualization-containers/libvirt/src/vz/vz_driver.h`
- **Purpose**: Public driver registration declaration.
- **Important symbols/config**: `int vzRegister(void);`
- **Dependencies**: Included by libvirt driver registration path.
- **Integration role**: Minimal header exposing the VZ driver entrypoint.
- **Risks**: None significant; intentionally tiny surface.
- **Study notes**: All operational interfaces are internalized in `.c` + `vz_sdk.h`.

## FILE: `sources/virtualization-containers/libvirt/src/vz/vz_sdk.c`
- **Purpose**: Backend adapter between libvirt domain model and Parallels SDK handles/jobs/events.
- **Important symbols/config**:
  - SDK lifecycle: `prlsdkInit/Deinit`, `prlsdkConnect/Disconnect`.
  - Domain load/refresh: `prlsdkLoadDomain`, `prlsdkLoadDomains`, `prlsdkUpdateDomain`.
  - Config application: `prlsdkDoApplyConfig`, `prlsdkApplyConfig`, extensive unsupported-parameter validators.
  - Device mapping/config: disk/net/serial/graphics/filesystem conversion and mutation helpers.
  - Runtime ops: start/stop/pause/resume/suspend/reset/restart, resize, CPU/memory setters.
  - Event ingestion: `prlsdkEventsHandler` dispatching state/config/add/remove/perf/migration-progress.
  - Snapshot conversion and tree parsing: `prlsdkLoadSnapshots`, `prlsdkParseSnapshotTree`.
  - Migration execution: `prlsdkMigrate`.
- **Dependencies**:
  - `Parallels.h` SDK API.
  - libvirt internals: domain/storage/network structs, virURI, virSocketAddr, snapshot/stat frameworks.
  - Shared VZ structs from `vz_utils.h`.
- **Integration role**: Low-level execution layer called by `vz_driver.c`; owns translation, SDK job waiting, and error normalization.
- **Risks**:
  - Very large function surface with many begin-edit/commit paths; partial failures can be hard to reason about.
  - Parsing/validation brittleness (snapshot XML/date parsing, URI assumptions, strict config checks).
  - Error-path quality varies; some helper patterns can mask subtle issues if SDK return handling is inconsistent.
- **Study notes**:
  - Read in slices: lifecycle, load/convert, apply-config, event handling, stats, snapshots, migration.
  - Pay attention to unit conversions (MiB/KiB/bytes) and default behaviors for CT vs VM.

## FILE: `sources/virtualization-containers/libvirt/src/vz/vz_sdk.h`
- **Purpose**: Internal SDK bridge API contract used by `vz_driver.c`.
- **Important symbols/config**: Prototypes for connection, domain ops, device ops, stats, snapshots, migration, job cancel, image resize.
- **Dependencies**: `Parallels.h`, `vz_utils.h`.
- **Integration role**: Defines the backend callable surface separating libvirt driver logic from SDK implementation.
- **Risks**:
  - Minor prototype hygiene issues (typo-like parameter names and unusual `const char unsigned *session_uuid` spelling) can reduce readability.
- **Study notes**: Use this header as the map of which backend operations the driver expects; actual policy/validation lives mostly in `vz_driver.c` and `vz_sdk.c`.

