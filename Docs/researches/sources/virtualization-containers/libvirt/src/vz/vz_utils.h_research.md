# Research: sources/virtualization-containers/libvirt/src/vz/vz_utils.h

Source group: `group-029670-a8042a07b374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/vz/vz_utils.c`

**Purpose**
- Utility layer for the libvirt Virtuozzo/Parallels (`vz`) driver: command execution, version/capability initialization, domain object helpers, config validation (disk/controller/graphics), and per-domain job synchronization/timing.

**Important symbols/configuration**
- `PRLSRVCTL` (`"prlsrvctl"`): external CLI used to detect host version.
- Capability tables:
  - `vz6DiskBuses` / `vz7DiskBuses`
  - `vz6ControllerTypes` / `vz7ControllerTypes`
- `vzInitCaps(...)`: maps Virtuozzo version to allowed disk/controller model behavior.
- `vzInitVersion(...)`: parses `prlsrvctl --help` for `prlsrvctl version X.Y` and stores `driver->vzVersion`.
- Disk validation pipeline:
  - `vzCheckDiskUnsupportedParams(...)`
  - `vzCheckDiskAddressDriveUnsupportedParams(...)`
  - `vzCheckUnsupportedDisk(...)` (including expected format selection via `IS_CT(def)` and `vzCaps`)
- Controller/graphics validation:
  - `vzCheckUnsupportedControllers(...)`
  - `vzCheckUnsupportedGraphics(...)`
- Domain-private object lifecycle/job state:
  - `vzDomObjAlloc`, `vzDomObjFree`
  - `vzDomainObjBeginJob`, `vzDomainObjEndJob`, `vzDomainJobUpdateTime`
- Job wait constant: `VZ_JOB_WAIT_TIME` = 30s.

**Dependencies**
- Libvirt internals: domain object list/locking, disk/controller/graphics definitions, storage formats, error/reporting/logging, time/condvar primitives.
- Parallels SDK handles (`PRL_HANDLE`, `PrlHandle_Free`, `PRL_CLUSTERED_DEVICE_SUBTYPE`).
- External command execution via `virCommand*`.

**Integration role**
- Gatekeeper for what domain XML/features the `vz` driver accepts before hitting backend APIs.
- Normalizes host-version-dependent behavior into `driver->vzCaps` used by higher driver paths.
- Provides per-domain job mutual exclusion semantics expected by long-running domain operations.

**Risks / edge cases**
- Version parsing depends on `prlsrvctl --help` text format; fragile if upstream output changes.
- `vzParseError()` reports with `VIR_FROM_TEST` (from header macro), which may misclassify error source.
- Strict validation rejects many libvirt disk/graphics options; compatibility surprises likely for generic XML.
- Job lock wait uses fixed 30s timeout; long operations with stale `active` state can fail with timeout.
- `virTimeMillisNow` discontinuity handling resets `started` in `vzDomainJobUpdateTime`, potentially losing elapsed tracking.

**Study notes**
- Track where `driver->vzCaps` is consumed to understand full feature matrix.
- Compare accepted disk/controller models across VZ6 vs VZ7 paths.
- Review callers to ensure every `vzDomainObjBeginJob` is paired with `vzDomainObjEndJob`.
- Check whether `vzInitVersion` has fallback paths elsewhere if `prlsrvctl` output changes.

---

## `sources/virtualization-containers/libvirt/src/vz/vz_utils.h`

**Purpose**
- Public/internal interface and core structs for `vz_utils.c`, plus shared constants/macros for Virtuozzo driver behavior.

**Important symbols/configuration**
- Macros:
  - `vzParseError()` standardized parse failure report text.
  - `IS_CT(def)` identifies container domains via `os.type == VIR_DOMAIN_OSTYPE_EXE`.
  - `PARALLELS_DOMAIN_ROUTED_NETWORK_NAME` = `"host-routed"`.
  - `VIRTUOZZO_VER_7` = `7000000` (version threshold used by `vzInitCaps` logic).
  - `PARALLELS_BLOCK_STATS_FOREACH(OP)` maps block stat fields to libvirt names.
- Key structs:
  - `_vzCapabilities`: per-version supported formats/buses/controllers.
  - `_vzDriver`: driver-global state (`domains`, `server`, `caps`, `vzVersion`, `vzCaps`, etc.).
  - `_vzConn`: connection wrapper linking to shared driver.
  - `_vzDomainJobObj`: job synchronization/progress state.
  - `vzDomObj`: per-domain private object (`sdkdom`, `stats`, `job`).
- API declarations for version init, feature checks, SCSI model mapping, graphics checks, and job lifecycle.

**Dependencies**
- Parallels SDK header `<Parallels.h>`.
- Libvirt driver core headers (`driver.h`, `domain_conf.h`, object/snapshot/event/thread types).

**Integration role**
- Defines the contract between `vz` driver modules: common state layout and validation/job utility entry points.
- Central place for version threshold and capability model consumed across domain lifecycle operations.

**Risks / edge cases**
- Macro-level error source in `vzParseError()` uses `VIR_FROM_TEST`; may be inconsistent with driver error domain.
- `IS_CT(def)` relies solely on `os.type`; correctness depends on consistent domain definition normalization.
- Capability pointers (`diskBuses`, `controllerTypes`) assume static arrays with `*_LAST` sentinels; misuse can cause iteration issues.

**Study notes**
- Follow all users of `_vzDriver.vzCaps` and `PARALLELS_BLOCK_STATS_FOREACH` to map end-to-end behavior.
- Verify ownership/locking expectations around `_vzDriver.domains` and per-domain `vzDomObj.job` in callers.


