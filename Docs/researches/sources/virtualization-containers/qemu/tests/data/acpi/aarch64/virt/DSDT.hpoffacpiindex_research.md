# Research: sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.hpoffacpiindex

Source group: `group-036803-208ba38ea204`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/APIC`
- **Purpose:** Baseline MADT (`APIC` signature) binary fixture for `virt` on AArch64; describes interrupt controller topology.
- **Important symbols/config:** OEM fields `BOCHS/BXPC`; contains standard GIC-related MADT subtables (CPU interface/distributor/redistributor/ITS pattern implied by aarch64 virt).
- **Dependencies:** Consumed with `DSDT`, `GTDT`, `IORT` by guest ACPI parser and QEMU ACPI tests.
- **Integration role:** Golden output for regression tests validating default IRQ-controller ACPI emission.
- **Risks:** Binary fixture is opaque; small generator changes can cause broad byte diffs.
- **Study notes:** Decode with `iasl -d`/ACPICA table decoders before editing test expectations.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/APIC.acpihmatvirt`
- **Purpose:** MADT variant used with ACPI HMAT/NUMA topology test scenario.
- **Important symbols/config:** Larger table than baseline; appears to include more CPU/GIC interface entries (matching expanded topology).
- **Dependencies:** Tied to `HMAT.acpihmatvirt`, `SRAT.acpihmatvirt`, `PPTT.acpihmatvirt`, `DSDT.acpihmatvirt`.
- **Integration role:** Ensures interrupt topology stays consistent with HMAT NUMA layout.
- **Risks:** Cross-table inconsistency (CPU count/node mapping) can break guest NUMA interpretation.
- **Study notes:** Compare subtable counts against `APIC` and `APIC.topology`.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/APIC.its_off`
- **Purpose:** MADT fixture for configuration with ITS disabled.
- **Important symbols/config:** Reduced subtable content; ITS entry likely removed.
- **Dependencies:** Must align with `IORT.its_off` and device MSI routing behavior.
- **Integration role:** Regression guard for non-ITS interrupt model.
- **Risks:** If ITS-disabled code path changes, stale binary may hide functional drift.
- **Study notes:** Verify absence of GIC ITS MADT subtable during decode.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/APIC.msi_gicv2m`
- **Purpose:** MADT fixture for MSI via GICv2m configuration.
- **Important symbols/config:** Contains extra region consistent with MSI frame advertisement.
- **Dependencies:** Coupled with `IORT.msi_gicv2m`.
- **Integration role:** Validates alternate MSI plumbing vs ITS path.
- **Risks:** MSI frame base/size mismatches across MADT/IORT can break guest MSI setup.
- **Study notes:** Check for GIC MSI frame subtables and compare against `.its_off`.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/APIC.topology`
- **Purpose:** MADT for expanded CPU topology test.
- **Important symbols/config:** Multiple repeated CPU interface-like records (more cores than baseline).
- **Dependencies:** Must match `DSDT.topology` + `PPTT.topology`.
- **Integration role:** Tests ACPI generation for large/topology-aware CPU sets.
- **Risks:** CPU UID drift between MADT/PPTT/DSDT causes guest CPU enumeration issues.
- **Study notes:** Track UID cardinality across all `.topology` tables.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DBG2`
- **Purpose:** Debug Port 2 table fixture.
- **Important symbols/config:** Advertises `COM0` debug UART (`ARMH0011` also appears in DSDT context).
- **Dependencies:** Related to `SPCR` serial console table and DSDT `COM0` device.
- **Integration role:** Ensures early debug port discovery remains stable.
- **Risks:** Port address/interrupt mismatch with SPCR/DSDT can confuse OS serial selection.
- **Study notes:** Decode namespace path and GAS fields to verify serial resource consistency.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT`
- **Purpose:** Baseline AML namespace for `virt` machine.
- **Important symbols/config:** Includes CPU devices (`C000`…), UART `COM0`, flash/config device `FWCF`, many virtio-mmio-like nodes (`VR00`..`VR31`), PCI host `PCI0`, link devices (`L000`..), GED event device (`ACPI0013`), power button (`PNP0C0C`), GEDD.
- **Dependencies:** Interacts with `FACP`, `MCFG`, `IORT`, `APIC`, `SPCR`, `GTDT`.
- **Integration role:** Central firmware contract for guest device discovery and control methods (`_OSC`, `_DSM`, GED `_EVT`).
- **Risks:** AML control-method regressions are hard to diff in binary form; IRQ routing (`_PRT`) is dense and error-prone.
- **Study notes:** Decompile to DSL and annotate key scopes (`\_SB`, `\_SB.PCI0`, `\_SB.GED_`).

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.acpihmatvirt`
- **Purpose:** DSDT variant for HMAT/NUMA test topology.
- **Important symbols/config:** Adds extra CPU objects (`C001`..`C003`) vs baseline set.
- **Dependencies:** Must align with `HMAT/SRAT/PPTT` `.acpihmatvirt` variants.
- **Integration role:** Supplies namespace side of topology for HMAT-enabled scenarios.
- **Risks:** NUMA node exposure can diverge from SRAT initiator/memory affinity.
- **Study notes:** Diff against baseline DSDT focusing on CPU objects and proximity-sensitive objects.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.acpipcihp`
- **Purpose:** DSDT with PCI hotplug AML enabled.
- **Important symbols/config:** Adds hotplug methods/objects (`PCST`, `PCEJ`, `AIDX`, slot methods `_EJ0`, `_SUN`, DVNT handling, PHPR resources).
- **Dependencies:** Works with GED event model and PCI root bridge definitions.
- **Integration role:** Regression fixture for ACPI-native PCIe hotplug behavior.
- **Risks:** Event index semantics and slot numbering bugs can cause nonfunctional hotplug in guests.
- **Study notes:** Inspect `_EVT` path and slot `_DSM/_EJ0` logic.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.hpoffacpiindex`
- **Purpose:** DSDT variant for “hotplug off / ACPI index behavior” path.
- **Important symbols/config:** Contains additional slot object(s) (`S38_`) with simplified `_DSM` behavior.
- **Dependencies:** Pairs with hotplug configuration toggles in QEMU machine options.
- **Integration role:** Guards alternate indexing/model when full PCI hotplug AML is not used.
- **Risks:** Partial hotplug namespace may accidentally expose unsupported operations.
- **Study notes:** Compare with `DSDT.acpipcihp` around `Sxx_` device methods.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.memhp`
- **Purpose:** DSDT variant enabling memory hotplug / NVDIMM support AML.
- **Important symbols/config:** Adds memory hotplug controller scope (`MHPD`, `MHPC`, methods like `MCRS`, `MRST`, `MOST`, `MEJ0`), DIMM/NVDIMM objects (`MP00+`), GED events for memory.
- **Dependencies:** Strongly coupled with `NFIT.memhp`, `SRAT.memhp`, `SLIT.memhp`, `SSDT.memhp`.
- **Integration role:** Guest-facing control plane for dynamic memory device lifecycle.
- **Risks:** Locking/state machine AML (`MLCK`, scan/eject paths) is complex; race/ordering bugs possible.
- **Study notes:** Map GED event codes to `_EVT` branches and memory method side effects.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.pxb`
- **Purpose:** DSDT for multiple PCI-expander-bus/root complexes.
- **Important symbols/config:** Additional PCI roots (`PC80`, `PC10`, etc.) with distinct `BBN/UID`; link devices renamed (`L8xx`, `L1xx`, `L0xx`) per segment.
- **Dependencies:** Must stay consistent with `MCFG` segment windows and interrupt routing.
- **Integration role:** Regression coverage for multi-root PCI topology on `virt`.
- **Risks:** Segment/bus overlap errors can cause missing devices in guest PCI scan.
- **Study notes:** Build a table of root bridge `_BBN/_UID` and associated `_CRS` ranges.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.smmuv3-dev`
- **Purpose:** DSDT variant for SMMUv3 “device” IORT topology path.
- **Important symbols/config:** Similar to `pxb`-style multi-root naming (`PC20`, `PC10`, `PCI0`) tuned for SMMUv3 device-id mapping.
- **Dependencies:** Must match `IORT.smmuv3-dev`.
- **Integration role:** Namespace side of PCI requester-ID to SMMU mapping tests.
- **Risks:** Root bridge identity drift breaks IORT ID mapping semantics.
- **Study notes:** Diff against `DSDT.smmuv3-legacy`; focus on roots and bus numbering.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.smmuv3-legacy`
- **Purpose:** DSDT for legacy SMMUv3 mapping mode.
- **Important symbols/config:** Very close to `.smmuv3-dev` in visible AML structure.
- **Dependencies:** Pairs with `IORT.smmuv3-legacy`.
- **Integration role:** Regression baseline for prior/legacy IORT/SMMU behavior.
- **Risks:** Similar binaries can mask subtle but critical mapping differences unless decoded semantically.
- **Study notes:** Validate differing IDs in IORT rather than relying on DSDT-only diff.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.topology`
- **Purpose:** DSDT with expanded CPU topology exposure.
- **Important symbols/config:** CPU devices `C000`..`C007` plus baseline device set.
- **Dependencies:** Must align with `PPTT.topology` and `APIC.topology`.
- **Integration role:** Ensures AML namespace reflects larger CPU package/core model.
- **Risks:** CPU UID mismatch across tables leads to scheduler/topology mis-detection.
- **Study notes:** Cross-check CPU object count against PPTT processor nodes.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/DSDT.viot`
- **Purpose:** DSDT variant used when VIOT is present.
- **Important symbols/config:** Adds extra downstream slot object (`S10_` appears) over baseline.
- **Dependencies:** Coupled with `VIOT` table and virtio-IOMMU style enumeration paths.
- **Integration role:** Namespace counterpart for virtual I/O translation tests.
- **Risks:** If VIOT appears without coherent namespace/device wiring, DMA isolation tests fail.
- **Study notes:** Compare with baseline DSDT and inspect additional `Sxx_` device entries.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/FACP`
- **Purpose:** FADT (`FACP`) fixture for AArch64 virt.
- **Important symbols/config:** Minimal ARM-focused FADT with low legacy-PC content; OEM `QEMU`.
- **Dependencies:** Root ACPI descriptor consumed before DSDT/other tables.
- **Integration role:** Establishes fixed ACPI feature flags and table pointers expectations.
- **Risks:** Spec-version/flag changes affect OS ACPI mode decisions broadly.
- **Study notes:** Decode revision/flags explicitly; this table often changes with ACPICA updates.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/GTDT`
- **Purpose:** Generic Timer Description Table fixture.
- **Important symbols/config:** Encodes EL1/virtual timer interrupts and timer block descriptors.
- **Dependencies:** Complements MADT and CPU enumeration.
- **Integration role:** Critical for guest timer driver initialization.
- **Risks:** Wrong IRQ polarity/trigger flags cause boot-time timer failures.
- **Study notes:** Validate IRQ numbers/flags against QEMU virt timer wiring.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/HEST`
- **Purpose:** Hardware Error Source Table fixture.
- **Important symbols/config:** Contains multiple error source structures (GHES-like pattern inferred from repeated blocks).
- **Dependencies:** Requires OS APEI/GHES support; may pair with fw_cfg/error injection tests.
- **Integration role:** Regression coverage for RAS/APEI ACPI exposure.
- **Risks:** Binary-only updates can silently change error-record layout.
- **Study notes:** Decode source type IDs and notification structures with ACPICA tools.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/HMAT.acpihmatvirt`
- **Purpose:** HMAT fixture for heterogeneous memory access characteristics.
- **Important symbols/config:** Contains initiator/target structures and latency/bandwidth matrices.
- **Dependencies:** Must align with `SRAT.acpihmatvirt` and DSDT/PPTT CPU/memory objects.
- **Integration role:** Tests NUMA performance hint exposure.
- **Risks:** Matrix dimensions/proximity domains must match SRAT, else guests ignore HMAT.
- **Study notes:** Decode and map each matrix row/column to SRAT domains.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/IORT`
- **Purpose:** Baseline IORT for ARM I/O remapping topology.
- **Important symbols/config:** Minimal node set (likely ITS + RC mapping path in default virt).
- **Dependencies:** Interacts with MADT ITS presence and PCI roots from DSDT.
- **Integration role:** Enables guest DMA remapping/MSI translation discovery.
- **Risks:** Incorrect ID mapping leads to broken MSI/IOMMU behavior.
- **Study notes:** Decode node types and ID mapping arrays; correlate with PCI requester IDs.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/IORT.its_off`
- **Purpose:** IORT variant when ITS is disabled.
- **Important symbols/config:** Different node composition and mapping chain from baseline.
- **Dependencies:** Must match `APIC.its_off` and IRQ model.
- **Integration role:** Validates non-ITS remapping graph.
- **Risks:** Stale mappings can reference absent ITS nodes.
- **Study notes:** Confirm node-count and references resolve without ITS node types.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/IORT.msi_gicv2m`
- **Purpose:** IORT variant for MSI via GICv2m mode.
- **Important symbols/config:** Appears byte-identical/very close to `.its_off` in snippet.
- **Dependencies:** Coupled to `APIC.msi_gicv2m`.
- **Integration role:** Covers MSI translation topology for GICv2m path.
- **Risks:** If intentionally distinct but accidentally identical, tests may miss config-specific regressions.
- **Study notes:** Perform binary diff vs `.its_off` and decode semantic differences.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/IORT.smmuv3-dev`
- **Purpose:** IORT for SMMUv3 device-ID mapping mode.
- **Important symbols/config:** Larger table with extra node blocks and mapping entries (multiple roots/segments).
- **Dependencies:** Must match `DSDT.smmuv3-dev` PCI roots and bus numbers.
- **Integration role:** Verifies modern SMMUv3 + PCI requester ID mapping.
- **Risks:** Node reference offsets are fragile; one mismatch invalidates entire chain.
- **Study notes:** Enumerate nodes by offset and map each ID translation rule.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/IORT.smmuv3-legacy`
- **Purpose:** IORT for legacy SMMUv3 behavior.
- **Important symbols/config:** Similar structure to standard variant but with legacy mapping values.
- **Dependencies:** Paired with `DSDT.smmuv3-legacy`.
- **Integration role:** Regression anchor for backwards-compatible SMMU mode.
- **Risks:** Legacy-mode assumptions in guest kernels vary; brittle interoperability.
- **Study notes:** Compare map base/length fields with `.smmuv3-dev`.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/MCFG`
- **Purpose:** PCIe ECAM configuration table fixture.
- **Important symbols/config:** Defines ECAM base (`0x40100000`-style region pattern) and bus range.
- **Dependencies:** Must align with DSDT PCI `_CBA`/`_CRS`.
- **Integration role:** Enables config-space access for PCI enumeration.
- **Risks:** ECAM base or bus window drift breaks guest PCI probing.
- **Study notes:** Validate base/segment/bus-min/max vs root bridge `_BBN`.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/NFIT.memhp`
- **Purpose:** NFIT fixture for NVDIMM/memory-hotplug scenario.
- **Important symbols/config:** Includes SPA range, control/data region, and flush-hint/platform capability style structures (inferred from record patterns).
- **Dependencies:** Requires `SSDT.memhp` (NVDIMM methods/devices) and `DSDT.memhp`.
- **Integration role:** Tests persistent-memory ACPI exposure on virt.
- **Risks:** Handle/index mismatch between NFIT and AML `NVxx` objects breaks nvdimm driver binding.
- **Study notes:** Decode NFIT structure types and correlate with SSDT `NV00..NV02`.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/PPTT`
- **Purpose:** Baseline Processor Properties Topology Table.
- **Important symbols/config:** Small set of processor/cache nodes.
- **Dependencies:** Consumes CPU IDs from MADT/DSDT.
- **Integration role:** Supplies cache/topology hints to guest scheduler.
- **Risks:** Sparse or inconsistent topology reduces performance tuning quality.
- **Study notes:** Decode parent-child relationships and cache node flags.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/PPTT.acpihmatvirt`
- **Purpose:** PPTT variant for HMAT topology scenario.
- **Important symbols/config:** More processor nodes than baseline; likely multiple packages/clusters.
- **Dependencies:** Should align with `SRAT.acpihmatvirt`, `DSDT.acpihmatvirt`, `APIC.acpihmatvirt`.
- **Integration role:** Keeps CPU topology coherent with HMAT NUMA domains.
- **Risks:** Wrong parent domain links can misrepresent socket/cluster layout.
- **Study notes:** Build node graph and compare with `.topology` variant.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/PPTT.topology`
- **Purpose:** Large PPTT fixture for explicit multi-level CPU topology.
- **Important symbols/config:** Rich processor and cache node hierarchy (many offsets/flags present).
- **Dependencies:** Must match `DSDT.topology` and `APIC.topology`.
- **Integration role:** Regression coverage for complex topology generation.
- **Risks:** Hard-to-review binary; subtle hierarchy regression likely.
- **Study notes:** Decompile and document node index -> CPU UID mapping.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SLIT.memhp`
- **Purpose:** SLIT fixture for memory-hotplug NUMA distances.
- **Important symbols/config:** 2-node distance matrix (values resemble local/remote asymmetry).
- **Dependencies:** Works with `SRAT.memhp` and HMAT/NUMA consumers.
- **Integration role:** Provides NUMA distance behavior for guest allocator policies.
- **Risks:** Inconsistent node count with SRAT invalidates matrix.
- **Study notes:** Verify matrix dimensions exactly equal SRAT proximity-domain count.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SPCR`
- **Purpose:** Serial Port Console Redirection table fixture.
- **Important symbols/config:** UART descriptor for console (matching `COM0`/DBG2).
- **Dependencies:** Related to `DBG2` and DSDT serial device resources.
- **Integration role:** Enables early boot console selection in OS.
- **Risks:** Mismatch in baud/interface type/IRQ causes missing early console logs.
- **Study notes:** Check interface type and GAS against DBG2.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SRAT.acpihmatvirt`
- **Purpose:** SRAT for HMAT-enabled NUMA topology.
- **Important symbols/config:** Multiple CPU affinity entries and multiple memory affinity entries (several proximity domains).
- **Dependencies:** Must align with `HMAT.acpihmatvirt`, `PPTT.acpihmatvirt`, `APIC.acpihmatvirt`.
- **Integration role:** Primary NUMA ownership map for CPUs/memory.
- **Risks:** Domain-ID mismatch causes HMAT to be ignored or misapplied.
- **Study notes:** Extract all PXM/domain IDs and cross-check HMAT matrices.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SRAT.memhp`
- **Purpose:** SRAT for memory-hotplug/NVDIMM test configuration.
- **Important symbols/config:** CPU affinity plus memory ranges including hotpluggable/non-volatile flags (inferred from distinct memory entries).
- **Dependencies:** Coupled with `DSDT.memhp`, `NFIT.memhp`, `SLIT.memhp`.
- **Integration role:** Defines runtime-addable memory domain relationships.
- **Risks:** Incorrect hotpluggable bit/length can break memory add/remove workflows.
- **Study notes:** Decode memory affinity flags carefully (enabled/hotpluggable/non-volatile).

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SRAT.numamem`
- **Purpose:** Minimal SRAT for basic NUMA memory exposure case.
- **Important symbols/config:** One CPU affinity and one memory affinity region pattern.
- **Dependencies:** Used with non-hotplug NUMA memory tests.
- **Integration role:** Baseline NUMA-memory ACPI behavior check.
- **Risks:** Too-minimal fixture may miss multi-domain regressions.
- **Study notes:** Treat as control sample when debugging larger SRAT variants.

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/SSDT.memhp`
- **Purpose:** Supplemental AML table for NVDIMM control in memhp scenario.
- **Important symbols/config:** Defines `NVDR` device and `NV00..NV02`, methods like `_LSI`, `_LSR`, `_LSW`, `_FIT`, `_DSM`, shared helper `NCAL`, operation regions/buffers.
- **Dependencies:** Strongly tied to `NFIT.memhp` handles/layout and `DSDT.memhp` memory-hotplug event flow.
- **Integration role:** Guest interface for NVDIMM label/storage commands and status transitions.
- **Risks:** Complex method protocol/UUID dispatch can silently regress with bytecode changes.
- **Study notes:** Decompile and document method call contract (`FUNC`, args, returned status/data).

### `sources/virtualization-containers/qemu/tests/data/acpi/aarch64/virt/VIOT`
- **Purpose:** Virtual I/O Translation Table fixture.
- **Important symbols/config:** Contains VIOMMU/node descriptors and endpoint mapping entries (small table).
- **Dependencies:** Used with `DSDT.viot` and virtio-iommu style device topology.
- **Integration role:** Tests guest discovery of virtual DMA translation domains.
- **Risks:** Endpoint scope mismatch can leave devices untranslated or over-translated.
- **Study notes:** Decode node types and verify endpoint identifiers against PCI/virtio objects.

