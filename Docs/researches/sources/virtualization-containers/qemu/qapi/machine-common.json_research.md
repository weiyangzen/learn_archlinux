# Research: sources/virtualization-containers/qemu/qapi/machine-common.json

Source group: `group-036565-3473aac09f91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/qapi/char.json`
- **Purpose:** Defines QMP schema for character devices: discovery, lifecycle (`chardev-add/change/remove`), I/O helpers (`ringbuf-read/write`), and events (`VSERPORT_CHANGE`).
- **Important symbols/config:** `ChardevBackendKind`, `ChardevBackend` union + per-backend structs (`ChardevSocket`, `ChardevVC`, `ChardevRingbuf`, etc.), `DataFormat`, `ChardevVCEncoding`.
- **Dependencies/integration:** Includes `sockets.json`; heavily gated by build flags (`CONFIG_SPICE`, `CONFIG_DBUS_DISPLAY`, `CONFIG_WIN32`, etc.); consumed by monitor/control paths and frontend devices bound via `chardev=`.
- **Risks/study notes:** Many backend-specific defaults/legacy behaviors (`wait` deprecated semantics, `memory` alias deprecated); UTF-8 mode in `ringbuf-read` is explicitly lossy/bug-prone for invalid data; runtime authz defaults can deny access if not set.

## `sources/virtualization-containers/qemu/qapi/common.json`
- **Purpose:** Shared primitive enums/alternates/utility structs reused across QAPI modules.
- **Important symbols/config:** `OnOffAuto`, `HostMemPolicy`, `PCIELinkSpeed/Width`, `StrOrNull`, `HumanReadableText`, `EndianMode`.
- **Dependencies/integration:** Acts as foundational type library for machine, migration, and other modules.
- **Risks/study notes:** Changes here ripple widely; `StrOrNull` is used where “missing optional” and explicit null must be distinguished.

## `sources/virtualization-containers/qemu/qapi/compat.json`
- **Purpose:** Defines management-interface compatibility policy knobs for deprecated/unstable QMP syntax.
- **Important symbols/config:** `CompatPolicyInput`, `CompatPolicyOutput`, `CompatPolicy`.
- **Dependencies/integration:** Used by monitor/QMP handling of deprecated/unstable features.
- **Risks/study notes:** Documented limitation: deprecated-output hide policy is not fully implemented for enum values.

## `sources/virtualization-containers/qemu/qapi/control.json`
- **Purpose:** Core QMP session control and server self-description APIs.
- **Important symbols/config:** `qmp_capabilities`, `QMPCapability` (`oob`), `query-version`, `query-commands`, `quit`, `MonitorOptions`.
- **Dependencies/integration:** Defines initial handshake contract; multiple commands are `allow-preconfig`.
- **Risks/study notes:** `qmp_capabilities` is valid only at initial connection stage; capability enablement is explicit (default off).

## `sources/virtualization-containers/qemu/qapi/crypto.json`
- **Purpose:** Cryptography type system for block encryption, secrets, TLS credentials, and asymmetric crypto options.
- **Important symbols/config:** Hash/cipher enums, `QCryptoBlock*` unions/structs (open/create/info/amend), secret property structs, TLS creds structs, `QCryptoAkCipherOptions`.
- **Dependencies/integration:** Referenced by block-layer encryption flows and object model properties (`tls-creds-*`, secret objects); build-gated pieces like `CONFIG_SECRET_KEYRING`.
- **Risks/study notes:** Legacy algorithms are still present for compatibility (e.g., MD5/SHA1, QCOW encryption); many optional fields have operational security impact (peer verification, key handling).

## `sources/virtualization-containers/qemu/qapi/cryptodev.json`
- **Purpose:** QMP schema for crypto device inventory reporting.
- **Important symbols/config:** `QCryptodevBackendType`, service/algo type enums, `QCryptodevInfo`, `query-cryptodev`.
- **Dependencies/integration:** System-emulation side module (enabled via build logic in `meson.build` for `have_system`).
- **Risks/study notes:** Read-only introspection API; practical behavior depends on backend capabilities and configured devices.

