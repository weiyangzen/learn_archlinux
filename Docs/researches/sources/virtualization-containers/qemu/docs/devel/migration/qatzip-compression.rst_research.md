# Research: sources/virtualization-containers/qemu/docs/devel/migration/qatzip-compression.rst

Source group: `group-036168-33abbb7a2dcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/devel/migration/CPR.rst`
**Purpose:** Defines CheckPoint and Restart (CPR) migration modes (`cpr-reboot`, `cpr-transfer`, `cpr-exec`) for same-host QEMU replacement/upgrades, including kernel/userland updates and VFIO-aware flows.

**Important symbols/configuration:** `migrate_set_parameter mode`, `x-ignore-shared`, `-incoming defer`, `-machine aux-ram-share=on`, `share=on` memory backends, `cpr-exec-command`, `guest-suspend-ram`, `system_wakeup`, dual channel with `{"channel-type":"cpr"}`.

**Dependencies:** Shared/persistent memory backends (`memfd`, DAX, file-backed shared memory), UNIX socket + `SCM_RIGHTS` for `cpr-transfer`, guest agent for suspend workflows, exec permission for `cpr-exec`.

**Integration role:** Adds migration variants specialized for in-place host process replacement, bridging classic migration, device state persistence, and operational upgrade workflows.

**Risks:** Incompatible with `postcopy`, `background-snapshot`, `COLO`; block device contents must remain unchanged between old/new QEMU; ordering pitfalls with `-incoming defer` in transfer mode; large RAM with small pages increases pause for `cpr-exec`; sandbox policies can block `exec`.

**Study notes:** Compare lifecycle differences: serialized stop/restart (`reboot`), concurrent handoff + FD transfer (`transfer`), in-process replacement (`exec`), and map each to operational downtime and channel constraints.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/best-practices.rst`
**Purpose:** Captures operational guidance for migration debugging and firmware/version handling.

**Important symbols/configuration:** `scripts/analyze-migration.py`, migration stream file via `migrate "exec:cat > mig"`; firmware padding guidance for RAMBlock stability.

**Dependencies:** Migration stream artifacts, firmware image lifecycle, machine-type/device emulation compatibility.

**Integration role:** Practical companion to framework docs; focuses on troubleshooting and avoiding firmware-induced migration breakage.

**Risks:** Firmware size drift can alter RAMBlock layout and fail migration; firmware/device-emulation skew can break forward/backward migration.

**Study notes:** Treat firmware versioning as part of migration ABI; consider machine-type pinning to bound compatibility matrix.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/compatibility.rst`
**Purpose:** Explains backward/forward migration compatibility across QEMU versions versus machine-type versions, with concrete remediation patterns.

**Important symbols/configuration:** Versioned machine types (`pc-q35-X.Y`), `hw_compat_X_Y` arrays, `DEFINE_PROP_*` defaults, feature gating properties (example: `num-queues`, `x-pcie-err-unc-mask`), migration matrix reasoning.

**Dependencies:** Device property system, machine compatibility tables, release engineering/backport workflow.

**Integration role:** Core policy/implementation guide for maintaining migration ABI across releases.

**Risks:** Changing defaults without compat overrides breaks mixed-version migration; partial post-release fixes can create new “islands” (e.g., 8.0 vs 8.0.1); long migration chains preserve legacy constraints until full power cycle.

**Study notes:** Internalize pattern: introduce property with new default, disable in older `hw_compat`, make device behavior conditional, and validate multi-hop migration scenarios.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/dirty-limit.rst`
**Purpose:** Describes dirty-page-rate limiting (introduced in QEMU 8.1) using KVM dirty ring feedback and vCPU throttling.

**Important symbols/configuration:** QMP `qmp_set_vcpu_dirty_limit`; loop stages `PREPARE`, `CALCULATE`, `SET PENALTY`, vCPU `ACCEPT PENALTY` on `KVM_EXIT_DIRTY_RING_FULL`.

**Dependencies:** KVM dirty ring support, throttle thread, per-vCPU sleep penalties.

**Integration role:** Control mechanism to stabilize live migration under high write rates by reducing guest dirtying throughput.

**Risks:** Mis-tuned penalty control can oscillate or under-throttle; write-heavy vCPUs are penalized asymmetrically, potentially impacting workload fairness.

**Study notes:** Focus on control-loop behavior near vs far from target limit and how penalties map to migration convergence quality.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/features.rst`
**Purpose:** Toctree index of migration feature documents.

