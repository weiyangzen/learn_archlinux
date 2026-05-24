# Research: sources/base-system/pciutils/tests/cap-vendor-virtio

Source group: `group-004322-c71e6e0fa1ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/pciutils/tests/cap-pcie-1`
- **Purpose:** Root Port fixture (Intel QPI IOH bridge) to exercise PCIe bridge/root-port decoding plus full 4KB config-space hex dump rendering.
- **Important symbols/config:** Standard caps at `0x60` (MSI), `0x90` (PCIe Root Port), `0xe0` (PM), extended caps at `0x100` (AER), `0x150` (ACS), `0x160` (VSEC). Link shows capable `5GT/s x4` but current `2.5GT/s x4`.
- **Dependencies:** Decoder paths for bridge headers, slot/root status blocks, AER bitfields, ACS capability/control, and extended-cap chain walking.
- **Integration role:** “Upstream/root side” reference dataset for PCIe capability formatting; pairs naturally with endpoint fixture `cap-pcie-2`.
- **Risks:** Many fields are live-status (`LnkSta`, `SltSta Changed`, error status) and can vary across captures; brittle if tests assert too much dynamic state text.
- **Study notes:** Good case for validating bridge-only fields (`RootCtl/RootSta`, slot power/interlock flags) and unknown vendor-specific capability fallback behavior.

## FILE: `sources/base-system/pciutils/tests/cap-pcie-2`
- **Purpose:** Endpoint fixture (Intel NIC) covering dense endpoint capability mix including SR-IOV/ARI/MSI-X/DSN/AER.
- **Important symbols/config:** PCIe cap at `0xa0`, AER at `0x100`, DSN at `0x140`, ARI at `0x150`, SR-IOV at `0x160`; `MSI-X Enable+`, `SR-IOV Enable+`, VF geometry (`Initial/Total VFs`, `VF offset/stride`, `Device ID 10ca`).
- **Dependencies:** Endpoint decode paths for MSI/MSI-X, SR-IOV structure parsing, ARI capability formatting, DSN rendering, and driver annotation line handling.
- **Integration role:** “Downstream endpoint side” complement to root-port fixture; validates virtualization-related capability output.
- **Risks:** SR-IOV and MSI-X state bits are runtime-sensitive; regressions often come from wording/format drift in multi-line capability blocks.
- **Study notes:** Useful for checking consistency between human-readable blocks and raw bytes at offsets `0x160–0x190`.

## FILE: `sources/base-system/pciutils/tests/cap-phy32`
- **Purpose:** High-end NVMe endpoint fixture focused on newer PCIe extended capabilities (Gen4/Gen5 physical-layer and margining).
- **Important symbols/config:** Includes Secondary PCIe (`0x178`), Physical Layer 16GT/s (`0x198`), Lane Margining (`0x1bc`), Physical Layer 32GT/s (`0x1d4`), SR-IOV (`0x1f8`), Data Link Feature (`0x3c0`), plus AER/ARI/DSN.
- **Dependencies:** Modern PCIe ext-cap ID mapping and decode logic for PHY16/PHY32/margining status fields, plus robust unknown-cap fallback.
- **Integration role:** Coverage anchor for post-PCIe-4.0/5.0 capability decoding beyond basic Express/AER paths.
- **Risks:** Newer-cap formatting is easiest to regress when capability ID tables evolve; many flags are sparsely used and easy to mislabel.
- **Study notes:** Strong file for validating extended-cap chain traversal deep into config space and status phrase accuracy (`Equalization*`, `Retimer*`, `NoEqualizationNeeded*`).

## FILE: `sources/base-system/pciutils/tests/cap-ptm-1`
- **Purpose:** PTM fixture for a bridge device acting as PTM responder/root.
- **Important symbols/config:** PTM ext cap at `0x100` with `RequesterCap:- ResponderCap:+ RootCap:+`, `PTMClockGranularity: 213ns`, `Enabled:+ RootSelect:+`.
- **Dependencies:** PTM capability decoder and bridge-class PCIe context handling.
- **Integration role:** Root/bridge PTM behavior reference; pairs with requester-side fixture `cap-ptm-2`.
- **Risks:** PTM text has subtle semantic fields (clock granularity vs effective granularity) that are easy to swap in output.
- **Study notes:** Verify that PTM is decoded as extended capability (not regular cap) and that role flags map correctly to bridge context.

## FILE: `sources/base-system/pciutils/tests/cap-ptm-2`
- **Purpose:** PTM requester endpoint counterpart fixture.
- **Important symbols/config:** PTM ext cap at `0x100` with `RequesterCap:+ ResponderCap:- RootCap:-`, `PTMClockGranularity: Unimplemented`, `PTMEffectiveGranularity: 213ns`.
- **Dependencies:** Same PTM decoder as above, plus requester-only interpretation logic.
- **Integration role:** Completes PTM coverage by validating endpoint/requester formatting versus bridge/root formatting.
- **Risks:** “Unimplemented” vs inherited/effective granularity wording can regress with minor parser changes.
- **Study notes:** Good A/B comparison target against `cap-ptm-1` to confirm role-dependent PTM output.

