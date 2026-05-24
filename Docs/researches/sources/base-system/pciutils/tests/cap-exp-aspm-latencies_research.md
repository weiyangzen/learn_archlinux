# Research: sources/base-system/pciutils/tests/cap-exp-aspm-latencies

Source group: `group-004321-4b70318f7cbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/pciutils/tests/cap-ea-1`
- **Purpose:** Fixture for decoding Enhanced Allocation (EA) on a PCIe NIC with SR-IOV/ARI/MSI-X present.
- **Important symbols/config:** EA at `0x98` with 4 entries maps `BAR0`, `BAR4`, `VF-BAR0`, `VF-BAR4`; SR-IOV at `0x180` shows `128` VFs; MSI-X table/PBA in `BAR4`.
- **Dependencies:** PCIe capability decoders (Express, EA, SR-IOV, ARI, MSI-X), plus config-space hex dump parsing up to extended region.
- **Integration role:** Regression baseline for correct textual rendering of EA entry semantics (`Base`, `MaxOffset`, BAR equivalence, VF properties).
- **Risks:** Easy to regress offset math or 64-bit address formatting; large mostly-zero dump can hide off-by-one parser bugs.
- **Study notes:** Correlate EA text with raw bytes around `0x98–0xe8` and SR-IOV around `0x180–0x1a0`.

## FILE: `sources/base-system/pciutils/tests/cap-exp-aspm-latencies`
- **Purpose:** Root-port fixture focused on ASPM/L1 latency reporting and L1 PM Substates formatting.
- **Important symbols/config:** `LnkCap` advertises ASPM L1 and `L1 <16us`; ext cap `0x200` shows `PortCommonModeRestoreTime=40us`, `PortTPowerOnTime=10us`, and control thresholds.
- **Dependencies:** PCIe Express root-port decode, AER/ACS/L1SS decoders, and unit formatting (`ns/us`).
- **Integration role:** Validates latency-related output strings and interaction between `LnkCap`, `LnkCtl`, and `L1SubCtl*`.
- **Risks:** Unit conversion and label wording drift can break expected output even when raw bytes are unchanged.
- **Study notes:** Compare with `cap-exp-dev2` for subtle naming/field differences in the same hardware family.

## FILE: `sources/base-system/pciutils/tests/cap-exp-dev2`
- **Purpose:** Fixture for expanded PCIe Device Capabilities 2/Control 2 rendering on a root port.
- **Important symbols/config:** Rich `DevCap2` flags (`10BitTag*`, `EETLPPrefix`, `ARIFwd`, `AtomicOpsCap`) plus `Secondary PCI Express` at `0x220`.
- **Dependencies:** Decoder coverage for newer PCIe fields beyond minimal DevCap2 set.
- **Integration role:** Regression for verbose `DevCap2`/`DevCtl2` print path and downgraded link-status wording (`Speed 5GT/s (downgraded)`).
- **Risks:** Field-name churn across PCIe revisions can cause output mismatches; easy to conflate root-port vs endpoint semantics.
- **Study notes:** Byte-level compare with `cap-exp-aspm-latencies`; they are similar captures with slightly different decoded emphasis.

## FILE: `sources/base-system/pciutils/tests/cap-exp-lnkcap2`
- **Purpose:** Multi-device fixture stressing `LnkCap2/LnkSta2` and equalization output across different device types.
- **Important symbols/config:** Contains multiple functions (Intel root port, NVIDIA endpoint, Thunderbolt bridge/NHI) with varied speeds, widths, de-emphasis, and equalization states.
- **Dependencies:** Correct per-function parsing in one file and robust PCIe link capability/status decoders.
- **Integration role:** Cross-checks that `Supported Link Speeds`, target speed, and equalization fields are rendered consistently across ports/endpoints.
- **Risks:** Multi-device fixture can mask parser state bleed between devices if reset logic is wrong.
- **Study notes:** Track each BDF block separately; this file is not a single-device baseline.

## FILE: `sources/base-system/pciutils/tests/cap-exp-rev-slot`
- **Purpose:** Tests PCIe capability display for a bridge reporting `Slot-` and inactive/unknown link state.
- **Important symbols/config:** Express capability at `0x40` labeled `PCI/PCI-X to PCI-Express Bridge (Slot-)`; `LnkCap/LnkSta` show `Speed unknown`, `Width x0`.
- **Dependencies:** Bridge-type classification and handling of “no active link” values.
- **Integration role:** Ensures output remains sane for partially initialized or disconnected links.
- **Risks:** Tools may over-assume active link semantics and print misleading defaults.
- **Study notes:** Useful negative case to validate unknown-speed/width formatting paths.

## FILE: `sources/base-system/pciutils/tests/cap-flit-log`
- **Purpose:** Fixture for PCIe flit-era diagnostics: Flit Logging and Flit Error Injection capabilities.
- **Important symbols/config:** Extended caps at `0x458` (Flit Logging) and `0x4a8` (Flit Error Injection), plus counters/control blocks and lane-wise measurement registers.
- **Dependencies:** Newer PCIe capability-ID decoding plus long structured subfield formatting.
- **Integration role:** Regression for complex multi-line capability decodes that are mostly zero/default but structurally rich.
- **Risks:** High chance of parser/format regressions due many bitfields and repeated lane counters.
- **Study notes:** Verify capability pointer chain and that logging/injection sections remain aligned and complete.

