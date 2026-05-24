# Research: sources/base-system/pciutils/tests/PCI-X-bridges-and-domains

Source group: `group-004320-f7983372b1cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/pciutils/tests/PCI-X-bridges-and-domains`
- **Purpose:** Large fixture for validating PCI enumeration/decoding across **multiple PCI domains** (`0000`–`0004`), deep bridge fanout, and mixed legacy/PCI-X devices.
- **Important symbols/config:** Domain-qualified BDFs (`0001:...`), many IBM EADS-X PCI-X bridges (same `vendor:device 1014:0188`), classic PCI-PCI bridges (Hint, Intel 21154), and endpoint mix (LSI SCSI, Intel/AMD NICs, Matrox VGA).
- **Dependencies:** Exercises domain-aware parsing, bridge window decoding (primary/secondary/subordinate buses), class/vendor lookup tables, and capability pointer handling in both type-0/type-1 headers.
- **Integration role:** Regression corpus for `lspci`/libpci behavior when topology is large, repetitive, and spans many domains; good for tree, numeric, and verbose modes.
- **Risks:** Easy to regress domain printing, bus-range propagation, or duplicate-device collapsing due to repeated bridge signatures.
- **Study notes:** Track repeated bridge patterns (`.0/.2/.3/.4/.6`) and how downstream devices appear on nonzero buses (`21/41/61` etc.) to verify traversal logic.

## FILE: `sources/base-system/pciutils/tests/bridge-ctl-vga16`
- **Purpose:** Targeted fixture for **Bridge Control VGA/VGA16 bits** rendering.
- **Important symbols/config:** First root port has `BridgeCtl ... VGA+ VGA16+`; second has `VGA- VGA16-`; both include full PCIe capability blocks.
- **Dependencies:** Bridge control bitfield decoding, PCIe capability formatter, and raw config dump consistency.
- **Integration role:** Ensures `lspci -vv` prints VGA forwarding flags correctly and distinctly from other bridge control bits.
- **Risks:** Confusing `VGASnoop` vs bridge `VGA/VGA16` flags can produce misleading output.
- **Study notes:** Compare `00:1c.0` vs `00:1c.2` to isolate only VGA-related semantic differences.

## FILE: `sources/base-system/pciutils/tests/broken-ecaps`
- **Purpose:** Stress test for malformed/hostile **extended capability space** handling.
- **Important symbols/config:** RS690 host bridge image repeats 256-byte pattern across much of 4KB config space; suspicious/self-referential pointers and duplicated blocks.
- **Dependencies:** Extended capability walker must guard against loops, bogus next pointers, and oversized traversal.
- **Integration role:** Negative test to ensure parser fails safely (no hang/crash/out-of-bounds) while still showing recoverable data.
- **Risks:** Infinite loops, excessive memory reads, and false capability decoding if pointer sanity checks are weak.
- **Study notes:** Verify walker termination policy (max hops, monotonic offsets, alignment rules).

## FILE: `sources/base-system/pciutils/tests/cap-MSI-mapping`
- **Purpose:** Validate decode of **HyperTransport MSI Mapping** capability on a bridge.
- **Important symbols/config:** Broadcom HT2100 bridge with classic cap chain and `HT MSI Mapping` fields in raw bytes.
- **Dependencies:** HT capability decoder plus coexistence with standard PCIe/MSI decode.
- **Integration role:** Regression for lesser-used HT-specific output that can be broken by PCIe-centric refactors.
- **Risks:** Mislabeling HT subtypes or interpreting mapping control bits as generic capability data.
- **Study notes:** Cross-check capability offset where HT block starts against decoded text ordering.

## FILE: `sources/base-system/pciutils/tests/cap-address-xlation`
- **Purpose:** Validate **ATS (Address Translation Service)** presentation on endpoint devices.
- **Important symbols/config:** Myri-10G endpoint with standard caps (MSI/MSI-X/AER/DSN) plus `ATS` at `0x1c4`.
- **Dependencies:** Extended capability decode (ATS), AER formatting, and mixed capability list rendering.
- **Integration role:** Ensures ATS appears with correct queue-depth/STU fields and does not disturb neighboring caps.
- **Risks:** ATS capability can be silently omitted if ext-cap traversal stops early.
- **Study notes:** Good reference for dense but valid cap chain ordering from `0x100` onward.

## FILE: `sources/base-system/pciutils/tests/cap-aer-ecrc-label`
- **Purpose:** Verify AER capability prints **explicit ECRC labels** (`ECRCGenCap`, `ECRCChkCap`, etc.).
- **Important symbols/config:** Intel root port dump with full AER + header/root status fields; emphasis is nomenclature.
- **Dependencies:** AER bitfield-to-label mapping in verbose formatter.
- **Integration role:** Regression against wording/label changes that reduce clarity or break expected outputs.
- **Risks:** Confusing short labels (`GenCap/ChkCap`) vs explicit ECRC-prefixed labels across versions.
- **Study notes:** Compare with `cap-aer-hdr` to understand expected naming variant.

## FILE: `sources/base-system/pciutils/tests/cap-aer-hdr`
- **Purpose:** Validate AER summary line style using short header terms (`GenCap`, `CGenEn`, `ChkCap`, `ChkEn`).
- **Important symbols/config:** Same platform profile as previous file but expected textual style differs.
- **Dependencies:** Formatter mode/version logic that controls AER label style.
- **Integration role:** Guards compatibility of output text across legacy/new formatting expectations.
- **Risks:** Unintentional normalization may break golden tests even if semantics are unchanged.
- **Study notes:** Treat with `cap-aer-ecrc-label` as paired fixtures for naming-policy behavior.

