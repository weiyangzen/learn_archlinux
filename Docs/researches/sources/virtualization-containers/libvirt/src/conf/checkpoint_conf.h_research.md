# Research: sources/virtualization-containers/libvirt/src/conf/checkpoint_conf.h

Source group: `group-029585-c316ace095b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/conf/backup_conf.c`
- **Purpose**: Implements domain backup XML parsing/formatting and normalization of per-disk backup requests against an actual domain disk list.
- **Important symbols/configuration**: `virDomainBackupDefParseXML`, `virDomainBackupDefFormat`, `virDomainBackupAlignDisks`, `virDomainBackupDefAssignStore`; enums for backup mode (`push`/`pull`), disk state, and disk backup mode (`full`/`incremental`); parse flag `VIR_DOMAIN_BACKUP_PARSE_INTERNAL`.
- **Dependencies**: XML helpers (`virxml`), storage source parsers (`storage_source_conf`, `virDomainStorageSourceParse*`), domain model (`domain_conf`), hash table utilities (`virhash`), tristate/enums.
- **Integration role**: Bridges user-facing backup XML and runtime backup job structures; enforces constraints (e.g., `<server>` only for pull mode, absolute UNIX socket path, incremental metadata requirements), and auto-fills omitted disk entries/default target filenames.
- **Risks**: Subtle mode coupling (`push` uses `<target>`, `pull` uses `<scratch>`); auto-generated file names only for file-backed sources; mismatch between `incremental` at backup vs disk scope can fail late if not aligned.
- **Study notes**: Key control flow is parse → align disks with domain → format; internal/private XML fields (`tlsAlias`, `tlsSecretAlias`, disk `state`) are intentionally gated by internal flag.

### FILE: `sources/virtualization-containers/libvirt/src/conf/backup_conf.h`
- **Purpose**: Declares backup configuration data model and API.
- **Important symbols/configuration**: `virDomainBackupDef`, `virDomainBackupDiskDef`, enums `virDomainBackupType`, `virDomainBackupDiskState`, `virDomainBackupDiskBackupMode`; parse flag `VIR_DOMAIN_BACKUP_PARSE_INTERNAL`; APIs `ParseXML`, `ParseString`, `Format`, `AlignDisks`, `Free`.
- **Dependencies**: `virconftypes.h` for shared domain/storage types; internal tristate and storage structs.
- **Integration role**: Contract used by drivers/jobs to consume normalized backup definitions and status/internal metadata fields.
- **Risks**: Struct mixes public XML and internal runtime fields (stats, error state, flags), so misuse across serialization boundaries can leak internal-only semantics.
- **Study notes**: `ndisks` is expected to align to domain disks post-normalization, not necessarily equal before calling `virDomainBackupAlignDisks`.

### FILE: `sources/virtualization-containers/libvirt/src/conf/capabilities.c`
- **Purpose**: Builds, manages, queries, and serializes host/guest/storage capabilities, including NUMA/cache/resctrl-derived data.
- **Important symbols/configuration**: Object lifecycle (`virCapabilitiesNew`, `virCapsDispose`), query path (`virCapabilitiesDomainDataLookup*`, `virCapabilitiesDomainSupported`), XML output (`virCapabilitiesFormatXML` + host/guest/pool helpers), NUMA init (`virCapabilitiesHostNUMANewHost`, real/fake paths), cache/resctrl init (`virCapabilitiesInitCaches`, memory bandwidth, energy monitor).
- **Dependencies**: Host probing (`virhostcpu`, `virhostmem`, `virnuma`, sysfs file/dir helpers), CPU/domain/storage conf modules, `virresctrl`, bitmap and array utilities.
- **Integration role**: Central source of “what the hypervisor+host can do”; consumed by domain validation, scheduling/pinning logic, migration decisions, and API-reported capabilities XML.
- **Risks**: Heavy dependence on Linux sysfs layout and kernel-exposed semantics; fallback-to-fake NUMA can hide topology detail; capability ordering/stability relies on explicit sort paths.
- **Study notes**: Read in layers: object model + adders, lookup algorithm, XML formatters, host discovery; pay attention to optional-data behavior (absence often means “capability not exposed”, not necessarily “unsupported”).

### FILE: `sources/virtualization-containers/libvirt/src/conf/capabilities.h`
- **Purpose**: Declares the full capabilities object model and public helpers for building/querying/formatting capabilities.
- **Important symbols/configuration**: `virCaps` root with `host`, `guests`, `pools`; guest feature enums/types; NUMA/caches/memory-bandwidth/energy structs; APIs for add/query/init/format and NUMA CPU mask helpers.
- **Dependencies**: `virarch`, `cpu_conf`, `virobject`, `virresctrl`, XML types.
- **Integration role**: Shared ABI-like internal contract across drivers and conf layers for capability publication and checks.
- **Risks**: Large mutable struct graph with mixed ownership models (arrays, ptr arrays, refcounted NUMA); correctness depends on consistent cleanup and append conventions.
- **Study notes**: Treat as schema for `capabilities.c`; use it to understand which fields are optional, aggregated, or runtime-populated.

### FILE: `sources/virtualization-containers/libvirt/src/conf/checkpoint_conf.c`
- **Purpose**: Parses/formats domain checkpoint XML, aligns disk checkpoint requests to domain disks, and handles redefine prep/commit logic.
- **Important symbols/configuration**: `virDomainCheckpointDefParseString`, `virDomainCheckpointAlignDisks`, `virDomainCheckpointDefFormat`, redefine flow (`virDomainCheckpointRedefinePrep`, `...Commit`), disk type enum mapping (`default`/`no`/`bitmap`).
- **Dependencies**: Moment framework (`moment_conf`/moment object lists), domain parsing (`domain_conf`), storage source checks, XML utilities, UUID checks.
- **Integration role**: Ensures checkpoint metadata is coherent with VM definition and checkpoint tree invariants; used when creating/redefining checkpoints and exporting checkpoint XML.
- **Risks**: Redefine path has stricter requirements (`creationTime`, name, optional embedded domain UUID match); disk name/path normalization and duplicate detection are critical to avoid corrupt checkpoint intent.
- **Study notes**: Core logic is “parse raw XML” then “align/normalize against domain disks”; bitmap names default to checkpoint name when omitted.

