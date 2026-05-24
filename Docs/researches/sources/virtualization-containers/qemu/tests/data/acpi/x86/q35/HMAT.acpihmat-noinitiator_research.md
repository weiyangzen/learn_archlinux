# Research: sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/HMAT.acpihmat-noinitiator

Source group: `group-036809-e38f03e0322d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `DSDT.thread-count`
- **Purpose:** q35 baseline DSDT variant for CPU/thread topology and hotplug validation.
- **Important symbols/config:** Large `\_SB.PCI0` tree, IRQ link devices (`LNKA`..`LNKH`, `GSI*`), CPU hotplug control (`PRES`, `CPLK`, `CSEL`, `CCMD`, `CDAT`), processor objects `C000`..`C035`, `_EJ0`, `_OST`.
- **Dependencies/integration:** Consumed with matching FADT/FACS/SRAT in ACPI test corpus; OS ACPICA parser and QEMU AML generation paths.
- **Risks:** Binary AML dump is hard to diff; subtle count/off-by-one issues in generated CPU objects can silently regress.
- **Study notes:** Decompile with `iasl -d` and compare against `thread-count2` to isolate topology delta.

### `DSDT.thread-count2`
- **Purpose:** Higher-thread-count counterpart to `thread-count`.
- **Important symbols/config:** Same platform skeleton, but processor namespace extends to `C103` range and includes many `ACPI0007` processor device forms in upper range.
- **Dependencies/integration:** Used with `FACP.thread-count2` and likely `SRAT`/MADT variants to validate large CPU enumeration.
- **Risks:** Mixed processor encodings (`Processor`-style and device-style CPUs) can trigger OS-specific interpretation edge cases.
- **Study notes:** Focus on where `CTFY` builds CPU names and how `_UID/_MAT` increments beyond 0x7f.

### `DSDT.tis.tpm12`
- **Purpose:** q35 DSDT with TIS TPM 1.2 device wiring.
- **Important symbols/config:** `TPM_` device with PNP TPM ID (`PNP0C31` pattern), `TPP*` helper methods, `_DSM` dispatch, MMIO resource near `0xFED4_0000` range.
- **Dependencies/integration:** Paired with `TCPA.tis.tpm12`; exercises firmware/OS TPM1.2 discovery flow.
- **Risks:** `_DSM` function-index behavior is easy to break when changing TPM version gating.
- **Study notes:** Compare against `DSDT.tis.tpm2` for `_HID`, `_STR`, and `_DSM` behavior differences.

### `DSDT.tis.tpm2`
- **Purpose:** q35 DSDT variant for TIS TPM 2.0.
- **Important symbols/config:** `TPM_` uses `MSFT0101`, string `"TPM 2.0 Device"`, same `TPP*`/`_DSM` control surface and MMIO window.
- **Dependencies/integration:** Paired with `TPM2.tis.tpm2` table; validates TPM2 ACPI plumbing.
- **Risks:** Wrong HID or missing TPM2 table causes OS to treat device as unsupported/legacy.
- **Study notes:** Keep TPM2 DSDT + TPM2 table changes synchronized.

### `DSDT.type4-count`
- **Purpose:** CPU topology stress variant oriented to Type 4-like processor object count behavior.
- **Important symbols/config:** Large `\_SB.CPU*` namespace, hotplug methods, many `_MAT/_OST` blocks.
- **Dependencies/integration:** Corresponds to `FACP.type4-count`; validates count and object-shape compatibility.
- **Risks:** AML size/complexity can hide malformed `_MAT` entries.
- **Study notes:** Verify processor UID continuity and whether objects switch to `ACPI0007` at higher IDs.

### `DSDT.viot`
- **Purpose:** q35 DSDT with extra PCI segments/roots for VIOT/IOMMU translation testing.
- **Important symbols/config:** Additional roots `PC10/PC20/PC30`, each with `_BBN`, `_CRS`, `_PRT`; base `PCI0` retained.
- **Dependencies/integration:** Designed to match `VIOT.viot`; ties endpoint BDF ranges to translation entries.
- **Risks:** Segment/bus-number mismatches between DSDT roots and VIOT nodes break DMA remapping tests.
- **Study notes:** Cross-check `_BBN` values (0x10/0x20/0x30 patterns) against VIOT endpoint ranges.

### `DSDT.xapic`
- **Purpose:** q35 DSDT for very large xAPIC CPU topology + hotplug + NUMA hints.
- **Important symbols/config:** Processor namespace extends deep (`C000`..`C11F`), `_PXM` appears on CPU objects, large hotplug control block.
- **Dependencies/integration:** Pairs with `SRAT.xapic` and `FACP.xapic`.
- **Risks:** Large AML namespace can exceed assumptions in parsers/tools.
- **Study notes:** Validate `_PXM` propagation and consistency with SRAT proximity domains.

### `ERST.acpierst`
- **Purpose:** Error Record Serialization Table test fixture.
- **Important symbols/config:** Sequence of ERST instructions/actions (serialize begin/end, read/write/clear, status opcodes) with fixed register descriptors.
- **Dependencies/integration:** Used by APEI/ERST parser tests.
- **Risks:** Binary opcode tables are brittle; single-byte changes alter semantics.
- **Study notes:** Decode with ACPI ERST structure reference before modifying.

### `FACP`
- **Purpose:** Baseline FADT for q35 tests.
- **Important symbols/config:** Signature/revision fields, PM profile, SCI/SMM/PM register blocks, reset info.
- **Dependencies/integration:** Core ACPI table consumed with DSDT/FACS.
- **Risks:** Field offsets vary by revision; manual edits can corrupt interpretation.
- **Study notes:** Treat as packed binary; prefer generator updates over hand edits.

### `FACP.core-count`
- **Purpose:** FADT variant aligned to core-count-focused topology tests.
- **Important symbols/config:** Mostly baseline fields with changed bytes around preferred PM profile/flags region.
- **Dependencies/integration:** Used with DSDT/SRAT core-count scenarios.
- **Risks:** Small binary diffs are easy to misread; ensure intended field mapping.
- **Study notes:** Diff against baseline FACP at known FADT offsets.

### `FACP.core-count2`
- **Purpose:** Second core-count FADT variant (likely larger topology case).
- **Important symbols/config:** Appears effectively identical/similar to `core-count` in this dump.
- **Dependencies/integration:** Companion for `thread-count2`/high-count CPU tables.
- **Risks:** Duplicate fixture drift (same content under different names) can mask missing coverage.
- **Study notes:** Confirm byte-level equality and intended usage in tests.

### `FACP.nosmm`
- **Purpose:** FADT variant with SMM-related fields disabled/zeroed.
- **Important symbols/config:** SMI command and ACPI enable/disable path bytes appear null.
- **Dependencies/integration:** Tests boot paths without SMM-mediated ACPI mode switching.
- **Risks:** Some OS paths assume legacy SMM semantics.
- **Study notes:** Useful to isolate pure hardware-reduced ACPI flows.

### `FACP.slic`
- **Purpose:** FADT crafted to pair with SLIC OEM override tests.
- **Important symbols/config:** OEM ID/table ID intentionally set to `CRASH ME` (fuzz/regression signal).
- **Dependencies/integration:** Consumed with `SLIC.slic`.
- **Risks:** Nonstandard OEM strings can expose parser assumptions.
- **Study notes:** Treat as negative/robustness fixture, not production-like metadata.

### `FACP.thread-count`
- **Purpose:** FADT for `DSDT.thread-count` scenario.
- **Important symbols/config:** Same structural layout as baseline with thread-count-specific flag bytes.
- **Dependencies/integration:** Coupled to high-thread DSDT/SRAT suite.
- **Risks:** Mismatched FADT/DSDT pairs can produce confusing failures.
- **Study notes:** Validate only intended deltas vs baseline.

### `FACP.thread-count2`
- **Purpose:** FADT for `DSDT.thread-count2`.
- **Important symbols/config:** Similar to `thread-count`; likely same flag model for expanded CPU namespace.
- **Dependencies/integration:** Used in highest thread-count tests.
- **Risks:** Redundant variants may hide accidental no-op changes.
- **Study notes:** Confirm whether distinct bytes exist from `thread-count`.

### `FACP.type4-count`
- **Purpose:** FADT companion for `type4-count` topology fixture.
- **Important symbols/config:** Baseline FADT shape with minor field adjustments.
- **Dependencies/integration:** Integrated with `DSDT.type4-count`.
- **Risks:** Hard to attribute failures without decoded field map.
- **Study notes:** Keep one authoritative decoded annotation in repo docs.

### `FACP.xapic`
- **Purpose:** FADT for xAPIC large-CPU topology tests.
- **Important symbols/config:** Similar binary profile to thread/core-count variants.
- **Dependencies/integration:** Used with `DSDT.xapic` and `SRAT.xapic`.
- **Risks:** If MADT/SRAT/DSDT disagree, FADT offers little debugging signal.
- **Study notes:** Validate in full table set, not standalone.

### `FACS`
- **Purpose:** Firmware ACPI Control Structure fixture.
- **Important symbols/config:** Minimal 64-byte structure, mostly zeroed state.
- **Dependencies/integration:** Referenced by FADT firmware_ctrl/X_FIRMWARE_CTRL.
- **Risks:** Corrupt length/alignment breaks ACPI bring-up.
- **Study notes:** Usually static unless global lock/firmware waking vector behavior is under test.

### `HMAT.acpihmat`
- **Purpose:** HMAT baseline for heterogeneous memory attributes.
- **Important symbols/config:** Memory proximity/domain latency-bandwidth structures; initiator/target entries present.
- **Dependencies/integration:** Must align with SRAT domains (`SRAT.acpihmat`).
- **Risks:** Domain ID mismatch invalidates HMAT semantics.
- **Study notes:** Decode with ACPI HMAT parser and map domains to SRAT proximity IDs.

### `HMAT.acpihmat-generic-x`
- **Purpose:** Richer HMAT variant with multiple initiators/targets and matrices.
- **Important symbols/config:** Multiple hierarchy entries and perf matrices (lat/bw value arrays).
- **Dependencies/integration:** Paired with `SRAT.acpihmat-generic-x`.
- **Risks:** Matrix dimensions/order mismatches are common regression source.
- **Study notes:** Verify row/column cardinality against declared initiators/targets.

### `HMAT.acpihmat-noinitiator`
- **Purpose:** HMAT edge-case variant omitting initiator structures.
- **Important symbols/config:** Target/memory-side info only.
- **Dependencies/integration:** Paired with `SRAT.acpihmat-noinitiator`; parser robustness test.
- **Risks:** Some consumers assume at least one initiator and may crash/fallback poorly.
- **Study notes:** Good fixture for graceful-degradation behavior.

### `HPET`
- **Purpose:** High Precision Event Timer table.
- **Important symbols/config:** HPET ID, address block, sequence/min tick/page protection.
- **Dependencies/integration:** Referenced by DSDT HPET device (`PNP0103`).
- **Risks:** Wrong address causes timer init failure.
- **Study notes:** Keep consistent with DSDT `_CRS` for HPET node.

### `IVRS.ivrs`
- **Purpose:** AMD IOMMU IVRS table fixture.
- **Important symbols/config:** IVHD/IVMD-like blocks with device scope/ranges.
- **Dependencies/integration:** Used when testing AMD interrupt/DMA remapping behavior.
- **Risks:** Device ID range mistakes produce silent non-coverage.
- **Study notes:** Decode each IVRS block type before changing.

### `MCFG`
- **Purpose:** PCIe ECAM configuration space descriptor table.
- **Important symbols/config:** ECAM base address and bus-range allocation.
- **Dependencies/integration:** Must match q35 PCI host bridge bus windows.
- **Risks:** Incorrect ECAM base breaks PCI enumeration.
- **Study notes:** Usually stable; changes should be mirrored in machine config tests.

### `NFIT.dimmpxm`
- **Purpose:** NVDIMM NFIT fixture with proximity/domain linkage.
- **Important symbols/config:** SPA range, NVDIMM region mapping, control region, flush hints, UUIDs/handles.
- **Dependencies/integration:** Pairs with `SSDT.dimmpxm` and `SRAT.dimmpxm`.
- **Risks:** Handle/region mismatch across NFIT+SSDT causes broken namespace binding.
- **Study notes:** Track DIMM handle mapping table explicitly.

### `SLIC.slic`
- **Purpose:** SLIC licensing table fixture.
- **Important symbols/config:** OEM fields include `CRASH ME`/`qemu` sentinel values.
- **Dependencies/integration:** Used with `FACP.slic` for OEM table handling tests.
- **Risks:** Nonstandard payload can trigger parser edge paths.
- **Study notes:** Treat as intentional fuzz-like artifact.

### `SLIT.cphp`
- **Purpose:** SLIT for CPU/memory hotplug scenario.
- **Important symbols/config:** 2x2 distance matrix (`10/21` pattern).
- **Dependencies/integration:** Works with SRAT `cphp` domain count.
- **Risks:** Distances inconsistent with SRAT domains reduce NUMA scheduling validity.
- **Study notes:** Keep matrix symmetric and local distance minimal.

### `SLIT.memhp`
- **Purpose:** SLIT for memory hotplug scenario.
- **Important symbols/config:** Same compact 2x2 distance matrix.
- **Dependencies/integration:** Companion to `SRAT.memhp`.
- **Risks:** If domains expand later, this matrix must scale.
- **Study notes:** Verify node count byte matches SRAT domain set.

### `SRAT.acpihmat`
- **Purpose:** SRAT baseline matching HMAT fixture.
- **Important symbols/config:** Processor/local APIC affinity + memory affinity entries with proximity domains.
- **Dependencies/integration:** Couples with `HMAT.acpihmat`.
- **Risks:** Domain mismatch with HMAT invalidates hetero-memory interpretation.
- **Study notes:** Use as canonical domain map when reading HMAT.

### `SRAT.acpihmat-generic-x`
- **Purpose:** Expanded SRAT with multiple initiator/generic-port affinities.
- **Important symbols/config:** Includes newer affinity types (generic initiator / `ACPI0016`-style entry).
- **Dependencies/integration:** Paired with `HMAT.acpihmat-generic-x`.
- **Risks:** New affinity types may be ignored by old parsers.
- **Study notes:** Check revision compatibility in parser tests.

### `SRAT.acpihmat-noinitiator`
- **Purpose:** SRAT variant for HMAT-without-initiator testing.
- **Important symbols/config:** Memory domains present; initiator representation constrained.
- **Dependencies/integration:** Matches `HMAT.acpihmat-noinitiator`.
- **Risks:** Ambiguous initiator ownership across memory domains.
- **Study notes:** Useful for fallback NUMA behavior validation.

### `SRAT.cphp`
- **Purpose:** SRAT for CPU hotplug/topology updates.
- **Important symbols/config:** Multiple processor affinity entries + memory affinity baseline.
- **Dependencies/integration:** With `SLIT.cphp`, `DSDT` hotplug methods.
- **Risks:** Hotplug CPU IDs not represented in SRAT can cause stale NUMA view.
- **Study notes:** Ensure add/remove CPU ranges remain represented.

### `SRAT.dimmpxm`
- **Purpose:** SRAT with DIMM proximity-domain mappings.
- **Important symbols/config:** Extra memory affinity entries and larger domain IDs.
- **Dependencies/integration:** Aligns with `NFIT.dimmpxm` + `SSDT.dimmpxm`.
- **Risks:** DIMM `_PXM` mismatch across tables is high-risk.
- **Study notes:** Validate per-DIMM proximity end-to-end.

### `SRAT.memhp`
- **Purpose:** SRAT for memory hotplug scenario.
- **Important symbols/config:** Minimal CPU + memory affinity set, hotpluggable memory flags likely toggled.
- **Dependencies/integration:** With `SLIT.memhp` and DSDT hotplug control.
- **Risks:** Missing hotplug flag bit can make memory non-removable to OS.
- **Study notes:** Decode memory affinity flags explicitly before edits.

### `SRAT.mmio64`
- **Purpose:** SRAT variant featuring large MMIO64-related memory layout stress.
- **Important symbols/config:** Memory affinity spans include high ranges (64-bit sized/located regions).
- **Dependencies/integration:** Used with q35 MMIO64 placement tests.
- **Risks:** 64-bit base/length parsing bugs in consumers.
- **Study notes:** Confirm endian/width handling in test decoders.

### `SRAT.numamem`
- **Purpose:** NUMA memory-focused SRAT variant.
- **Important symbols/config:** Emphasizes memory domain entries over processor complexity.
- **Dependencies/integration:** NUMA policy tests for memory placement.
- **Risks:** Sparse CPU affinities may expose assumptions in schedulers.
- **Study notes:** Good fixture for memory-only NUMA path checks.

### `SRAT.xapic`
- **Purpose:** Very large SRAT for xAPIC/high-CPU-count systems.
- **Important symbols/config:** Hundreds of processor affinity entries plus memory affinity tail.
- **Dependencies/integration:** Complements `DSDT.xapic`/`FACP.xapic`.
- **Risks:** Table size and entry count can hit parser limits.
- **Study notes:** Validate max-CPU boundary behavior and proximity mapping.

### `SSDT.dimmpxm`
- **Purpose:** Supplemental namespace for NVDIMM devices and PXM-aware methods.
- **Important symbols/config:** `NVDR`, `NV00..NV02`, methods `_LSI/_LSR/_LSW/_FIT`, `NCAL`/`_DSM` calls, memory base symbol `MEMA`.
- **Dependencies/integration:** Tied to `NFIT.dimmpxm` and `SRAT.dimmpxm`.
- **Risks:** Runtime method contracts (`_DSM` function IDs/buffers) are easy to desync from guest driver expectations.
- **Study notes:** Decompile AML and document each method’s input/output buffer format.

### `TCPA.tis.tpm12`
- **Purpose:** Legacy TPM 1.2 TCPA table.
- **Important symbols/config:** Event log area pointer/size fields for TPM1.2.
- **Dependencies/integration:** Used with `DSDT.tis.tpm12`.
- **Risks:** Incorrect log address/length breaks measured boot log parsing.
- **Study notes:** Keep consistent with firmware log buffer placement.

### `TPM2.tis.tpm2`
- **Purpose:** TPM2 ACPI table for TPM 2.0 event log/control metadata.
- **Important symbols/config:** Control area/log area pointers and start method fields.
- **Dependencies/integration:** Used with `DSDT.tis.tpm2`.
- **Risks:** Wrong start method or bad physical addresses prevents TPM2 init.
- **Study notes:** Validate against TCG ACPI TPM2 spec field layout.

### `VIOT.viot`
- **Purpose:** Virtual I/O Translation table fixture.
- **Important symbols/config:** VIOT header + node list (IOMMU and endpoint/PCI range mappings).
- **Dependencies/integration:** Must align with extra PCI roots in `DSDT.viot`.
- **Risks:** Endpoint range mismatches silently disable translation coverage.
- **Study notes:** Map each VIOT node to DSDT root/segment and bus windows.

### `WAET`
- **Purpose:** Windows ACPI Emulated Devices Table.
- **Important symbols/config:** Simple feature flags (RTC/PM timer behavior hints to Windows).
- **Dependencies/integration:** Optional, but influences guest OS timekeeping expectations.
- **Risks:** Incorrect flags can cause clock/timer quirks in Windows guests.
- **Study notes:** Usually stable; adjust only with clear OS-behavior evidence.

