# Research: sources/virtualization-containers/qemu/pc-bios/edk2-loongarch64-vars.fd.bz2

Source group: `group-036529-52d9f8a07b45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/edk2-arm-vars.fd.bz2`

- **Purpose**
  - bzip2-compressed firmware data blob (`BZh...` header).
  - From name, likely an ARM UEFI variable-store image for EDK2 (`*-vars.fd` convention).

- **Important symbols/configuration**
  - No readable internal symbols in provided chunk (compressed binary).
  - Filename encodes target arch (`arm`) and role (`vars` variable/NVRAM store).

- **Dependencies**
  - Depends on consumers that understand EDK2 varstore format and bzip2 packaging.
  - Operationally paired with matching EDK2 firmware code image for same architecture.

- **Integration role**
  - Repository role is packaged BIOS/firmware payload under QEMU `pc-bios`.
  - Likely used as initial persistent UEFI variable state template.

- **Risks**
  - Arch mismatch with firmware code image can break boot.
  - Opaque blob: hard to diff/review for behavioral changes.
  - Supply-chain/provenance risk if upstream source hash/signature isn’t tracked.

- **Study notes**
  - Decompress and inspect metadata (`file`, hashes, size, strings) in future pass.
  - Map exactly which QEMU machine/firmware path consumes this blob.

---

## FILE: `sources/virtualization-containers/qemu/pc-bios/edk2-i386-vars.fd.bz2`

- **Purpose**
  - bzip2-compressed EDK2 variable-store blob for i386 (inferred from filename).

- **Important symbols/configuration**
  - No readable internals in chunk (compressed).
  - Encoded configuration surface is mostly in filename: `i386`, `vars`, `.fd`.

- **Dependencies**
  - Needs bzip2 decompression and a matching i386 EDK2 firmware code image.

- **Integration role**
  - Architecture-specific UEFI varstore asset in QEMU `pc-bios` package set.

- **Risks**
  - Using stale/incorrect varstore template can cause boot-policy inconsistencies.
  - Hard to audit content without decompression and firmware-structure parsing.

- **Study notes**
  - Validate pairings (`i386 code` + `i386 vars`) in launch scripts/build rules.
  - Record checksum provenance against upstream QEMU/EDK2 release artifacts.

---

## FILE: `sources/virtualization-containers/qemu/pc-bios/edk2-licenses.txt`

- **Purpose**
  - Aggregated license/attribution file for EDK2-related shipped content.

- **Important symbols/configuration**
  - Primary license: `SPDX-License-Identifier: BSD-2-Clause-Patent` (EDK2, OvmfPkg).
  - Historical policy dates captured:
    - **August 3, 2017**: TianoCore Contribution Agreement 1.1 update.
    - **April 9, 2019**: move to BSD+Patent model.
  - Noted subcomponent exceptions:
    - MIT-licensed Xen files in specific OvmfPkg paths.
    - Berkeley SoftFloat license text.
    - OpenSSL dual-license text (OpenSSL + SSLeay) included.

- **Dependencies**
  - Legal dependency for redistributed binaries/blobs in this directory.
  - Depends on correctness/completeness of listed upstream notices.

- **Integration role**
  - Compliance anchor tying firmware/ROM binaries to required notices and terms.

- **Risks**
  - Missing or outdated notices can create redistribution/compliance exposure.
  - Mixed-license landscape requires precise file-to-license mapping.

- **Study notes**
  - Build a machine-readable license map (artifact -> license obligations).
  - Confirm bundled OpenSSL/SoftFloat references still match shipped versions.

---

## FILE: `sources/virtualization-containers/qemu/pc-bios/edk2-loongarch64-vars.fd.bz2`

- **Purpose**
  - bzip2-compressed EDK2 variable-store blob for `loongarch64` (filename inference).

- **Important symbols/configuration**
  - Binary is compressed; no internal symbol extraction from chunk.
  - Filename is the key configuration signal (`loongarch64`, `vars`).

- **Dependencies**
  - Requires matching LoongArch64 EDK2 firmware code image and bzip2 handling.

- **Integration role**
  - Provides architecture-specific UEFI variable template in QEMU BIOS payload set.

- **Risks**
  - Less-common architecture path may have weaker test coverage.
  - Version drift between vars blob and code blob can cause boot/setup failures.

- **Study notes**
  - Prioritize compatibility validation for LoongArch64 firmware pairs.
  - Capture upstream source reference for reproducibility.

---

## FILE: `sources/virtualization-containers/qemu/pc-bios/edk2-riscv-vars.fd.bz2`

- **Purpose**
  - bzip2-compressed EDK2 variable-store blob for RISC-V (from filename).

- **Important symbols/configuration**
  - Chunk is compressed binary; no direct symbol-level inspection possible.
  - Filename indicates architecture and varstore role.

- **Dependencies**
  - Needs matching RISC-V EDK2 firmware code payload and decompression support.

- **Integration role**
  - Architecture-specific UEFI varstore artifact under QEMU `pc-bios`.

- **Risks**
  - Arch/code/vars mismatch risk.
  - Opaque binary update risk without metadata/signature/hashes.

- **Study notes**
  - Add decompressed artifact fingerprinting to research pipeline.
  - Verify launch-time firmware wiring for RISC-V machines.

---

## FILE: `sources/virtualization-containers/qemu/pc-bios/efi-e1000.rom`

- **Purpose**
  - PCI option ROM for Intel E1000-class NIC with iPXE network-boot functionality.
  - Evidence: embedded strings `iPXE`, `http://ipxe.org`, `Press Ctrl-B to configure`, `Press N to skip booting from`.

- **Important symbols/configuration**
  - Contains PCI ROM structures (`PCIR` visible in binary).
  - Contains boot-service related markers (`PnP`, `PMM`, `INT19` strings).
  - User interaction hooks for PXE/iPXE boot menu/config.

- **Dependencies**
  - Loaded by firmware/BIOS when an E1000 NIC is present.
  - Depends on compatible NIC PCI IDs and ROM loading policy in virtual machine config.

- **Integration role**
  - Enables network boot path in QEMU guests via E1000 option ROM.

- **Risks**
  - Option ROM execution is high-privilege pre-boot code (security-sensitive).
  - Could slow boot or alter boot order/network behavior unexpectedly.
  - Provenance/version mismatch with expected iPXE build can be hard to detect.

- **Study notes**
  - Extract ROM header metadata and PCI IDs in a follow-up binary parsing pass.
  - Track exact iPXE version/build options used to generate this ROM for reproducibility.

