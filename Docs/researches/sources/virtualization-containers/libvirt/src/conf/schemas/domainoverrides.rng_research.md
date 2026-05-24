# Research: sources/virtualization-containers/libvirt/src/conf/schemas/domainoverrides.rng

Source group: `group-029596-08a9cdb7c773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/conf/schemas/domaincommon.rng`

- **Purpose**
  - Core Relax NG schema library for libvirt domain XML structure, reused by multiple top-level schemas (domain, snapshot, inactiveDomain, etc.).
  - Defines most VM configuration grammar: identity, OS/boot, resources, devices, features, lifecycle actions, hypervisor-specific extensions.

- **Important symbols / configuration**
  - Root-level reusable defs: `domain`, `inactiveDomain`, `domaincontents`.
  - Major configuration blocks:
    - Security: `seclabel`, `devSeclabel`, `launchSecurity*` (`sev`, `sev-snp`, `tdx`, `s390-pv`).
    - Compute/memory tuning: `resources`, `cputune`, `numatune`, `memoryBacking`, `idmap`, `perf`.
    - Boot/OS: `osxen`, `oshvm`, `osexe`, firmware/loader/nvram/varstore defs.
    - Device model: huge `devices` aggregate (`disk`, `interface`, `controller`, `hostdev`, `rng`, `tpm`, `memorydev`, etc.).
    - Feature policy: `features`, `hyperv`, `kvm`, `xen`, `capabilities`, `pmu`, `msrs`, `tcgfeatures`, `aia`.
    - Hypervisor extension namespaces: `qemucmdline`, `qemucapabilities`, `qemuoverride`, `lxcsharens`, `bhyvecmdline`, `xencmdline`, `vmwaredatacenterpath`.
  - Type/range constraints are embedded via many datatypes/patterns (`countCPU`, `cpuperiod`, `diskTargetDev`, `weight`, etc.).

- **Dependencies**
  - Includes: `basictypes.rng`, `storagecommon.rng`, `networkcommon.rng`, `cputypes.rng`, `nwfilter_params.rng`, `privatedata.rng`, `sysinfocommon.rng`.
  - Relies heavily on shared named refs from those includes (`UUID`, `absFilePath`, `cpuset`, storage/network helpers, private data hooks).

- **Integration role**
  - Acts as the canonical shared schema surface for domain-like XMLs.
  - Exposes override points later specialized by other schemas (notably storage-related no-op defs from `storagecommon.rng`).

- **Risks**
  - Very high schema complexity (`interleave` + many optional branches) increases maintenance and regression risk.
  - Backward-compat allowances and broad `<text/>` regions can permit configurations that are syntactically valid but semantically weak.
  - Security-sensitive knobs (`launchSecurity`, `seclabel`, passthrough/hostdev/network backends) require strict downstream validation beyond RNG shape checks.

- **Study notes**
  - Trace refs for high-impact areas: `diskSource*`, `interface-options`, `hostdev*`, `memorydev*`, and `launchSecurity*`.
  - Review how parsers enforce semantic constraints not expressible in RNG comments (e.g., cross-field invariants).

---

## `sources/virtualization-containers/libvirt/src/conf/schemas/domainoverrides.rng`

- **Purpose**
  - Thin override layer for domain XMLs that replaces storage no-op placeholders with domain-specific rules.

- **Important symbols / configuration**
  - Includes `domaincommon.rng`.
  - Uses `combine="choice"` to extend/override:
    - `storageStartupPolicy` → `startupPolicy`
    - `storageSourceExtra` → `diskspec`

- **Dependencies**
  - Depends on defs from `domaincommon.rng` and inherited placeholders from `storagecommon.rng`.

- **Integration role**
  - Bridge between generic storage schema and concrete domain disk semantics.
  - Ensures domain consumers get full disk/storage validation without duplicating full schema.

- **Risks**
  - Override behavior is subtle; incorrect include order or combine usage can silently alter effective grammar.
  - Future schema edits can unintentionally break override expectations.

- **Study notes**
  - Verify all top-level domain-related entry schemas include this file (or equivalent) where disk/storage full validation is required.

---

## `sources/virtualization-containers/libvirt/src/conf/schemas/domainsnapshot.rng`

- **Purpose**
  - Top-level Relax NG schema for libvirt domain snapshot XML (`<domainsnapshot>`).

- **Important symbols / configuration**
  - Start symbol: `domainsnapshot`.
  - Snapshot payload fields: `name`, `description`, `state`, `creationTime`, `memory`, `disks`, `revertDisks`, `active`, `parent`, `cookie`.
  - Disk snapshot grammar:
    - `disksnapshot` supports `snapshot` modes `no|internal|external|manual`.
    - Supports per-disk source variants (file/block/network), with optional `snapshotDeleteInProgress`.
    - Overrides `storageSourceExtra` to `disksnapshotdriver` (driver/type/metadata_cache).
  - Nested grammar includes:
    - `domain.rng` for full live domain subtree.
    - `inactiveDomain.rng` for inactive domain subtree.
    - Comment explicitly notes override-isolation rationale.

- **Dependencies**
  - Includes `domaincommon.rng`.
  - Pulls nested `domain.rng` and `inactiveDomain.rng`.
  - Uses shared refs like `UUID`, `absFilePath`, `diskTargetDev`, `diskSourceNetwork`.

- **Integration role**
  - Canonical validator for snapshot metadata exchanged/stored by libvirt snapshot operations.
  - Connects snapshot-specific schema rules with domain schema while avoiding override collisions.

- **Risks**
  - Mixed embedding of full domain/inactiveDomain grammar is complex and easy to regress when base schemas change.
  - Snapshot disk branches are permissive in places (many optionals), so semantic validation in code is critical.

- **Study notes**
  - Follow handling of `snapshotDeleteInProgress` and external snapshot source rules in parser/formatter code.
  - Compare effective disk rules here vs regular domain disk rules (via `domainoverrides.rng`).

---

## `sources/virtualization-containers/libvirt/src/conf/schemas/inactiveDomain.rng`

- **Purpose**
  - Minimal entry schema exposing `<inactiveDomain>` as start symbol, intended for embedding in snapshot XML.

- **Important symbols / configuration**
  - `<start><ref name="inactiveDomain"/></start>`.
  - Includes `domainoverrides.rng` (therefore transitively `domaincommon.rng` plus storage overrides).

- **Dependencies**
  - Direct: `domainoverrides.rng`.
  - Transitive: full domain-common/type/storage/network schema set.

- **Integration role**
  - Provides isolated validation context for inactive domain definitions inside snapshot documents.

- **Risks**
  - Small file but tightly coupled to override chain; changes in `domainoverrides.rng` directly affect inactiveDomain validation surface.

- **Study notes**
  - Treat this as an entrypoint wrapper; most behavior is inherited, so debugging should focus on included schemas rather than this file itself.