## FILE: `sources/base-system/pciutils/tests/cap-flitmode`
- **Purpose:** Endpoint fixture targeting flit-related PCIe link status/control presentation on an NVMe-like mock device.
- **Important symbols/config:** Express v2 block includes modern `LnkCap2/LnkSta2` equalization fields; also includes AER, Secondary PCIe, LTR, and L1 PM Substates.
- **Dependencies:** PCIe link-state decode paths and extended-cap chain walking across many caps.
- **Integration role:** Baseline for modern endpoint capability mix with driver-bound context (`nvme`) and large 4KB config dump.
- **Risks:** Similar-looking fixtures (`cap-dev3`/`cap-flitmode`) can cause confusion in test coverage; subtle wording regressions likely.
- **Study notes:** Focus on link-mode/equalization lines and extended-cap offsets around `0x158+`/`0x178+`/`0x180+`.

## FILE: `sources/base-system/pciutils/tests/cap-ht`
- **Purpose:** HyperTransport decoding fixture covering multiple HT capability variants and two AMD host-bridge functions.
- **Important symbols/config:** HT blocks include MSI Mapping, Slave/Primary Interface, Host/Secondary Interface, Retry Mode, UnitID Clumping, frequency capability matrices.
- **Dependencies:** Non-PCIe capability decoder paths for legacy/AMD HT structures.
- **Integration role:** Protects old-but-critical HT display logic from regressions while PCIe features evolve.
- **Risks:** HT bitfield semantics are niche and easy to break unnoticed; duplicated interface blocks require consistent formatting.
- **Study notes:** Compare `00:00.0` vs `00:18.0` to understand host-bridge-side HT topology representation.

## FILE: `sources/base-system/pciutils/tests/cap-ide`
- **Purpose:** Exercises Integrity and Data Encryption (IDE), PASID/ATS/PRI-adjacent modern capabilities, and high-speed link reporting.
- **Important symbols/config:** IDE at `0x830` with selective stream details, DOE at `0xe00`, SR-IOV/ARI, 32GT/s link info, lane margining, physical-layer 16/32 GT/s caps.
- **Dependencies:** Extensive extended-capability ID table and decoders for modern PCIe security/virtualization features.
- **Integration role:** High-coverage fixture for “new capability soup” on one device; good for chain traversal and advanced field formatting.
- **Risks:** Unknown/partially documented capabilities (`<?>`) and long chains increase chance of decode gaps or ordering bugs.
- **Study notes:** Validate pointer progression and ensure IDE selective entries print deterministically.

## FILE: `sources/base-system/pciutils/tests/cap-l1-pm`
- **Purpose:** Endpoint fixture centered on L1 PM Substates + LTR in a realistic Wi-Fi device profile.
- **Important symbols/config:** L1SS at `0x154`, LTR at `0x14c`, ASPM L1 enabled, plus standard AER/PCIe endpoint fields.
- **Dependencies:** Accurate L1SS capability/control decoding and latency threshold formatting.
- **Integration role:** Practical regression case for client-platform power-management capability output.
- **Risks:** Small differences in `T_CommonMode`, `T_PwrOn`, and threshold units can silently alter interpretation.
- **Study notes:** Use as a compact reference for endpoint-side L1SS enablement semantics.

## FILE: `sources/base-system/pciutils/tests/cap-multicast`
- **Purpose:** Raw-config-heavy fixture for multicast-related extended capability decoding on a PCIe bridge.
- **Important symbols/config:** Minimal textual decode plus dense raw bytes; extended-cap chain includes ID patterns around `0x100+` and later blocks intended for multicast path validation.
- **Dependencies:** Robust raw config parser and multicast capability decoder path.
- **Integration role:** Catches cases where only raw bytes reveal capability presence and decoder must infer/format correctly.
- **Risks:** Sparse human-readable header makes failures hard to localize without byte-offset analysis.
- **Study notes:** Start from capability pointers in raw dump (`0x100` region onward) to confirm multicast structure boundaries.

## FILE: `sources/base-system/pciutils/tests/cap-pasid-pri`
- **Purpose:** Validates PASID + ATS + PRI decoding on an integrated GPU endpoint.
- **Important symbols/config:** PASID cap (`Exec+`, width `14`) enabled; ATS enabled; PRI present but disabled with large request capacity.
- **Dependencies:** Decoders for the PASID/ATS/PRI trio and correct interaction/state presentation.
- **Integration role:** Regression baseline for IOMMU-facing features common in modern integrated graphics.
- **Risks:** Misreporting enable vs capability bits is easy and materially changes interpretation.
- **Study notes:** Check that PASID/ATS/PRI control/status lines are consistent with raw bytes at `0x100/0x200/0x300`.

## FILE: `sources/base-system/pciutils/tests/cap-pci-af`
- **Purpose:** Legacy PCI Advanced Features (PCI-AF) fixture on a UHCI controller.
- **Important symbols/config:** AF cap at `0x50` with `TP+ FLR+`; control/status shown (`FLR-`, `TP-`).
- **Dependencies:** Standard (non-extended) capability list handling and PCI-AF-specific decoder.
- **Integration role:** Prevents regressions in older capability paths while newer PCIe features dominate development.
- **Risks:** Legacy capabilities can be unintentionally broken by refactors focused on extended caps.
- **Study notes:** Good minimal case to sanity-check standard capability-list traversal and AF bit rendering.