### FILE: `sources/virtualization-containers/libvirt/src/conf/checkpoint_conf.h`
- **Purpose**: Declares checkpoint configuration types, parse/format flags, and redefine/alignment APIs.
- **Important symbols/configuration**: `virDomainCheckpointDef`, `virDomainCheckpointDiskDef`, parse flag `VIR_DOMAIN_CHECKPOINT_PARSE_REDEFINE`, format flags (`SECURE`, `NO_DOMAIN`, `SIZE`).
- **Dependencies**: `domain_conf`, `moment_conf`, `virobject`.
- **Integration role**: Public internal header for checkpoint lifecycle operations and XML policy flag conversion.
- **Risks**: `size`/`sizeValid` are output-time metadata; callers must not assume presence unless explicitly requested (`FORMAT_SIZE`).
- **Study notes**: Checkpoint def embeds `virDomainMomentDef` as parent, so generic moment semantics apply (name/parent/creation time tree behavior).

### FILE: `sources/virtualization-containers/libvirt/src/conf/cpu_conf.c`
- **Purpose**: Implements CPU definition lifecycle, XML parse/format, feature manipulation, equality checks, and list parsing utilities.
- **Important symbols/configuration**: `virCPUDefParseXML`, `virCPUDefFormatBufFull`, `virCPUDefCopy*`, `virCPUDefStealModel`, feature mutators (`Add/Update/Filter`), `virCPUDefIsEqual`; enums for CPU mode/match/check/fallback/feature policy/cache/maxphysaddr.
- **Dependencies**: XML parsing/validation (`cpu.rng`), architecture helpers, NUMA formatting hook, host CPU TSC structures.
- **Integration role**: Canonical parser/serializer for `<cpu>` in domain and host capability contexts; also used for migration compatibility checks via structural equality.
- **Risks**: Many mode-dependent constraints (e.g., `migratable` only with host-passthrough/maximum; guest feature list requires model in custom mode); invalid vendor ID or duplicate features hard-fail parse.
- **Study notes**: Distinguish host vs guest semantics first; then track per-element validation rules (`model`, `topology`, `cache`, `maxphysaddr`, `feature`) and format symmetry.

### FILE: `sources/virtualization-containers/libvirt/src/conf/cpu_conf.h`
- **Purpose**: Declares CPU config enums, `virCPUDef` schema, and APIs for parse/format/copy/compare/feature ops.
- **Important symbols/configuration**: `VIR_CPU_VENDOR_ID_LENGTH` (12), `virCPUDef` fields (`mode`, `match`, topology, features, cache, maxphysaddr, TSC, migratable/deprecated flags), API surface for list parsing and cleanup.
- **Dependencies**: `virxml`, `virarch`, NUMA conf, host CPU info types.
- **Integration role**: Shared contract for all components constructing or consuming CPU XML and CPU compatibility logic.
- **Risks**: Mixed integer enum storage (`int` + enum types) means callers must pass validated values; reference-counted `virCPUDef` requires consistent ref/unref discipline.
- **Study notes**: Header mirrors parser decisions in `cpu_conf.c`; use together to map which fields are host-only, guest-only, or mode-specific.

### FILE: `sources/virtualization-containers/libvirt/src/conf/device_conf.c`
- **Purpose**: Implements common device/address XML helpers used across domain device parsing/formatting paths.
- **Important symbols/configuration**: PCI hostdev driver parsing/format (`virDeviceHostdevPCIDriverInfo*`), address parsers (`virPCIDeviceAddressParseXML`, `virCCWDeviceAddressParseXML`, USB/drive/virtio-serial/ccid/spapr-vio), address validation/equality helpers, interface link parse/format.
- **Dependencies**: XML helpers, PCI/CCW/domain address utilities, string conversion helpers.
- **Integration role**: Low-level reusable primitives for device submodules; normalizes address structures and enforces validity before higher-level device attach/placement logic.
- **Risks**: Partial address specs are often invalid (notably CCW); PCI extension (zPCI) handling is architecture-specific and easy to misuse if presence/wanted checks are skipped.
- **Study notes**: Focus on parser strictness differences by bus type; `virDomainDeviceInfoAddressIsEqual` intentionally ignores some generated/internal bits (e.g., PCI multifunction, CCW assigned flag semantics).

### FILE: `sources/virtualization-containers/libvirt/src/conf/device_conf.h`
- **Purpose**: Declares shared device address/driver structs and helper API prototypes for XML parse/format/validation.
- **Important symbols/configuration**: `virDomainDeviceInfo` union with address types, boot/ROM/isolation/NUMA-affinity metadata; enums for hostdev PCI driver backend and device address types; max USB port depth constant.
- **Dependencies**: `virpci`, `virccw`, `virnetdev`, XML/libvirt internal types.
- **Integration role**: Foundational schema used by many device-specific conf modules and address assignment logic.
- **Risks**: `virDomainDeviceInfo` contains both persisted and internal-only fields (`pciConnectFlags`, `pciAddrExtFlags`, `effectiveBootIndex`), so serialization code must be selective.
- **Study notes**: This header is central for understanding cross-device address representation and how generic device metadata is propagated through domain config.

