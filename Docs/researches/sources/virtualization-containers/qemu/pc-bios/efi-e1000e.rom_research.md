# Research: sources/virtualization-containers/qemu/pc-bios/efi-e1000e.rom

Source group: `group-036530-772990bc92d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-e1000e.rom`

- **Purpose:** Prebuilt NIC option ROM blob used for network boot on QEMU e1000e-class virtual NICs; embedded strings clearly identify **iPXE** (`http://ipxe.org`, `iPXE`, `UNDI`, `INT19`, `Press Ctrl-B to configure`, `Press N to skip booting from`).
- **Format/identity (from local inspection):**
  - Size: `159232` bytes.
  - Starts with BIOS ROM signature `55 aa`.
  - PCI data structures (`PCIR`) found at offsets `28`, `150`, `68636`.
  - `file` identifies it as BIOS ROM extension with PnP network controller metadata and PCI Intel device ID `0x10d3`.
  - A second ROM image header appears at `0x10c00` (`55 aa` again), indicating multi-image packaging (legacy + additional image payload).
- **Important symbols/configuration surfaced in blob:**
  - Boot path markers: `UNDI`, `INT19`, `$PnP`, `$PMM`.
  - User interaction paths: `Ctrl-B` config prompt, `N` to skip boot.
  - PCI/PnP metadata and image sizing fields are present in headers (not source-level config; this is compiled binary metadata).
- **Dependencies:**
  - Runtime dependency on firmware/boot environment that executes PCI option ROMs.
  - Tight coupling to matching PCI IDs (Intel vendor + device `10d3`) and QEMU NIC model wiring.
  - Functional dependency on iPXE logic embedded in the binary; no source is present in this file.
- **Integration role in repo:**
  - Lives under `qemu/pc-bios`, so it is a shipped firmware asset consumed by VM boot flows rather than compiled from local C in this path.
  - Provides PXE/network boot capability without requiring guest OS drivers during early boot.
- **Risks / maintenance concerns:**
  - **Opaque binary artifact:** hard to audit, review, or diff semantically.
  - **Provenance/version ambiguity:** strings identify iPXE but do not expose a clear build/version tag here.
  - **Tamper/supply-chain sensitivity:** any byte-level change can alter boot behavior; needs checksum/signature tracking.
  - **Compatibility risk:** wrong ROM-to-device mapping (PCI ID/model mismatch) can silently break network boot.
- **Study notes / next checks:**
  - Track and document cryptographic hash (`sha256sum`) for integrity.
  - If deeper reverse mapping is needed, parse full PCI ROM structures and image chaining fields with a ROM parser.
  - Correlate this blob with QEMU device config to confirm exactly when `efi-e1000e.rom` is selected versus other NIC ROMs.

