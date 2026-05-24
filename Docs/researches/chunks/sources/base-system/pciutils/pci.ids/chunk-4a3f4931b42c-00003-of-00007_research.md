## File: `sources/base-system/pciutils/pci.ids` (CHUNK `4a3f4931b42c-00003-of-00007`, bytes `524288-786432`)

- **Purpose**
  - Human-readable PCI ID database segment used to map numeric PCI vendor/device/subsystem IDs to names shown by tooling (not executable code).
  - This chunk is a mid-file slice, spanning many vendors and devices (legacy + modern), especially networking, storage, multimedia, serial/industrial I/O.

- **Important symbols / structure**
  - `VVVV` at column 0: vendor ID (hex), e.g. `14e4` Broadcom.
  - `\tDDDD`: device ID under current vendor.
  - `\t\tSSVV SSDD`: subsystem vendor/device pair under current device.
  - `# ...`: comments/metadata (renames, mode notes, quirks).
  - Indentation is semantic; hierarchy is parser-relevant.
  - Chunk starts with a partial carry-over token (`h`), confirming this is not a full logical boundary.

- **Key content patterns in this chunk**
  - Very dense modern catalogs for:
    - **Broadcom (`14e4`)**: NetXtreme/NetLink/NetXtreme-E/C, SR-IOV VFs, partitions, switch ASICs.
    - **Samsung (`144d`)** and **Micron (`1344`) NVMe** controller and OEM SKU mappings.
    - **Chelsio (`1425`)** large repeated controller families (Ethernet/storage/VF variants).
    - **Cisco (`1137`) VIC**, **Marvell (`11ab`)**, **Microchip/PMC-Sierra (`11f8`)**, many industrial serial/DAQ vendors.
  - Also preserves long-tail legacy hardware (modems, TV tuner, CardBus/FireWire era devices).

- **Dependencies**
  - Consumed by `pciutils` tools (notably `lspci`) and any scripts parsing `pci.ids`.
  - Operationally tied to packaging/update flows that refresh ID mappings (e.g., `update-pciids`-style workflows).
  - External driver matching is indirect: this file labels hardware; it does not decide kernel binding.

- **Integration role**
  - Core lookup table in base-system diagnostics and inventory.
  - Enables readable hardware reports for install/debug/support automation.
  - Subsystem granularity supports OEM-board differentiation when base device IDs are shared.

- **Risks / maintenance concerns**
  - **Formatting risk:** whitespace/indent mistakes can re-parent entries.
  - **Staleness risk:** rapidly evolving NIC/NVMe ecosystems make drift likely.
  - **Data quality risk:** duplicate/near-duplicate IDs, historical aliases, and occasional malformed notes increase ambiguity.
  - **Edit risk:** huge repetitive blocks (especially Broadcom/Chelsio) are error-prone for manual updates.
  - **Chunking risk for research:** beginning/ending mid-entry can hide parent context; validate against full file before conclusions.

- **Study notes**
  - Treat as a hierarchical DSL, not plain flat text.
  - When reviewing changes, diff with whitespace visibility and verify parent vendor/device scope.
  - Prioritize hot zones for accuracy checks: modern NVMe controllers, SR-IOV VF IDs, and OEM subsystem expansions.