## `sources/virtualization-containers/qemu/qapi/cxl.json`
- **Purpose:** CXL management/testing schema, especially event/error/poison injection and dynamic capacity operations.
- **Important symbols/config:** Event structs (`CXLGeneralMediaEvent`, `CXLDRAMEvent`, `CXLMemModuleEvent`), error enums, dynamic capacity structs/policies, `cxl-add/release-dynamic-capacity`.
- **Dependencies/integration:** Targets CXL Type-3 QOM paths; maps closely to CXL spec tables/fields; includes unstable feature tags for evolving commands.
- **Risks/study notes:** Many fields are low-level bit/encoding sensitive; dynamic capacity commands explicitly require out-of-band guest/OS confirmation for full success semantics.

## `sources/virtualization-containers/qemu/qapi/dump.json`
- **Purpose:** Guest memory dump control, status, capability query, and completion eventing.
- **Important symbols/config:** `dump-guest-memory`, `DumpGuestMemoryFormat`, `query-dump`, `DUMP_COMPLETED`, `query-dump-guest-memory-capability`.
- **Dependencies/integration:** Works with file/fd protocols and long-running background status reporting.
- **Risks/study notes:** `paging=true` can consume very large host RAM and has architecture/validity caveats; format constraints conflict with paging/filter options.

## `sources/virtualization-containers/qemu/qapi/ebpf.json`
- **Purpose:** Exposes built-in eBPF object blobs for management to load and pass back to QEMU.
- **Important symbols/config:** `request-ebpf`, `EbpfProgramID` (`rss`), `EbpfObject` (base64 ELF object).
- **Dependencies/integration:** Entirely gated by `CONFIG_EBPF`; intended for external loader flow (e.g., libvirt/libbpf).
- **Risks/study notes:** eBPF object compatibility is tied to QEMU build; cross-build reuse is explicitly discouraged.

## `sources/virtualization-containers/qemu/qapi/error.json`
- **Purpose:** Canonical QMP error class enum.
- **Important symbols/config:** `QapiErrorClass` values like `GenericError`, `CommandNotFound`, `KVMMissingCap`.
- **Dependencies/integration:** Shared across all command error responses; comment ties enum to `error.h`.
- **Risks/study notes:** Requires strict sync with internal `ErrorClass` to avoid ABI drift.

## `sources/virtualization-containers/qemu/qapi/introspect.json`
- **Purpose:** Defines the `query-qmp-schema` introspection ABI and all `SchemaInfo*` meta-types.
- **Important symbols/config:** `SchemaInfo` union, `SchemaMetaType`, `JSONType`, command/event/type descriptor structs.
- **Dependencies/integration:** Used by dynamic clients to discover commands/events/types at runtime.
- **Risks/study notes:** Output format is explicitly not as stable as wire ABI semantics; introspection is discovery aid, not full behavioral spec.

## `sources/virtualization-containers/qemu/qapi/job.json`
- **Purpose:** Generic background job model for block/snapshot operations and job lifecycle control.
- **Important symbols/config:** `JobType`, `JobStatus`, `JobVerb`, `JOB_STATUS_CHANGE`, commands (`job-pause/resume/cancel/complete/dismiss/finalize`), `query-jobs`.
- **Dependencies/integration:** Cross-links to block and snapshot flows; transaction semantics for finalize.
- **Risks/study notes:** Status machine has subtle terminal/intermediate states (`ready/standby/pending/concluded`); command validity is status-dependent.

## `sources/virtualization-containers/qemu/qapi/machine-common.json`
- **Purpose:** Shared machine-topology enums/structs (especially s390 entitlement and cache topology metadata).
- **Important symbols/config:** `S390CpuEntitlement`, `CpuTopologyLevel`, `CacheLevelAndType`, `SmpCacheProperties`.
- **Dependencies/integration:** Included by machine-specific schemas (`machine.json`, `machine-s390x.json`).
- **Risks/study notes:** Topology level semantics are architecture-dependent; “default” level delegates behavior to arch policy.

## `sources/virtualization-containers/qemu/qapi/machine-s390x.json`
- **Purpose:** s390x-specific CPU topology/polarization runtime controls and events.
- **Important symbols/config:** `set-cpu-topology`, `S390CpuPolarization`, `CPU_POLARIZATION_CHANGE`, `query-s390x-cpu-polarization`, `SCLP_CPI_INFO_AVAILABLE`.
- **Dependencies/integration:** Includes `machine-common.json`; exposes several `unstable` features/events.
- **Risks/study notes:** Experimental tags mean management clients should feature-detect and version-gate usage.

