# Research: sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.acpihmat-noinitiator

Source group: `group-036808-b21c213f3deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC`
- **Purpose:** Golden MADT (`APIC`) blob for baseline q35 ACPI tests.
- **Symbols/config:** Signature `APIC`, OEM `BOCHS/BXPC`; contains LAPIC/IOAPIC interrupt topology records.
- **Dependencies/integration:** Consumed by QEMU ACPI regression tests that compare generated firmware tables byte-for-byte.
- **Risks/study notes:** Binary-only view limits field decoding; use `acpixtract` + `iasl -d` to map each subtable/flag.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.acpihmat`
- **Purpose:** MADT variant aligned with HMAT-enabled topology tests.
- **Symbols/config:** Same APIC header family, with altered processor/affinity-related entry set versus baseline.
- **Dependencies/integration:** Paired with HMAT-related DSDT/SRAT expectations in ACPI test matrix.
- **Risks/study notes:** Easy to break cross-table consistency (MADT/SRAT/HMAT); validate as a set, not per-file.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.acpihmat-generic-x`
- **Purpose:** HMAT “generic-port/extended” scenario MADT snapshot.
- **Symbols/config:** APIC entries differ from plain `acpihmat`, reflecting another initiator/target model.
- **Dependencies/integration:** Supports tests where generic port affinity objects are exposed in companion tables.
- **Risks/study notes:** Entry deltas are subtle in raw bytes; disassemble both variants and diff decoded structs.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.acpihmat-noinitiator`
- **Purpose:** HMAT case with no explicit initiator mapping in affinity model.
- **Symbols/config:** APIC contains additional/changed CPU records relative to other HMAT variants.
- **Dependencies/integration:** Used with `DSDT.acpihmat-noinitiator` to validate guest behavior on sparse initiator data.
- **Risks/study notes:** Mismatch with HMAT semantics can cause guest NUMA misinterpretation; verify with Linux `numactl -H` / `dmesg`.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.core-count`
- **Purpose:** Stress MADT for larger core-count topology.
- **Symbols/config:** Many processor APIC entries, with non-trivial APIC ID progression.
- **Dependencies/integration:** Paired with `DSDT.core-count` for CPU hotplug/topology AML regression.
- **Risks/study notes:** Off-by-one/core-ID packing regressions are common; decode and check CPU index ↔ APIC ID mapping.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.core-count2`
- **Purpose:** Very large-core-count MADT stress case.
- **Symbols/config:** Dense processor records and extended entries (including x2APIC-style records in blob tail).
- **Dependencies/integration:** Companion to `DSDT.core-count2`; validates high-scale CPU enumeration paths.
- **Risks/study notes:** High risk of guest limits/legacy parser quirks; test with multiple kernels/OS versions.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.cphp`
- **Purpose:** CPU-hotplug-focused MADT variant.
- **Symbols/config:** Processor entries include hotpluggable/offline-state differences from baseline.
- **Dependencies/integration:** Used with `DSDT.cphp` and CPU hotplug control AML methods.
- **Risks/study notes:** Flag mismatches between MADT and AML hotplug state machine can cause non-deterministic CPU visibility.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.dimmpxm`
- **Purpose:** MADT variant for DIMM proximity-domain scenarios.
- **Symbols/config:** CPU/APIC entry set tuned for NUMA/PXM interaction tests.
- **Dependencies/integration:** Companion to `DSDT.dimmpxm` memory-device `_PXM` logic.
- **Risks/study notes:** Validate CPU-to-memory proximity coherence against SRAT/HMAT outputs.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.thread-count`
- **Purpose:** Thread-topology MADT scenario.
- **Symbols/config:** Mixed enabled/disabled processor records represent thread-count skew.
- **Dependencies/integration:** Paired with `DSDT.thread-count` style logic (or equivalent topology expectations).
- **Risks/study notes:** SMT/core/thread interpretation bugs are common; check guest-reported sockets/cores/threads.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.thread-count2`
- **Purpose:** Large-scale thread-topology stress variant.
- **Symbols/config:** Extensive processor list with differing enable-state segments.
- **Dependencies/integration:** Validates parser behavior for high thread counts with partial online sets.
- **Risks/study notes:** Legacy ACPI consumers can mishandle sparse enabled maps; test hotplug transitions explicitly.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.type4-count`
- **Purpose:** MADT count/entry-shape regression focused on alternate processor entry class.
- **Symbols/config:** Processor record mix differs from core/thread variants; includes many high APIC IDs.
- **Dependencies/integration:** Used to lock expected encoding when QEMU changes CPU topology generation.
- **Risks/study notes:** Name suggests specific entry-type accounting; decode subtables before changing generator code.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/APIC.xapic`
- **Purpose:** xAPIC-mode topology snapshot.
- **Symbols/config:** Emphasizes legacy LAPIC-style entry pattern vs x2APIC-centric layouts.
- **Dependencies/integration:** Ensures compatibility paths for guests expecting xAPIC semantics.
- **Risks/study notes:** xAPIC/x2APIC switching bugs can be subtle; validate CPUID, MADT, and guest interrupt init together.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/CEDT.acpihmat-generic-x`
- **Purpose:** Minimal CEDT for generic-x HMAT/CXL-related tests.
- **Symbols/config:** Signature `CEDT`; compact subtable set likely representing host-bridge/window baseline.
- **Dependencies/integration:** Consumed with `DSDT.acpihmat-generic-x` where ACPI0016/0017 objects appear.
- **Risks/study notes:** CEDT/DSDT handle linkage must match; mismatched IDs break CXL discovery.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/CEDT.cxl`
- **Purpose:** Rich CEDT snapshot for CXL-enabled q35.
- **Symbols/config:** Multiple CEDT subtables (host bridge + fixed memory window style records).
- **Dependencies/integration:** Works with `DSDT.cxl` ACPI0016/ACPI0017 devices and CXL OS enumeration.
- **Risks/study notes:** Window/interleave metadata drift can break region assembly; validate with Linux CXL tools.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DMAR.dmar`
- **Purpose:** Golden Intel VT-d DMAR table for q35 IOMMU tests.
- **Symbols/config:** Signature `DMAR`; DRHD/RMRR-like structure bytes present.
- **Dependencies/integration:** Compared by ACPI tests when `intel-iommu`-style config is active.
- **Risks/study notes:** Incorrect DMAR can fail boot or DMA isolation; validate guest IOMMU group behavior.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT`
- **Purpose:** Baseline q35 AML namespace snapshot.
- **Symbols/config:** Core objects/methods: `_SB.PCI0`, `_OSC`, `_PRT`, LNKA-H link devices, GSI devices, hotplug control blocks, HPET/FWCFG paths.
- **Dependencies/integration:** Central ACPI contract for many other table variants; used in byte-compare regression tests.
- **Risks/study notes:** Extremely coupled AML; small generator changes create large binary diffs—use AML disassembly diff, not raw hex diff.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.acpierst`
- **Purpose:** DSDT variant for APEI/ERST-related test scenario.
- **Symbols/config:** Baseline namespace plus ERST-relevant plumbing via firmware/ACPI device paths.
- **Dependencies/integration:** Expected to pair with ERST tables and guest APEI handling tests.
- **Risks/study notes:** Cross-table synchronization (DSDT + ERST/HEST/EINJ family as applicable) is critical.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.acpihmat`
- **Purpose:** HMAT-enabled DSDT variant with memory hotplug + proximity semantics.
- **Symbols/config:** Adds/expands CPU (`C000...`) and memory hotplug (`MHPD/MHPC`, `MPxx`) AML objects and `_PXM` methods.
- **Dependencies/integration:** Must align with SRAT/HMAT/APIC variants for NUMA correctness.
- **Risks/study notes:** `_PXM` and hotplug methods (`_EJ0`, `_OST`, `_CRS`) are high-risk for guest NUMA regressions.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.acpihmat-generic-x`
- **Purpose:** HMAT generic-port extended topology DSDT.
- **Symbols/config:** Notable ACPI0016/ACPI0017 (`CL40`, `CL0C`, `CXLM`) objects and `_OSC/_DSM`-style control paths.
- **Dependencies/integration:** Coupled to `CEDT.acpihmat-generic-x` and generic-port HMAT expectations.
- **Risks/study notes:** Handle/UID mismatches between DSDT objects and CEDT/HMAT records will break guest CXL/NUMA mapping.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.acpihmat-noinitiator`
- **Purpose:** HMAT DSDT where initiator-side modeling is reduced/absent.
- **Symbols/config:** Similar hotplug and NUMA AML framework, but CPU/memory object composition differs from `acpihmat`.
- **Dependencies/integration:** Paired with corresponding APIC/HMAT no-initiator variants.
- **Risks/study notes:** Guests may fallback to generic NUMA heuristics; verify exposed node distances explicitly.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.applesmc`
- **Purpose:** DSDT variant exposing Apple SMC-compatible ACPI device.
- **Symbols/config:** Contains `SMC_` device with I/O resource region in addition to standard q35 namespace.
- **Dependencies/integration:** Used by macOS-oriented VM configurations/tests.
- **Risks/study notes:** SMC placement/resource conflicts can affect guest boot paths; confirm no overlap with legacy ISA resources.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.bridge`
- **Purpose:** PCI bridge hotplug layout variant.
- **Symbols/config:** Expanded downstream bridge slot/device AML, `_SUN/_EJ0/_DSM` patterns for bridge-managed slots.
- **Dependencies/integration:** Exercises bridge-aware ACPI hotplug behavior beyond baseline root-port setup.
- **Risks/study notes:** Hotplug event routing (`_GPE`, dispatch methods) is fragile across bridge trees.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.core-count`
- **Purpose:** DSDT for high core-count topology.
- **Symbols/config:** Large CPU object set (`C000...`) and matching hotplug/status methods.
- **Dependencies/integration:** Must stay consistent with `APIC.core-count` CPU indexing and enable-state expectations.
- **Risks/study notes:** AML size and namespace density increase chance of accidental method/UID drift.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.core-count2`
- **Purpose:** Very-high core-count stress DSDT.
- **Symbols/config:** Massive CPU namespace (including extended IDs), extensive `_MAT/_STA/_OST/_EJ0` patterns.
- **Dependencies/integration:** Companion to `APIC.core-count2`; validates extreme CPU hotplug/topology generation.
- **Risks/study notes:** High risk of guest parser edge cases and firmware table-size regressions.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.cphp`
- **Purpose:** CPU hotplug-focused DSDT profile.
- **Symbols/config:** Emphasizes hotplug control devices (`PRES/PRST` style control block) and CPU object operations.
- **Dependencies/integration:** Works with `APIC.cphp` and cpu-add/remove test flows.
- **Risks/study notes:** Control register protocol changes can silently break hotplug tests without obvious compile failures.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.cxl`
- **Purpose:** CXL-enabled DSDT with host bridge companion devices.
- **Symbols/config:** ACPI0016 (`CLDE`, `CL0C`) and ACPI0017 (`CXLM`) objects, `_OSC` negotiation logic, CXL-related `_CRS` regions.
- **Dependencies/integration:** Coupled with `CEDT.cxl` and CXL PCI topology in q35 machine config.
- **Risks/study notes:** `_OSC` capability masks and bridge resource windows are common incompatibility points.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.dimmpxm`
- **Purpose:** DSDT variant for DIMM-specific proximity domains.
- **Symbols/config:** Memory hotplug objects (`MP00...`) with per-device `_PXM` differentiation.
- **Dependencies/integration:** Paired with `APIC.dimmpxm` and NUMA-aware memory device tests.
- **Risks/study notes:** Incorrect `_PXM` assignment causes wrong memory placement policies in guests.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.ipmibt`
- **Purpose:** Adds IPMI BT interface ACPI exposure.
- **Symbols/config:** `MI1_` device with string `ipmi_bt`, interface type markers (`_IFT/_SRV`) and I/O resources.
- **Dependencies/integration:** Used by IPMI-over-BT guest driver discovery tests.
- **Risks/study notes:** Resource/IRQ assignment must match emulated IPMI backend wiring.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.ipmismbus`
- **Purpose:** Adds IPMI SMBus/SSIF-style ACPI exposure.
- **Symbols/config:** `MI1_` variant with string `ipmi_smbus`, SMBus-flavored resource template.
- **Dependencies/integration:** Paired with q35 IPMI SMBus device configuration.
- **Risks/study notes:** SMBus address/region mismatches can leave device present in ACPI but unusable in guest.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.ivrs`
- **Purpose:** DSDT companion for AMD IOMMU/IVRS test scenario.
- **Symbols/config:** Namespace largely baseline; variant exists to align with IVRS/AMD IOMMU table set.
- **Dependencies/integration:** Used when q35 is configured for AMD virtualization-remapping semantics.
- **Risks/study notes:** Even minimal AML differences matter when test harness expects exact table bundle.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.memhp`
- **Purpose:** Memory-hotplug-centered DSDT profile.
- **Symbols/config:** Rich `MHPD/MHPC/MPxx` device model with `_CRS/_STA/_EJ0/_OST/_PXM`.
- **Dependencies/integration:** Companion to memory device hotplug tests and ACPI notifications (`_E03` path).
- **Risks/study notes:** Ordering/state machine bugs during add/remove are common; test repeated hotplug cycles.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.mmio64`
- **Purpose:** Variant targeting large 64-bit MMIO window and complex bridge layout behavior.
- **Symbols/config:** Expanded bridge tree and `_CRS` footprints consistent with big MMIO64 mappings.
- **Dependencies/integration:** Used with machine configs that alter PCI hole/MMIO64 policy.
- **Risks/study notes:** Resource window overlaps/fragmentation can break passthrough devices unexpectedly.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.multi-bridge`
- **Purpose:** Multi-bridge hotplug namespace stress case.
- **Symbols/config:** Multiple downstream bridge slot objects, extensive `_SUN/_DSM/_EJ0` event routing logic.
- **Dependencies/integration:** Validates hierarchical bridge hotplug event propagation and slot identity.
- **Risks/study notes:** Most fragile area is event fan-out (`DVNT`/`PCNT`) consistency across nested bridges.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.noacpihp`
- **Purpose:** DSDT profile with ACPI hotplug support reduced/disabled.
- **Symbols/config:** Omits major ACPI hotplug control blocks present in baseline.
- **Dependencies/integration:** Ensures q35 behavior under non-ACPI-hotplug mode remains stable.
- **Risks/study notes:** Guests relying on ACPI hotplug methods may not enumerate dynamic changes; expected by design.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.nohpet`
- **Purpose:** DSDT variant with HPET exposure removed.
- **Symbols/config:** Baseline namespace minus (or altered) HPET device/resources.
- **Dependencies/integration:** Matches machine configs with `hpet=off`.
- **Risks/study notes:** Timer fallback behavior differs by guest OS; validate clocksource selection and suspend/resume timing.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.numamem`
- **Purpose:** NUMA-memory-focused DSDT snapshot.
- **Symbols/config:** Includes memory hotplug/PXM constructs tuned for NUMA memory placement tests.
- **Dependencies/integration:** Works with NUMA-related SRAT/HMAT/APIC variant tables.
- **Risks/study notes:** NUMA correctness depends on full-table coherence; don’t update this DSDT alone.

## `sources/virtualization-containers/qemu/tests/data/acpi/x86/q35/DSDT.pvpanic-isa`
- **Purpose:** DSDT variant exposing ISA pvpanic device.
- **Symbols/config:** `PEVT` / `QEMU0001`-style device with I/O resources and simple read/write panic-event methods.
- **Dependencies/integration:** Used to validate guest panic signaling via pvpanic-isa backend.
- **Risks/study notes:** If I/O port/IRQ mapping drifts from device model, guest panic reports disappear silently.

