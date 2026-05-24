# Research: sources/base-system/pciutils/tests/tree-fujitsu-p8010

Source group: `group-004323-4f566b4b6ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/pciutils/tests/pri-pasid`
- **Purpose:** Test fixture for decoding advanced PCIe address-translation features on a real Intel accelerator endpoint (`8086:0b25`, driver `idxd`), especially `ATS`, `PASID`, and `PRI`.
- **Important symbols/configuration:** Verbose capability decode plus full 4KB config dump; key extended caps at `0x220` (ATS), `0x230` (PASID), `0x240` (PRI). `PASIDCtl Enable+ Priv+`, `ATSCtl Enable+`, while `PRICtl Enable-` and `PRISta Stopped+`.
- **Dependencies:** pciutils extended-cap parser logic, PCIe capability ID mapping, and stable `lspci -vv` formatting.
- **Integration role:** Validates that pciutils can parse and print mixed state correctly (PASID/ATS enabled while PRI disabled/stopped), and correlate textual decode with raw bytes.
- **Risks:** Easy to regress bitfield interpretation for PASID/PRI status/control fields; large mostly-zero 4KB dump can hide offset mistakes if parser assumes only 256-byte config space.
- **Study notes:** Use this file to cross-check each decoded line against raw words at `0x220/0x230/0x240`; it is a high-signal fixture for modern IOMMU-facing PCIe features.

### `sources/base-system/pciutils/tests/tree-fsl-p2020`
- **Purpose:** Topology/tree fixture from a Freescale P2020 platform with multiple PCI domains and repeated bridge patterns.
- **Important symbols/configuration:** Multiple `P2020E [1957:0070]` bridges across domains `0000`, `0001`, `0002`, with different downstream endpoints (QCA986x/QCA988x, AR93xx, TI TUSB73x0 xHCI). Includes long raw config spaces for bridges/endpoints.
- **Dependencies:** pciutils tree rendering (`lspci -t`/related), domain-aware bus numbering, class/vendor name resolution from `pci.ids`.
- **Integration role:** Exercises multi-domain tree construction, repeated bridge-device templates, and mixed endpoint classes in one fixture.
- **Risks:** Tree code can mis-handle domain boundaries or collapse similar bridge nodes; vendor/device naming drift in `pci.ids` may change expected text if tests are strict.
- **Study notes:** Focus on parent-child mapping per domain (`04:00.0->05:00.0`, `02:00.0->03:00.0`, `00:00.0->01:00.0`) and ensure tree output preserves domain prefixes.

### `sources/base-system/pciutils/tests/tree-fujitsu-p8010`
- **Purpose:** Large real-world laptop topology fixture (Intel PM965/ICH8M era) for stress-testing tree and decode behavior on mixed legacy + PCIe hardware.
- **Important symbols/configuration:** Dense set of host bridge, integrated graphics, many ICH8 USB/EHCI/UHCI functions, HDA, PCIe root ports, SATA AHCI, SMBus, Marvell GbE, Intel Wi-Fi, O2Micro CardBus/SD/1394, and legacy CardBus wireless.
- **Dependencies:** pciutils bridge-walk logic, multifunction device handling, legacy PCI bridge handling, class decoding, and subsystem/vendor lookup.
- **Integration role:** Serves as a broad compatibility corpus for older platforms with complex branching and heterogeneous buses/devices.
- **Risks:** Legacy naming/format differences can break brittle golden outputs; duplicated/extended dump blocks can expose assumptions about config-space size and alignment.
- **Study notes:** Good reference for testing mixed bridge types (`PCIe`, `PCI`, `CardBus`) and confirming that downstream devices on buses like `04`, `14`, `1c`, `1d` are attached correctly.

### `sources/base-system/pciutils/tests/tree-fujitsu-p8010` (same file, later device blocks in manifest chunk)
- **Purpose:** Continuation of the same Fujitsu fixture with deeper endpoint dumps and repeated extended regions.
- **Important symbols/configuration:** Repeated raw blocks for devices like Marvell NIC and Intel wireless, plus extensive zero-filled ranges up to high offsets.
- **Dependencies:** Same as above, plus parser resilience for long/partially repetitive raw dumps.
- **Integration role:** Reinforces regression coverage for tools that read, truncate, or pretty-print extended config space.
- **Risks:** Tools that assume short config headers may silently ignore meaningful extended-cap bytes; repetition can mask accidental offset shifts.
- **Study notes:** When reviewing parser changes, compare decoded capabilities against both the first 256 bytes and the mirrored/extended regions to catch boundary bugs.