**Important symbols/configuration:** Includes `postcopy`, `dirty-limit`, `vfio`, `virtio`, `mapped-ram`, `CPR`, and compression pages.

**Dependencies:** Sphinx documentation structure.

**Integration role:** Navigation hub for feature-specific migration behavior.

**Risks:** None technical in-code; documentation completeness/order affects discoverability.

**Study notes:** Use as map for deep dives and cross-feature constraint checks.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/index.rst`
**Purpose:** Top-level migration documentation index.

**Important symbols/configuration:** Toctree includes `main`, `features`, `compatibility`, `best-practices`.

**Dependencies:** Sphinx docs hierarchy.

**Integration role:** Entry point framing conceptual flow from framework to feature details to compatibility and operations.

**Risks:** Minimal; stale links/ordering could hinder onboarding.

**Study notes:** Read in listed order for progressive understanding.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/main.rst`
**Purpose:** Canonical migration framework reference: transport abstraction, VMState mechanics, iterative migration, stream structure, and callback contracts.

**Important symbols/configuration:** `QEMUFile`, `QIOChannel`, VMSTATE macros, `vmstate_register*`, `pre_load/post_load/pre_save/post_save`, `_errp` callbacks, subsections, `_TEST` macros, `MigrationPriority`, return path API.

**Dependencies:** Device model migration handlers, RAM iterative path, machine/device creation order, management tooling for stable addressing.

**Integration role:** Defines migration ABI and developer rules for device-state serialization/deserialization correctness.

**Risks:** Fragile conditional fields, undefined cross-device callback ordering, weak common-layer validation of device payloads, compatibility breakage from version misuse, non-determinism if callbacks touch other devices.

**Study notes:** Prioritize subsection/property-based compatibility patterns and post-load reapplication of dynamic memory/port mappings.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/mapped-ram.rst`
**Purpose:** Describes `mapped-ram` RAM stream format for file-based migration with `multifd`, enabling fixed-offset page placement and bounded file size.

**Important symbols/configuration:** Capabilities `multifd` + `mapped-ram`, `migrate file:/...`, optional `direct-io`, per-ramblock mapped headers + bitmap + 1MB alignment padding.

**Dependencies:** Seekable channel (`file:`), QIOChannel seekability, RAMBlock metadata, multifd writers.

**Integration role:** Optimizes file-target migration/snapshot workflows, especially large-memory guests.

**Risks:** Not compatible with streaming transports; live snapshots can lose performance under constant dirtying; benefits limited to guest RAM (not device memory like VRAM).

**Study notes:** Contrast with sequential RAM stream: fixed offsets simplify parallel writes and O_DIRECT compliance.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/postcopy.rst`
**Purpose:** Explains postcopy migration model, state machine, stream packaging, recovery, and operational caveats.

**Important symbols/configuration:** Capability `postcopy-ram`, `migrate_start_postcopy`, states `ADVISE/DISCARD/LISTEN/RUNNING/END`, `CMD_PACKAGED`, `POSTCOPY_PAUSED/RECOVER*`, optional `postcopy-preempt`, `postcopy-blocktime`.

**Dependencies:** Destination userfault support, bidirectional channels/return path, listen thread, page request/response path, hugepage/shared-memory support boundaries.

**Integration role:** Provides convergence guarantee when precopy stalls, at cost of stronger failure sensitivity.

**Risks:** Failure of either side during active postcopy can lose guest; blocking on missing pages; hugepage sizing can create long stalls; complex recovery choreography required after network faults.