## FILE: `sources/base-system/pciutils/tests/cap-aer-log`
- **Purpose:** Ensure AER **HeaderLog line** is printed when present (even zeros).
- **Important symbols/config:** Root port AER block includes `HeaderLog: 00000000 ...`.
- **Dependencies:** AER section printer and conditional display logic.
- **Integration role:** Regression for visibility of diagnostic log fields.
- **Risks:** Over-aggressive suppression of zero-valued fields can hide expected lines and break tooling diffs.
- **Study notes:** Compare with `cap-aer-hdr` (same base dump, different expected section content).

## FILE: `sources/base-system/pciutils/tests/cap-aer-root`
- **Purpose:** Validate AER on both **Root Port and Endpoint** including root-only fields.
- **Important symbols/config:** Two devices in one file: Haswell-E root port and Mellanox endpoint; root includes `RootCmd/RootSta/ErrorSrc`, endpoint has endpoint-style AER.
- **Dependencies:** Device-type-aware AER decode (root vs endpoint) and multi-device fixture parsing.
- **Integration role:** Prevents applying wrong AER sub-structure to wrong PCIe role.
- **Risks:** Printing root-specific fields on endpoints (or vice versa) is a common role-detection bug.
- **Study notes:** Use as canonical example of role-conditional AER formatting.

## FILE: `sources/base-system/pciutils/tests/cap-atomicops`
- **Purpose:** Exercise PCIe **AtomicOps capability/control** decode.
- **Important symbols/config:** Root-port `DevCap2` advertises `AtomicOpsCap: 32bit+ 64bit+ 128bitCAS+`; `AtomicOpsCtl: ReqEn-`.
- **Dependencies:** PCIe DevCap2/DevCtl2 bit decoding and rendering in verbose output.
- **Integration role:** Regression for optional PCIe features often lost during parser cleanup.
- **Risks:** Misinterpreting AtomicOps capability bits as control bits (or vice versa).
- **Study notes:** Minimal fixture focused on one feature; useful for unit-level parser tests.

## FILE: `sources/base-system/pciutils/tests/cap-debug-port`
- **Purpose:** Validate decode of **PCI Debug Port** capability on legacy USB controller hardware.
- **Important symbols/config:** nVidia CK804 USB controller with legacy-style config and debug-port-related extended bytes.
- **Dependencies:** Legacy capability walker and debug-port capability formatter.
- **Integration role:** Keeps support for old but still parsable capabilities.
- **Risks:** Modern-only assumptions can skip/garble legacy capability IDs.
- **Study notes:** Good test for backward compatibility in capability name tables.

## FILE: `sources/base-system/pciutils/tests/cap-dev3`
- **Purpose:** Verify PCIe **Device Capabilities 3-era style output** on a modern NVMe endpoint with rich capability set.
- **Important symbols/config:** Synopsys NVMe mockup with MSI/MSI-X, AER v2, Secondary PCIe, LTR, L1 PM Substates; detailed DevCap2/DevCtl2 fields.
- **Dependencies:** Broad PCIe capability decoding across standard + extended capability chains.
- **Integration role:** High-density “realistic modern endpoint” regression for verbose formatting.
- **Risks:** Field wrapping/order regressions and partial decode when chain is long.
- **Study notes:** Strong reference fixture for endpoint-side PCIe 3/4-ish feature matrix display.

## FILE: `sources/base-system/pciutils/tests/cap-doe`
- **Purpose:** Test **DOE (Data Object Exchange)** capability decoding, including multiple DOE instances.
- **Important symbols/config:** Endpoint exposes DOE at `0x100` (interrupt supported/enabled, object ready) and another DOE at `0x130` (no interrupt support).
- **Dependencies:** Extended capability ID `0x2e` handling, per-instance state decode.
- **Integration role:** Ensures parser handles repeated same-ID ext capabilities and prints each correctly.
- **Risks:** Deduplicating by cap ID can incorrectly drop second DOE block.
- **Study notes:** Compare per-instance `DOECap/DOECtl/DOESta` values to validate independent decode paths.

## FILE: `sources/base-system/pciutils/tests/cap-dpc`
- **Purpose:** Comprehensive test for **DPC (Downstream Port Containment)** plus many modern caps.
- **Important symbols/config:** AMD root port with DPC block (trigger controls/status, RP PIO logs), AER with extended UE bits, PHY16/PHY32, DOE-adjacent modern ext caps, and CXL DVSECs.
- **Dependencies:** Large extended-cap walker, DPC decoder, AER root decode, DVSEC decode, long verbose formatter stability.
- **Integration role:** End-to-end stress fixture for current-generation root-port feature reporting.
- **Risks:** Parser truncation, wrong offsets after long chains, or misdecoded DPC subregister groups.
- **Study notes:** Validate cross-cap consistency (AER/DPC error context) and that long chains preserve ordering.

## FILE: `sources/base-system/pciutils/tests/cap-dvsec-cxl`
- **Purpose:** Validate **DVSEC CXL** decoding across different device profiles.
- **Important symbols/config:** First device (Intel 0d93 class `ff00`) exposes many caps incl. CXL DVSECs (`Vendor=1e98`) and CXL capability block; second device is explicit CXL memory-class device (Xilinx c084) with multiple DVSECs and CXL-related ext caps.
- **Dependencies:** DVSEC parser (vendor/id/rev/len), CXL-specific interpreters, and coexistence with ATS/PRI/PASID/SR-IOV/PTM/Resizable BAR.
- **Integration role:** Primary regression corpus for CXL-era capability reporting in pciutils.
- **Risks:** Mis-parsing DVSEC lengths/IDs can desynchronize the rest of ext-cap chain; CXL terminology drift may break expected labels.
- **Study notes:** Use both devices to test generic DVSEC fallback and CXL-aware pretty-print paths separately.

