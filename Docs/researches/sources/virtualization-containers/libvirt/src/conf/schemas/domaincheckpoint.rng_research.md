# Research: sources/virtualization-containers/libvirt/src/conf/schemas/domaincheckpoint.rng

Source group: `group-029595-c609a1235d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/basictypes.rng`
- Purpose: Shared foundational Relax NG type library for libvirt XML schemas (numeric bounds, address formats, names/paths, booleans/enums, reusable structural fragments).
- Important symbols/configuration: `unsignedInt/unsignedLong` with lexical pattern override (no leading `+`), `uint8/16/24/32` dual hex+decimal acceptance, `UUID`, `ipAddr` (`ipv4Addr`/`ipv6Addr`), `cpuset`, `scaledInteger` + `unit`, PCI/USB/WWN address components, `virYesNo`, `virOnOff`, `archnames`, metadata extensibility via recursive `customElement`.
- Dependencies: Self-contained base grammar; consumed by higher-level schemas through `<include href="basictypes.rng"/>`.
- Integration role: Central compatibility contract; changes here propagate across domain/capabilities/backup/checkpoint schema validation behavior.
- Risks: Regex-heavy validation (IPv6/DUID/etc.) is hard to reason about and maintain; permissive patterns (`filePath`, `dirPath`, `dbusAddr` use `.+`) defer safety to later layers; legacy value sets (`virttype`, `archnames`) can drift from runtime support.
- Study notes: Treat this file as “primitive API surface” for schemas; diff this first when XML validation behavior changes across multiple schema files.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/capability.rng`
- Purpose: Schema for host/guest capabilities XML (`<capabilities>`), describing detected host resources and supported guest/domain combinations.
- Important symbols/configuration: `hostcaps` (uuid/cpu/power/iommu/migration/topology/cache/memory_bandwidth/energy/secmodel), NUMA topology (`cell`, `numaDistance`, `numaInterconnects`), guest section (`ostype`, `arch`, `domain`, `features`), migration transports (`tcp`, `rdma`, etc.).
- Dependencies: Includes `basictypes.rng` and `cputypes.rng`; reuses `hostcpu`, numeric/path/name primitives, cpuset/unit types.
- Integration role: Defines structure of capability discovery output consumed by management clients/schedulers to choose machine type, CPU model, migration strategy, and feature toggles.
- Risks: Many optional branches and interleaves mean sparse but valid docs; consumers must not assume field presence/order. Legacy values (`uml`, `linux` as xen legacy) may require compatibility handling.
- Study notes: Distinguish this from `domaincaps.rng`: this file is broad host/guest capability inventory, not per-request domain configuration constraints.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/cpu.rng`
- Purpose: Thin entry-point grammar selecting either guest CPU XML or host CPU XML.
- Important symbols/configuration: `<start><choice><ref name="guestcpu"/><ref name="hostcpu"/></choice></start>`.
- Dependencies: Includes `basictypes.rng` and `cputypes.rng`; all real definitions live in `cputypes.rng`.
- Integration role: Provides a dedicated validator target for standalone CPU XML documents without duplicating CPU definitions.
- Risks: Very small shim; behavioral changes are almost entirely indirect via `cputypes.rng`.
- Study notes: When debugging CPU XML acceptance, inspect `cputypes.rng` first, not this wrapper.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/cputypes.rng`
- Purpose: Reusable CPU schema definitions for both host capability reporting and guest CPU configuration.
- Important symbols/configuration: CPU mode/match/check attributes; `cpuModel` (`fallback`, 12-char `vendor_id`); feature policy enum (`force/require/optional/disable/forbid`); topology (`sockets/dies/clusters/cores/threads`); NUMA cells/distances/caches/interconnects; cache/maxphysaddr controls; `hostcpu` vs `guestcpu` composition.
- Dependencies: Relies on base primitives (`unsignedInt`, `positiveInteger`, `unit`, `cpuset`, `virYesNo`, `virOnOff`, `archnames`) from `basictypes.rng`.
- Integration role: Core contract for CPU-related XML shared across domain config, capabilities, and domain capabilities.
- Risks: Complex optional/interleave structures can permit multiple equivalent XML shapes; strict numeric/unit assumptions (e.g., `memoryKB` fixed semantics) can be misunderstood by consumers.
- Study notes: Keep mental split: `hostcpu` models detected hardware facts; `guestcpu` models requested/negotiated policy.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/domain.rng`
- Purpose: Minimal top-level schema wrapper to validate a `<domain>` document and support embedding in other grammars (e.g., snapshots/checkpoints).
- Important symbols/configuration: `<start><ref name="domain"/></start>` plus `<include href="domainoverrides.rng"/>`.
- Dependencies: Indirectly depends on the larger domain schema graph through `domainoverrides.rng`.
- Integration role: Canonical domain XML entry point used when full domain definition validation is needed.
- Risks: Real behavior is hidden behind included overrides; readers can incorrectly assume this file is the full domain schema.
- Study notes: Follow includes into `domainoverrides.rng`/`domaincommon.rng` for actual element-level rules.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/domainbackup.rng`
- Purpose: Schema for `<domainbackup>` XML defining backup mode, server transport, per-disk backup/scratch targets, and optional encryption.
- Important symbols/configuration: Mode split `push` vs `pull`; `server` transport options (`tcp`/`unix`/`fd`); per-disk `backupmode` (`full`/`incremental`), `backup` flag, target/scratch paths, driver constraints (`storageFormat` for push, `qcow2` for pull), `backupEncryption` (`luks`, optional `qemu` engine, secret+cipher/ivgen).
- Dependencies: Includes `domaincommon.rng`; uses shared primitives like `virYesNo`, `dnsName`, `ipAddr`, `absFilePath`, disk and security label definitions.
- Integration role: Validation contract for backup orchestration APIs, especially incremental chain naming and transport-specific requirements.
- Risks: Deep optional/choice nesting can create ambiguous-looking but valid forms; permissive text fields (`incremental`, export names/bitmaps) shift semantic validation to runtime.
- Study notes: Read per-mode disk schemas separately (`backupDisksPush` vs `backupDisksPull`) to avoid mixing target/scratch semantics.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/domaincaps.rng`
- Purpose: Schema for `<domainCapabilities>` XML describing what a specific hypervisor+machine+arch combination supports for domain configuration.
- Important symbols/configuration: Top-level identity (`path/domain/machine/arch`), capability blocks (`vcpu`, `iothreads`, `os`, `cpu`, `memoryBacking`, `devices`, `features`), repeated `supported` + `enum/value` pattern, CPU mode breakdown (`host-passthrough`, `maximum`, `host-model`, `custom`), feature families (`sev`, `sgx`, `hyperv`, `tdx`, `launchSecurity`, etc.).
- Dependencies: Includes `basictypes.rng` and `cputypes.rng`; reuses CPU substructures and common yes/no + numeric/path primitives.
- Integration role: Fine-grained negotiation surface for tooling generating valid domain XML under current host/hypervisor constraints.
- Risks: `supported='yes'` still may require additional enum/value compatibility checks; optional subsections vary widely by architecture/hypervisor and must be presence-checked by clients.
- Study notes: This file is capability matrix output, not desired configuration input; callers should treat absent sections as unsupported/unknown rather than defaults.

## FILE: `sources/virtualization-containers/libvirt/src/conf/schemas/domaincheckpoint.rng`
- Purpose: Schema for `<domaincheckpoint>` XML metadata including disk bitmap state and optional embedded domain snapshot context.
- Important symbols/configuration: Optional `name/description/creationTime/disks/parent`; `diskcheckpoint` supports by-target-dev or by-path naming, `checkpoint='no'` or bitmap mode with optional `bitmap` and `size`; `checkpointName` regex forbids leading dot and slashes.
- Dependencies: Includes `domaincommon.rng`; nested `<grammar><include href="domain.rng"/></grammar>` for embedded domain validation isolation.
- Integration role: Defines checkpoint chain metadata and per-disk capture intent used by incremental backup/checkpoint workflows.
- Risks: Nested grammar inclusion is subtle; override isolation is intentional and easy to break if refactored casually. Optionality means minimal checkpoints can be valid but semantically weak.
- Study notes: The nested `domain.rng` include is a key design choice to prevent define-name conflicts between checkpoint/common schemas and domain overrides.