**Study notes:** Track thread role split (main vs listen) and understand why device state is packaged before `RUN`.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/qatzip-compression.rst`
**Purpose:** Documents multifd compression offload via Intel QAT/QATzip to reduce CPU and migration time in bandwidth-constrained setups.

**Important symbols/configuration:** Build `--enable-qatzip`; `migrate_set_parameter multifd-compression qatzip`; `multifd-qatzip-level` (1–9); QAT PF/VF deployment and memory planning.

**Dependencies:** QAT hardware, kernel driver stack, QATzip userspace libs, multifd channels.

**Integration role:** Optional compression backend in migration feature set, targeting hardware-accelerated throughput/CPU tradeoffs.

**Risks:** Hardware/resource provisioning complexity, DMA memory reservation requirements, platform-specific availability.

**Study notes:** Compare against `qpl` and `zstd` using workload-specific metrics (CPU budget, bandwidth, dirty-page rate).

---

## `sources/virtualization-containers/qemu/docs/devel/migration/qpl-compression.rst`
**Purpose:** Describes Intel QPL-based multifd compression using IAA/SVM acceleration.

**Important symbols/configuration:** Build `--enable-qpl`; set `multifd-compression qpl`; IAA enablement via `accel-config`; kernel params for SVM (`intel_iommu=on,sm_on`); recommendation `-mem-prealloc` on destination.

**Dependencies:** Intel SPR-era IAA hardware, `idxd` driver, `accel-config`, QPL library, SVM-capable kernel/userspace permissions.

**Integration role:** Alternative hardware-accelerated compression path in migration, tuned for IAA ecosystems.

**Risks:** Not fully compatible with zlib stream semantics (`Z_SYNC_FLUSH`, history size mismatch); operational fragility if IAA/SVM misconfigured; privileged device access required.

**Study notes:** Treat qpl as homogeneous-endpoint choice (both ends) and validate infrastructure readiness before rollout.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/uadk-compression.rst`
**Purpose:** Introduces UADK-based multifd compression using UACCE/SVA accelerator framework (notably HiSilicon support).

**Important symbols/configuration:** Build `--enable-uadk`; set `multifd-compression uadk`; kernel configs for UACCE/SMMU/SVA/PASID; accelerator device permissions; destination `-mem-prealloc` recommendation.

**Dependencies:** UADK/libwd stack, vendor kernel drivers, UACCE-enabled kernel (>=5.9 with SVA), accelerator char devices.

**Integration role:** Vendor-neutral-ish accelerator integration path for migration compression beyond Intel-specific stacks.

**Risks:** Strong kernel/hardware prerequisites; permission and device-node setup errors; incompatibility with zlib stream despite shared deflate ancestry.

**Study notes:** Verify end-to-end SVA path first; keep compression mode symmetric across source/destination.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/vfio.rst`
**Purpose:** Detailed VFIO device migration behavior across precopy/stop-copy, P2P quiescence, dirty tracking, and multifd transfer.

**Important symbols/configuration:** VFIO migration ioctl features, `switchover-ack`, P2P quiescent state, iterative hooks (`save_live_iterate`, `save_complete_precopy_thread`, `load_state_buffer`), `pre-copy-dirty-page-tracking`, `x-migration-multifd-transfer`, `x-migration-max-queued-buffers-size`, `x-migration-load-config-after-iter`.

**Dependencies:** VFIO kernel uAPI/vendor driver support, DMA logging capability, migration state handlers, multifd infrastructure.

**Integration role:** Connects physical device state migration into QEMU framework with explicit state machines and platform-specific ordering constraints.

**Risks:** Postcopy unsupported; dirty tracking fallback may mark all pages dirty (downtime impact); destination queued-buffer OOM risk if uncapped; multi-device migration restricted when P2P capability is mixed.

**Study notes:** Understand differences between non-multifd and multifd VFIO stop-copy transfer and how dirty tracking mode drives convergence.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/virtio.rst`
**Purpose:** Explains virtio migration save/load ordering across core, transport, and device layers, with subsection-driven compatibility.

**Important symbols/configuration:** `virtio_save()/virtio_load()`, `save_config/save_queue/save_device`, subsection blocks (endianness, 64-bit features, virtio-1 queue fields), sanitize steps after load.

**Dependencies:** Virtio core + transport-specific proxies (PCI/CCW/etc.) + device implementations.

**Integration role:** Implementation contract for virtio device authors to avoid ordering/feature pitfalls in migration streams.

**Risks:** `load_device()` runs before subsections are loaded; feature-dependent logic executed too early can misconfigure restored device state.

**Study notes:** Place feature/subsection-dependent setup after `virtio_load()` completion in device load flow.

---

## `sources/virtualization-containers/qemu/docs/devel/migration/xbzrle.rst`
**Purpose:** Describes XBZRLE delta compression for RAM pages to improve live migration convergence and reduce downtime.

**Important symbols/configuration:** Capability `xbzrle`, parameter `xbzrle-cache-size`, ULEB128 run encoding, cache metrics (`cache miss`, `overflow`, `encoding rate`) via `info migrate`.

**Dependencies:** Source-side page cache/hash table, dirty page iteration, destination page reconstruction.

**Integration role:** Optional RAM delta codec within migration, especially effective for sparse or repetitive page updates.

**Risks:** Small cache increases misses; overflow when change patterns are too dense/fragmented; benefit is workload-sensitive.

**Study notes:** Tune cache size empirically from migration stats and monitor miss/overflow as primary health indicators.

