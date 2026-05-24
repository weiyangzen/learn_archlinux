# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_migration_paramspriv.h

Source group: `group-029632-ed4b1401634b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `qemu_hotplug.h`
- **Purpose**: Public/internal interface for QEMU live hotplug/hot-unplug operations in libvirt (devices, vCPUs, TLS objects, migration-adjacent runtime objects).
- **Important symbols**:
  - TLS object lifecycle: `qemuDomainGetTLSObjects`, `qemuDomainAddTLSObjects`, `qemuDomainDelTLSObjects`.
  - Live device ops: `qemuDomainAttachDeviceLive`, `qemuDomainDetachDeviceLive`, `qemuDomainUpdateDeviceLive`, `qemuDomainRemoveDevice`.
  - CPU hotplug control: `qemuDomainSetVcpusInternal`, `qemuDomainSetVcpuInternal`, `qemuDomainGetUnplugTimeout`.
  - Specialized resources: DBus VM state + managed PR attach/remove.
- **Dependencies/config**: Depends on `qemu_conf.h` and `qemu_domain.h`; many APIs require `virDomainAsyncJob` context for monitor/job safety.
- **Integration role**: Core contract used by migration and runtime management code (notably TLS setup in migration params).
- **Risks**: Mispaired add/remove of runtime objects (TLS, PR, DBus state) can leak state into later operations; async vs sync unplug path differences can cause timing-sensitive failures.
- **Study notes**: Read with `qemu_hotplug.c` and callers in migration code to trace object lifetime and error unwind behavior.

## `qemu_interface.c`
- **Purpose**: Implements QEMU NIC backend preparation/opening for direct interfaces, slirp helper usage, and vhost-net fd setup.
- **Important symbols/logic**:
  - `qemuInterfaceDirectConnect`: creates macvtap/macvlan with vport profile; sets `netpriv->created`; updates `net->ifname`; closes returned FDs on failure.
  - `qemuInterfacePrepareSlirp`: uses external slirp helper only if configured+present and feature-compatible with requested guest IP families; else silently falls back to builtin slirp.
  - `qemuInterfaceOpenVhostNet`: opens one or more `/dev/vhost-net` (or configured path) based on virtio queue count; validates KVM + nicdev support + virtio model.
- **Dependencies/config**:
  - Driver config (`virQEMUDriverConfig`) fields: `stateDir`, `slirpHelperName`.
  - Network backend libs: `virnetdev*`, tap/macvlan/bridge/vport.
  - Runtime checks rely on domain/net model and QEMU capability helpers.
- **Integration role**: Bridge between domain XML/network definition and host kernel/QEMU fd passing (`qemuFDPassDirectNew` list in network private data).
- **Risks**:
  - Partial vhost fd opening (warn+break) may reduce performance unpredictably.
  - Slirp helper feature mismatch silently downgrades behavior.
  - Direct connect path mutates interface name; external code must use updated `net->ifname`.
- **Study notes**: Validate audit calls and fd ownership transfer paths; inspect cleanup semantics in callers for `netpriv->vhostfds`.

## `qemu_interface.h`
- **Purpose**: Header contract for QEMU interface setup helpers.
- **Important symbols**: Declarations for `qemuInterfaceDirectConnect`, `qemuInterfaceOpenVhostNet` (`ATTRIBUTE_MOCKABLE`), `qemuInterfacePrepareSlirp`.
- **Dependencies**: `qemu_conf.h`, `qemu_domain.h`, `qemu_slirp.h`.
- **Integration role**: Used by VM startup/hotplug networking flow.
- **Risks**: Minimal in header; correctness depends on consistent call-time job/context handling in callers.
- **Study notes**: Track call graph into VM launch and hotplug codepaths.

## `qemu_interop_config.c`
- **Purpose**: Collects interop config file paths (firmware/vhost-user/etc.) from layered directories with override precedence.
- **Important symbols/logic**:
  - `qemuBuildFileList`: scans directory, keeps regular files/symlinks, hashes by basename.
  - `qemuInteropFetchConfigs(name, configs, privileged)`: merges locations in order:
    1. `QEMU_DATADIR/<name>`
    2. `SYSCONFDIR/qemu/<name>`
    3. user config `~/.config/qemu/<name>` (session/unprivileged only)
  - Later entries overwrite earlier by filename; zero-length file masks lower-priority file.
- **Dependencies/config**: `QEMU_DATADIR`, `SYSCONFDIR`, hash/file helpers (`virHash*`, `virFile*`, `virDir*`).
- **Integration role**: Produces ordered effective config list consumed by higher-level firmware/device interop loaders.
- **Risks**:
  - Basename collision intentionally overrides; surprising if two dirs contain same filename unintentionally.
  - Symlinks accepted; downstream must trust filesystem policy.
- **Study notes**: Confirm deterministic ordering from `virHashGetItems(..., true)` and how consumers interpret returned array order.

## `qemu_interop_config.h`
- **Purpose**: Public declaration of interop config fetch helper.
- **Important symbols**: `qemuInteropFetchConfigs(const char *name, char ***configs, bool privileged)`.
- **Dependencies**: `internal.h`.
- **Integration role**: Entry point for modules needing merged config discovery.
- **Risks**: Caller must free returned string vector and handle empty result (`0` with `*configs == NULL`).
- **Study notes**: Pair with consumer code to confirm memory ownership conventions.

## `qemu_migration.h`
- **Purpose**: Central migration API surface for source/destination workflow, status, cancellation, resume/postcopy paths.
- **Important symbols**:
  - Flag mask: `QEMU_MIGRATION_FLAGS` (supported libvirt migration flags).
  - Phase enum: `qemuMigrationJobPhase` + `VIR_ENUM_DECL`.
  - Major flow functions: `qemuMigrationSrcBegin/Perform/Confirm/Complete`, `qemuMigrationDstPrepare*/Run/Finish/Complete`.
  - Ancillary: stats fetch/refresh, protocol checks, dst error stash/report, postcopy failure handlers.
- **Dependencies/config**: `qemu_conf.h`, `qemu_domain.h`, `qemu_migration_params.h`, typed param validation template.
- **Integration role**: Top-level orchestrator interface tying together cookies, params, monitor operations, and job management.
- **Risks**:
  - Phase/state machine complexity across v2/v3/resume/postcopy can regress easily.
  - Requires strict async job correctness and error propagation between src/dst halves.
- **Study notes**: Map this header to implementation files by phase to understand invariants and rollback points.

## `qemu_migration_cookie.c`
- **Purpose**: Builds/parses migration cookie payload (XML) that transfers metadata between source and destination.
- **Important symbols/logic**:
  - Feature enum mapping via `VIR_ENUM_IMPL(qemuMigrationCookieFlag, ...)`.
  - Cookie content sections: graphics, lockstate, persistent XML, network/vport data, NBD disk capacities, stats, CPU, migration caps, block dirty bitmaps.
  - `qemuMigrationCookieFormat` assembles content based on feature flags; `qemuMigrationCookieParse` validates and reconstructs.
  - Mandatory feature validation: rejects unknown/unsupported required features.
  - Host safety: rejects migration to same host UUID.
  - TLS subject extraction: reads `server-cert.pem` and gets DN via GnuTLS.
- **Dependencies/config**:
  - Heavy XML/XPath parsing/formatting.
  - Integrates with lock manager, OVS port data, block layer named-node metadata, CPU migratability conversion.
- **Integration role**: Compatibility and state-transfer glue between source and destination migration logic.
- **Risks**:
  - Cookie parse errors can fail migrations late.
  - Security-sensitive data handling (cert subject, lock state); malformed input must be rejected robustly.
  - Feature-flag drift between source/destination versions can break interop.
- **Study notes**: Focus on `flags` vs `flagsMandatory`, and on block-dirty-bitmap mapping path into migration params JSON.

## `qemu_migration_cookie.h`
- **Purpose**: Data model + APIs for migration cookies.
- **Important symbols**:
  - Feature bit enums: `qemuMigrationCookieFlags` / `qemuMigrationCookieFeatures`.
  - Structs for per-section payloads (`Graphics`, `Network`, `NBD`, `Caps`, dirty bitmap disk/bitmap, full `qemuMigrationCookie`).
  - API: `New/Format/Parse/Free`, persistent def add/get, XML format (test use), bitmap matching and param conversion helpers.
- **Dependencies**: `qemu_domain.h`, `qemu_migration_params.h`, `virenum.h`.
- **Integration role**: Shared contract used by migration source/destination paths and tests.
- **Risks**: Struct fields include runtime-only markers (`skip`, `disk`, `nodename`); misuse across phases can cause stale pointer/state bugs.
- **Study notes**: Distinguish serialized config fields from runtime augmentation fields when tracing logic.

## `qemu_migration_params.c`
- **Purpose**: Converts libvirt migration flags/typed params to QEMU migration capabilities+parameters, validates combinations, applies/resets monitor state, manages TLS migration setup.
- **Important symbols/logic**:
  - Enum mappings: compression methods, capabilities, parameter names (`VIR_ENUM_IMPL`).
  - Core container: `_qemuMigrationParams` (caps bitmaps + typed values + block bitmap mapping JSON).
  - Translation tables:
    - `qemuMigrationParamsFlagMap` (API flags -> capabilities, optional/remote-optional logic).
    - `qemuMigrationParamsTPMap` (typed params -> internal param IDs + units + source/dest applicability).
    - `qemuMigrationParamInfo` (type + postcopy-resume applicability).
  - Validation:
    - Compression method compatibility (parallel vs non-parallel, duplicate checks).
    - Tuning params require corresponding feature enabled.
    - Overflow-safe unit scaling.
  - Runtime apply/reset:
    - `qemuMigrationParamsApply` sets capabilities/params in monitor.
    - `qemuMigrationParamsCheck` verifies QEMU+remote support and stores original params.
    - `qemuMigrationParamsReset` restores and clears TLS objects.
  - TLS helpers:
    - `qemuMigrationParamsEnableTLS` creates TLS/sec objects via hotplug APIs and sets `tls-creds`/`tls-hostname`.
    - `DisableTLS`/`ResetTLS` clean configuration.
- **Dependencies/config**:
  - `qemu_hotplug.h` (TLS object lifecycle), `qemu_alias.h`, monitor APIs, domain job private data.
  - Driver config values for migration TLS certdir/secret/priority/verify.
- **Integration role**: Central policy engine between libvirt API-level migration options and QEMU monitor commands.
- **Risks**:
  - Mis-synced capability negotiation can cause source/dest incompatibility.
  - TLS setup/reset leaks if cleanup not reached on all error paths.
  - Postcopy-resume path must avoid illegal capability changes.
- **Study notes**: Trace lifecycle: `FromFlags` -> `Check` -> `Apply` -> migration -> `Reset`; verify async job requirements for monitor entry.

## `qemu_migration_params.h`
- **Purpose**: Public/internal API for migration parameter management and capability probing.
- **Important symbols**:
  - Capability and parameter enums (`qemuMigrationCapability`, `qemuMigrationParam`).
  - Party enum (`SOURCE`, `DESTINATION`).
  - APIs for creation/parsing/apply/check/reset/fetch, TLS helpers, bitmap mapping, capability checks, formatting.
- **Dependencies**: `internal.h`, `virbuffer.h`, `qemu_conf.h`, `virenum.h`.
- **Integration role**: Used by migration orchestration code and state persistence paths.
- **Risks**: Caller must respect async job context and free ownership (`qemuMigrationParamsFree`).
- **Study notes**: Cross-reference with `.c` translation tables to understand what each enum entry means operationally.

## `qemu_migration_paramspriv.h`
- **Purpose**: Restricted private declarations for JSON conversion utilities.
- **Important symbols**: `qemuMigrationParamsToJSON`, `qemuMigrationParamsFromJSON`, `qemuMigrationCapsToJSON`.
- **Dependencies/guards**: Compile-time include guard requires `LIBVIRT_QEMU_MIGRATION_PARAMSPRIV_H_ALLOW`; intended only for `qemu_migration_params.c` and tests.
- **Integration role**: Prevents accidental broad API exposure while still enabling unit/integration tests.
- **Risks**: Bypassing include restriction would blur public/private boundaries.
- **Study notes**: Keep these helpers private; external modules should use stable APIs in `qemu_migration_params.h`.

