# Research: sources/virtualization-containers/qemu/pc-bios/pnv-pnor.bin

Source group: `group-036538-a9b954d6074b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pnv-pnor.bin`
- **Purpose:** Binary PNOR image for QEMU PowerNV/OpenPOWER firmware emulation (inferred from filename and embedded `ibm,skiboot`).
- **Important symbols/configuration:** Starts with `PART` header; includes partition-like labels `NVRAM`, `VERSION`, `common`; embeds `ibm,skiboot`. Size is **139,264 bytes**.
- **Dependencies:** Consumed by QEMU PowerNV firmware path and skiboot/PNOR readers expecting this partitioned flash layout.
- **Integration role:** Acts as a preformatted firmware flash blob under `pc-bios/`; likely seed/default PNOR content rather than source-built text config.
- **Risks:** Opaque binary with weak diffability/reproducibility; accidental corruption of partition metadata can break early boot; stale skiboot-related contents may mismatch newer machine/firmware expectations.
- **Study notes:** Use `xxd` + partition tooling to map exact entry structures/checksums; compare against upstream-generated PNOR artifacts when validating upgrades.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pvh.bin`
- **Purpose:** Tiny x86 BIOS extension named **`QEMU PVH loader`**, likely a trampoline/loader for PVH direct boot handoff.
- **Important symbols/configuration:** ROM signature `55 aa`; ROM length `3*512` (= **1536 bytes**); PnP header at `0x1c`; text `QEMU` and `PVH loader`; code includes `PAMS` pattern (likely SMAP/E820 interaction) and ACPI-related `RSD PTR` string in blob content.
- **Dependencies:** x86 firmware/boot path plus PVH-capable guest boot ABI expectations.
- **Integration role:** Minimal loader component in `pc-bios/` for fast/low-overhead PVH boot flow, not a full BIOS.
- **Risks:** Very size-constrained and low-level; small regressions can cause hard boot failures; difficult to review without disassembly/source pair.
- **Study notes:** Disassemble (`ndisasm`/`objdump -b binary -mi386`) to recover control flow; correlate with QEMU PVH boot codepaths and ABI structs.

## FILE: `sources/virtualization-containers/qemu/pc-bios/pxe-e1000.rom`
- **Purpose:** iPXE option ROM for Intel E1000 NIC boot.
- **Important symbols/configuration:** ROM header + `PCIR`; vendor/device in header resolves to Intel `0x8086:0x100e`; embedded strings include `iPXE v1.0.0-591-g7aee315`, `http://ipxe.org`, `UNDI`, `INT19`, `Press Ctrl-B to configure`, `Press N to skip booting from`. Size is **67,072 bytes**.
- **Dependencies:** QEMU PCI NIC emulation (E1000), BIOS option-ROM execution, and network boot infrastructure (DHCP/TFTP/HTTP/etc. features compiled into iPXE).
- **Integration role:** Attached as legacy PXE boot firmware for E1000 device model, enabling network boot before disk/OS loader.
- **Risks:** Binary/version drift from upstream iPXE, security exposure in preboot network stack, and boot-time behavior changes across ROM updates.
- **Study notes:** Validate against target NIC model bindings and QEMU ROM selection rules; if updating, track iPXE commit/version provenance and test interactive paths (`Ctrl-B`, skip/boot fallback).

