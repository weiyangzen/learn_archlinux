# Research: sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.acpihmat

Source group: `group-036807-e0e9e4f87848`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/APIC`
- **Purpose & role:** Baseline MADT/APIC table for the `pc` ACPI test corpus; provides interrupt-controller topology used by the base DSDT/FADT set.
- **Key config/deps:** `APIC`, rev `3`, len `120`, OEM `BOCHS/BXPC`; consumed with `DSDT`, `FACP`, and CPU affinity tables (`SRAT*` when present).
- **Risks/study notes:** Raw binary only here (no local disassembler), so entry-level details (LAPIC/IOAPIC records) should be decoded before changing topology tests.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/APIC.acpihmat`
- **Purpose & role:** MADT variant for the HMAT scenario (`acpihmat` suite).
- **Key config/deps:** rev `3`, len `128` (larger than base), expected to align CPU IDs with `SRAT.acpihmat` + `HMAT.acpihmat`.
- **Risks/study notes:** Any APIC-ID drift vs SRAT/HMAT initiator mappings can invalidate NUMA/HMAT tests.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/APIC.cphp`
- **Purpose & role:** MADT variant for CPU hotplug-oriented scenario (`cphp`).
- **Key config/deps:** rev `3`, len `160` (largest APIC variant here), consistent with extra processor-related entries.
- **Risks/study notes:** Must stay synchronized with `DSDT.cphp` CPU objects (`C000..C005`-style namespace) and `SRAT.cphp`.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/APIC.dimmpxm`
- **Purpose & role:** MADT for DIMM/PXM scenario (`dimmpxm`) combining CPU/memory locality tests.
- **Key config/deps:** rev `3`, len `144`; paired with `SRAT.dimmpxm`, `NFIT.dimmpxm`, `SSDT.dimmpxm`, and `DSDT.dimmpxm`.
- **Risks/study notes:** Mismatch between APIC processor IDs and proximity-domain modeling causes subtle NUMA/NVDIMM regressions.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT`
- **Purpose & role:** Baseline AML namespace for QEMU `pc`; defines PCI root, IRQ routing, hotplug control, legacy devices, power states.
- **Key config/deps:** Contains `PCI0`, `_PRT`, `LNKA/LNKB/LNKC/LNKD`, `HPET`, `_GPE`, `PRES` hotplug control block, many slot devices `S18_..SF8_`, and `FWCF` (`_HID "QEMU0002"` fw_cfg node).
- **Risks/study notes:** Dense control-method state machine (`CPLK/BLCK`, `CSTA/CSCN/CEJ0/COST`) is brittle; this is the anchor for most variant DSDTs.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.acpierst`
- **Purpose & role:** DSDT variant used with ACPI ERST test path.
- **Key config/deps:** Very close to baseline DSDT (same core PCI/hotplug skeleton), paired with `ERST.acpierst`.
- **Risks/study notes:** Because diff is mostly binary-level and small, review with AML diff tooling before edits to avoid collateral behavior changes.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.acpihmat`
- **Purpose & role:** DSDT for HMAT-enabled topology tests.
- **Key config/deps:** Adds memory-hotplug namespace and NUMA hooks (`MHPD`, `HPMR`, `MP00/MP01`, `_PXM`), while keeping base PCI/hotplug logic.
- **Risks/study notes:** Must be consistent with `HMAT.acpihmat` and `SRAT.acpihmat`; cross-table coherence is the main failure mode.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.bridge`
- **Purpose & role:** DSDT variant stressing PCI bridge-level hotplug/event routing.
- **Key config/deps:** Much larger AML (`len 15469`), extra slot/object wiring around `S00_/S08_/S10_/S18_` paths and `PCNT` handlers.
- **Risks/study notes:** Bridge/root event propagation is easy to break; validate `_E01`/GPE-driven notifications end-to-end.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.cphp`
- **Purpose & role:** CPU hotplug-focused DSDT variant.
- **Key config/deps:** Includes additional CPU objects (`C000..C005`), `_MAT/_OST/_EJ0/_PXM` patterns, and standard `PRES` control methods.
- **Risks/study notes:** CPU count/proximity edits require synchronized updates in `APIC.cphp`, `SRAT.cphp`, and `SLIT.cphp`.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.dimmpxm`
- **Purpose & role:** Combined DIMM hotplug + proximity-domain/NVDIMM scenario.
- **Key config/deps:** Includes memory-hotplug machinery (`MHPD/HPMR`, `MP00..`), `_PXM` usage, and NVDIMM-related pieces (`NVDR`/NVDIMM adjunct tables).
- **Risks/study notes:** Highest coupling set: `DSDT.dimmpxm` + `SRAT.dimmpxm` + `NFIT.dimmpxm` + `SSDT.dimmpxm`.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.hpbridge`
- **Purpose & role:** Bridge-hotplug variant (different from full `bridge` topology stress case).
- **Key config/deps:** Keeps core `PRES` logic but modifies active slot topology (notably around `S08_/S10_/S20_` family).
- **Risks/study notes:** Name similarity with `DSDT.bridge`/`DSDT.hpbrroot` is a maintenance trap; keep scenario intent documented externally.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.hpbrroot`
- **Purpose & role:** Reduced/targeted hotplug-at-bridge-root scenario.
- **Key config/deps:** Significantly shorter DSDT (`len 5087`), focused subset of hotplug-capable slots and `_DSM`/`EDSM` paths.
- **Risks/study notes:** Minimal table means missing baseline objects may be intentional; don’t “normalize” to base DSDT accidentally.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.ipmikcs`
- **Purpose & role:** Baseline DSDT plus IPMI KCS exposure test.
- **Key config/deps:** Adds `MI1_` device with `_STR "ipmi_kcs"`, `_IFT`, `_SRV`, and KCS I/O resources.
- **Risks/study notes:** OS driver binding depends on exact HID/STR/resource tuple; small AML edits can make KCS undiscoverable.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.memhp`
- **Purpose & role:** Memory hotplug-focused DSDT.
- **Key config/deps:** Includes `MHPD/HPMR`, DIMM devices (`MP00+`), memory _OST/_EJ0/_CRS methods, and `_PXM` handling.
- **Risks/study notes:** Works as a companion to `SRAT.memhp` and `SLIT.memhp`; memory range math bugs here are hard to diagnose from guest side.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.nohpet`
- **Purpose & role:** Baseline-like DSDT with HPET device definition removed.
- **Key config/deps:** Retains PCI/hotplug stacks; omits `HPET` namespace object.
- **Risks/study notes:** Good negative test for timer fallback paths; ensure `HPET` table absence/presence is aligned across corpus.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.numamem`
- **Purpose & role:** NUMA-memory locality scenario without full memory-hotplug machinery.
- **Key config/deps:** Contains `_PXM`-annotated CPU/memory objects but lacks `MHPD/HPMR` block found in memhp/dimmpxm.
- **Risks/study notes:** Easy to conflate with `memhp`; this variant tests NUMA description more than dynamic insertion/removal flow.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/DSDT.roothp`
- **Purpose & role:** Root-complex hotplug-heavy variant.
- **Key config/deps:** Extended slot namespace and `PCNT` propagation methods for root-port style notifications.
- **Risks/study notes:** Event fan-out and slot numbering consistency are key; regressions often show as missing eject notifications.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/ERST.acpierst`
- **Purpose & role:** Error Record Serialization Table for APEI/ERST test coverage.
- **Key config/deps:** `ERST`, rev `1`, len `912`; contains serialized instruction entries for read/write/clear/status operations.
- **Risks/study notes:** Binary opcode table is opaque without decode; verify action sequencing with ACPICA tools before modifying.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/FACP`
- **Purpose & role:** Baseline FADT/FACP fixed-platform ACPI descriptor.
- **Key config/deps:** `FACP`, rev `1`, len `116`; defines PM profile/blocks/flags used by OSPM.
- **Risks/study notes:** Rev1-era layout requires careful field interpretation; mistakes can break sleep/timer/SCI behavior broadly.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/FACP.nosmm`
- **Purpose & role:** FADT variant representing “no SMM-managed ACPI enable” setup.
- **Key config/deps:** Same length/revision as baseline; scenario name and byte differences indicate SMM-related control fields are altered/neutralized.
- **Risks/study notes:** Guest ACPI enable paths differ when SMI_CMD semantics are absent; keep in sync with intended firmware mode tests.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/FACS`
- **Purpose & role:** Firmware ACPI Control Structure (global lock/wake vectors).
- **Key config/deps:** `FACS`, len `64`; companion to FADT (`FACS` pointer fields).
- **Risks/study notes:** Although static-looking, wake-vector/global-lock fields are runtime critical for legacy sleep flows.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/HMAT.acpihmat`
- **Purpose & role:** HMAT table for heterogeneous memory performance/topology exposure.
- **Key config/deps:** `HMAT`, rev `2`, len `280`; supplies initiator/target and performance attributes consumed with `SRAT.acpihmat`.
- **Risks/study notes:** HMAT is only meaningful with coherent proximity domains; mismatched domain IDs produce misleading NUMA policy in guest.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/HPET`
- **Purpose & role:** HPET descriptor table for high-precision timer device discovery.
- **Key config/deps:** `HPET`, rev `1`, len `56`; paired with `DSDT` HPET device node (except `nohpet` variant).
- **Risks/study notes:** Table/node inconsistency (HPET table present but DSDT node absent, or vice versa) can create guest timer quirks.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/NFIT.dimmpxm`
- **Purpose & role:** NVDIMM Firmware Interface Table for `dimmpxm` scenario.
- **Key config/deps:** `NFIT`, rev `1`, len `240`; expected to describe SPA range + NVDIMM region/control structures.
- **Risks/study notes:** Must align with `SSDT.dimmpxm` NVDIMM control methods and DIMM proximity data in `SRAT.dimmpxm`.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SLIT.cphp`
- **Purpose & role:** NUMA distance matrix for CPU-hotplug topology tests.
- **Key config/deps:** `SLIT`, rev `1`, len `48`; 2-domain matrix appears to encode local `0x0A` and remote `0x15` distance.
- **Risks/study notes:** Distances are small but policy-sensitive; inconsistency with SRAT domains invalidates scheduler/mempolicy expectations.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SLIT.memhp`
- **Purpose & role:** NUMA distance matrix for memory-hotplug scenario.
- **Key config/deps:** Same shape/size as `SLIT.cphp` (`len 48`, 2-domain distance matrix).
- **Risks/study notes:** Keep domain ordering identical to `SRAT.memhp`; swapped domain indices silently skew guest NUMA decisions.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.acpihmat`
- **Purpose & role:** System Resource Affinity Table for HMAT scenario.
- **Key config/deps:** `SRAT`, rev `1`, len `280`; provides CPU/memory proximity records used by `HMAT.acpihmat`.
- **Risks/study notes:** SRAT/HMAT coherence is mandatory; wrong proximity IDs break HMAT interpretability.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.cphp`
- **Purpose & role:** SRAT for CPU-hotplug scenario.
- **Key config/deps:** `len 304`; expanded processor affinity entries corresponding to extra hotpluggable CPUs in `DSDT.cphp`.
- **Risks/study notes:** CPU affinity entry count must track APIC and DSDT CPU namespace exactly.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.dimmpxm`
- **Purpose & role:** Rich SRAT for DIMM/PXM + NVDIMM test topology.
- **Key config/deps:** Largest SRAT here (`len 392`), includes multiple processor and memory affinities with varied proximity domains.
- **Risks/study notes:** High complexity increases drift risk against `DSDT.dimmpxm`, `NFIT.dimmpxm`, `SSDT.dimmpxm`.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.memhp`
- **Purpose & role:** SRAT backing memory-hotplug scenario.
- **Key config/deps:** `len 264`; includes memory affinity data for hotpluggable memory devices.
- **Risks/study notes:** Memory ranges/domains must match `DSDT.memhp` dynamic resource methods to avoid guest-visible contradictions.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SRAT.numamem`
- **Purpose & role:** SRAT for NUMA-memory (non-memhp) scenario.
- **Key config/deps:** `len 224`; focused affinity set for static NUMA memory modeling.
- **Risks/study notes:** Similar naming to `memhp` but different intent; keep scenario boundaries clear in test docs.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/SSDT.dimmpxm`
- **Purpose & role:** NVDIMM-focused SSDT augmenting base DSDT in `dimmpxm`.
- **Key config/deps:** OEM table ID `NVDIMM`; key AML symbols include `ACPI0012`, `NCAL`, `NTFI`, `_FIT`, `NV00/NV01/NV02`, `_LSI/_LSR/_LSW`, `_DSM`.
- **Risks/study notes:** This is method-heavy AML with firmware-interface protocol logic; any edit should be validated via AML decompile + functional NVDIMM guest tests.

### FILE: `sources/virtualization-containers/qemu/tests/data/acpi/x86/pc/WAET`
- **Purpose & role:** Windows ACPI Emulated Devices Table used by virtual-machine compatibility paths.
- **Key config/deps:** `WAET`, rev `1`, len `40`; carries WAET emulation flags consumed mostly by Windows guests.
- **Risks/study notes:** Flag semantics are bit-level; wrong values can force unnecessary emulation workarounds or incorrect fast-path assumptions.

**Cross-cutting note:** These artifacts are binary ACPI tables/AML snapshots. In this environment, `iasl/acpixtract` were unavailable, so fine-grained opcode/record decoding should be a follow-up step before any refactor.

