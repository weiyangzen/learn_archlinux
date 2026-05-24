# Research: sources/virtualization-containers/qemu/docs/system/loongarch/virt.rst

Source group: `group-036182-c88b271448d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/docs/system/loongarch/virt.rst`

### Purpose
Documents how to run LoongArch64 on QEMU’s `virt` machine (`qemu-system-loongarch64`), including supported virtual hardware and an end-to-end boot workflow (QEMU build, toolchain, BIOS, kernel, initrd, launch command).

### Important symbols / configuration
- Machine/CPU:
  - `-machine virt`
  - `-cpu la464`
- Declared supported devices:
  - GPEX host bridge
  - LS7A RTC
  - LS7A IOAPIC
  - ACPI GED
  - `fw_cfg`
  - PCI/PCIe, memory, CPU device model
- Build target:
  - `./configure --target-list="loongarch64-softmmu"`
- Kernel build knobs:
  - `ARCH=loongarch`
  - `CROSS_COMPILE=loongarch64-unknown-linux-gnu-`
  - defconfig: `loongson3_defconfig`
  - expected kernel artifact: `arch/loongarch/boot/vmlinuz.efi`
- Boot CLI integration:
  - `-bios QEMU_EFI.fd -kernel vmlinuz.efi -initrd ramdisk`
  - serial/console path: `console=ttyS0,115200`, `-serial stdio`, `--nographic`

### Dependencies
- QEMU with LoongArch softmmu target.
- Loongson cross-toolchain from `loongson/build-tools`.
- EDK2 LoongArch firmware (`OvmfPkg/LoongArchVirt`).
- Loongson Linux tree (`loongarch-next` branch).
- Initrd (self-built or fetched from external binary repo).

### Integration role
Acts as a platform bring-up/runbook for the LoongArch `virt` board docs area: maps board model assumptions to concrete build artifacts and the final QEMU invocation required to boot.

### Risks / caveats
- High staleness risk in pinned links/branches/toolchain release references.
- External binary initrd source introduces provenance/supply-chain risk.
- Assumes specific file paths/artifact names that may vary with upstream changes.
- `LD_LIBRARY_PATH` export sequence is manual and error-prone.
- Minimal troubleshooting guidance if boot fails (firmware mismatch, kernel format, device assumptions).

### Study notes
- Treat this as a procedural baseline, not authoritative version-lock.
- Verify each upstream dependency (QEMU, EDK2, Linux branch, toolchain) before reproducing.
- Compare with current QEMU LoongArch docs and board implementation to confirm device model and boot argument expectations.