## `sources/virtualization-containers/qemu/qapi/machine.json`
- **Purpose:** Main machine-management schema: CPUs, machine metadata, NUMA/HMAT/CXL FMW config, memory devices, ballooning, firmware logs, CPU model introspection/compare/baseline/expand, and debug x-queries.
- **Important symbols/config:** `query-machines`, `query-cpus-fast`, `CpuInstanceProperties`, `query-hotpluggable-cpus`, memory device unions, `SMPConfiguration`, `BootConfiguration`, `query-cpu-model-*`, lifecycle commands (`system_reset/powerdown/wakeup`), events (`BALLOON_CHANGE`, `MEMORY_DEVICE_SIZE_CHANGE`, `HV_BALLOON_STATUS_REPORT`).
- **Dependencies/integration:** Includes `common.json` + `machine-common.json`; reuses many shared types; central to orchestration tooling.
- **Risks/study notes:** Very broad surface with many optional/unstable fields; architecture-specific behavior is significant (CPU topology fields, hotplug semantics, debug commands).

## `sources/virtualization-containers/qemu/qapi/meson.build`
- **Purpose:** Build orchestration for QAPI source generation and compilation units.
- **Important symbols/config:** `qapi_all_modules`, conditional module inclusion (`have_system`, `have_tools`, `have_ga`), generated outputs (`qapi-types-*`, `qapi-commands-*`, `qapi-events-*`), `custom_target('shared QAPI source files', ...)`.
- **Dependencies/integration:** Connects schema JSON modules to generated C/H artifacts and trace events; adds generated files into `util_ss`.
- **Risks/study notes:** Module list and conditions directly control ABI/code generation footprint; missed module additions here can silently omit command/type/event code.

## `sources/virtualization-containers/qemu/qapi/migration.json`
- **Purpose:** Full live migration/COLO/CPR management schema: status, capabilities, parameters, channels, commands, events, dirty-rate/dirty-limit tooling, and snapshot job entrypoints.
- **Important symbols/config:** `MigrationInfo`, `MigrationStatus`, `MigrationCapability`, `MigrationParameters`, `migrate`/`migrate-incoming`, channel/address unions, events (`MIGRATION`, `MIGRATION_PASS`, `UNPLUG_PRIMARY`, `COLO_EXIT`), dirty-rate structs/commands, snapshot commands.
- **Dependencies/integration:** Includes `common.json` and `sockets.json`; deeply integrated with block, job, replication, and transport layers; contains many build/feature gates (`CONFIG_REPLICATION`, compression configs).
- **Risks/study notes:** High complexity and many mutually constrained options (postcopy, CPR modes, channels vs URI, capability prerequisites); several `x-*` parameters/commands are unstable.

## `sources/virtualization-containers/qemu/qapi/misc-arm.json`
- **Purpose:** ARM-specific monitor schema bits.
- **Important symbols/config:** `query-gic-capabilities`/`GICCapability`, SMMUv3 mode enums `SsidSizeMode`, `OasMode`.
- **Dependencies/integration:** Applies to ARM targets; capability results depend on both software and host hardware.
- **Risks/study notes:** Enum ordering note for `SsidSizeMode` is implementation-significant; non-ARM usage of GIC query is documented to error.

## `sources/virtualization-containers/qemu/qapi/misc-i386.json`
- **Purpose:** x86-specific operational/security/Xen helper APIs.
- **Important symbols/config:** `rtc-reset-reinjection`; SEV/SEV-SNP query and attestation structs/commands (`query-sev*`, `sev-inject-launch-secret`); SGX query structs/commands; Xen event channel query/inject (`xen-event-list`, `xen-event-inject`).
- **Dependencies/integration:** Strongly tied to KVM/AMD SEV, Intel SGX, and Xen backends; command availability depends on machine configuration.
- **Risks/study notes:** Many commands are valid only in specific confidential-compute states; base64 payload handling and state-machine preconditions are critical for tooling correctness.