## FILE: `sources/base-system/pciutils/tests/cap-rcec`
- **Purpose:** Root Complex Event Collector fixture emphasizing RCEC-specific Express/AER/association capabilities.
- **Important symbols/config:** Express type is `Root Complex Event Collector`; AER at `0x100` with `RootCmd/RootSta/ErrorSrc`; RCEC Endpoint Association at `0x160` (`RCiEPBitmap`, `AssociatedBusNumbers`).
- **Dependencies:** Specialized RCEC device-type decoding and AER root-error-source field rendering.
- **Integration role:** Ensures pciutils handles non-endpoint/non-root-port PCIe function types and RCEC association ext cap.
- **Risks:** RCEC is niche; parser paths may be less exercised and prone to formatting regressions.
- **Study notes:** Key file for validating that association bitmap and bus-range presentation are retained exactly.

## FILE: `sources/base-system/pciutils/tests/cap-rebar`
- **Purpose:** Raw-config fixture centered on Resizable BAR extended capability presence on an AMD GPU.
- **Important symbols/config:** Header + hex dump only; ext-cap chain includes `AER (0x150)` and `Resizable BAR (0x200, ID 0x0015)`; additional later ext caps are present in chain.
- **Dependencies:** Extended-cap chain parser from raw bytes, especially REBAR ID recognition even when verbose textual section is minimal.
- **Integration role:** Regression input for decoding REBAR-related structures from hex-heavy captures.
- **Risks:** Since textual decode is sparse, tests may rely heavily on byte-level interpretation; any chain-walk bug can silently skip REBAR.
- **Study notes:** Validate little-endian ext-cap header parsing (`cap_id/version/next`) before interpreting feature-specific registers.

## FILE: `sources/base-system/pciutils/tests/cap-vc-and-rcl`
- **Purpose:** Large multi-device snapshot to cover Virtual Channel and Root Complex Link capabilities across RC integrated endpoint and multiple root ports.
- **Important symbols/config:** Repeated `Capabilities: [100] Virtual Channel <?>` and `Capabilities: [130]/[180] Root Complex Link <?>` on Intel ICH7 devices; includes mixed non-PCIe devices as background noise.
- **Dependencies:** Capability discovery across heterogeneous devices, robust unknown-cap formatting (`<?>`), and stable multi-device parsing.
- **Integration role:** Stress-style fixture for capability scanning in realistic bus listings rather than single-device minimal cases.
- **Risks:** Very large file can hide parser boundary bugs; mixed device classes may cause accidental assumptions in capability walkers.
- **Study notes:** Best used to test “find and decode where possible, gracefully label unknown where not” behavior at scale.

## FILE: `sources/base-system/pciutils/tests/cap-vc-pat`
- **Purpose:** Pattern/edge-case VC fixture with mostly raw data (`0xff`-filled regions) and sparse decoded header for a PLX/Avago bridge.
- **Important symbols/config:** Shows bridge class plus key offsets around PCIe/VC-related areas (`0x60+`, `0x100+`, `0x130+`) amid large uninitialized-style config space.
- **Dependencies:** Parser resilience to dense `0xff` payloads and partially populated extended config space.
- **Integration role:** Negative/robustness case for VC/related capability detection without rich human-readable annotations.
- **Risks:** Easy to mis-handle as malformed config if code assumes zero-filled unused space instead of `0xff`.
- **Study notes:** Useful for validating bounds checks and “unknown but parseable” behavior when capability neighborhoods are noisy.

## FILE: `sources/base-system/pciutils/tests/cap-vendor-virtio`
- **Purpose:** Virtio vendor-specific capability fixture set (virtio-net + virtio-fs) validating modern PCI capability layout parsing.
- **Important symbols/config:** Virtio structures exposed via vendor caps: `CommonCfg`, `ISR`, `Notify`, `DeviceCfg`, and for virtio-fs `SharedMemory`; includes MSI-X table/PBA layout and BAR-relative offsets/sizes.
- **Dependencies:** Virtio vendor-cap decoder, BAR/offset/size formatting, MSI-X decode, and support for both legacy-style and vendor-specific capability labeling.
- **Integration role:** Coverage for virtualization ecosystem devices where functionality is described primarily via vendor capabilities, not generic PCIe ext caps.
- **Risks:** Offset/size/multiplier fields are easy to mis-format; shared-memory cap (`id=0`) introduces 64-bit BAR/address formatting edge cases.
- **Study notes:** Cross-check that both devices produce consistent naming for the same virtio structures despite different capability IDs/placements.

