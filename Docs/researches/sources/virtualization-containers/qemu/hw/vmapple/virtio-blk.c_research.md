# Research: sources/virtualization-containers/qemu/hw/vmapple/virtio-blk.c

Source group: `group-036352-cb60f9866160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/vmapple/Kconfig`
- **Purpose:** Build-time feature gating for VMApple machine and its subdevices.
- **Important symbols/config:** `CONFIG_VMAPPLE` depends on `ARM` + `HVF`, defaults `y` on ARM, and selects core peripherals (`ARM_GICV3`, `PL011`, `PL031`, `PL061`, PCIe stack, `PVPANIC_MMIO`) plus VMApple-specific blocks (`VMAPPLE_AES`, `VMAPPLE_BDIF`, `VMAPPLE_CFG`, `VMAPPLE_VIRTIO_BLK`, `MAC_PVG_MMIO`).
- **Dependencies:** Strongly tied to ARM + Apple/HVF execution path.
- **Integration role:** Acts as the root switch enabling `hw/vmapple/*` compilation and machine availability.
- **Risks:** `default y if ARM` can auto-enable on ARM builds where HVF/device assumptions are not desired.
- **Study notes:** Track selected symbols into `meson.build` and QOM type registration to understand final device graph.

## `sources/virtualization-containers/qemu/hw/vmapple/aes.c`
- **Purpose:** Emulates Apple AES MMIO engine with FIFO command protocol, DMA in/out, IRQ signaling.
- **Important symbols/config:** `AESState`, command opcodes (`CMD_KEY/IV/DATA/STORE_IV/FLAG`), registers (`REG_*`), FIFO (`MAX_FIFO_SIZE=9`), key/IV contexts, `qcrypto_cipher_*` backend.
- **Dependencies:** QEMU SysBus/MMIO/IRQ framework, DMA APIs, QCrypto cipher API, tracing, machine-wide `address_space_memory`.
- **Integration role:** Instantiated by `vmapple.c` at two MMIO ranges (`AES_1`, `AES_2`) with one IRQ to GIC.
- **Risks:**
  - `CMD_IV_CONTEXT_MASK` uses `CMD_KEY_CONTEXT_SHIFT` (likely suspicious bit mapping).
  - `cmd_data()` defines IV context bits but currently uses `ctxt_iv = 0` (IV context ignored).
  - FIFO overflow is silently dropped.
  - Debug path can dump plaintext/ciphertext (`trace_aes_dump_data`) if tracing enabled.
  - Error log in DMA write failure prints `src_addr` in “to …” message.
- **Study notes:** Map guest command format against Apple behavior; verify whether context/IV handling gaps are intentional compatibility shortcuts.

## `sources/virtualization-containers/qemu/hw/vmapple/bdif.c`
- **Purpose:** Emulates VMApple backdoor interface used for early block reads (AUX/root devices).
- **Important symbols/config:** `VMAppleBdifState`, MMIO window `0x00200000`, per-device offset namespace via `REG_DEVID_MASK`, command entrypoint `REG_CMD`, request structs `VblkReq*`, flags `VBLK_DATA_FLAGS_READ/WRITE`.
- **Dependencies:** SysBus/MMIO, block backend (`BlockBackend`, `blk_pread`), DMA APIs, pflash/virtio drive wiring from machine.
- **Integration role:** Created by machine init; bridges guest MMIO commands to host block backends.
- **Risks:**
  - Write path only supports read command semantics; writes intentionally not implemented.
  - Unknown MMIO reads default to all-ones (`-1`).
  - Retval is 1-byte status only; protocol assumptions are strict.
  - Large transfer cap is hard-coded (128 MiB) and may diverge from real device limits.
- **Study notes:** Useful to trace iBoot boot-volume access path before standard virtio stack is active.

## `sources/virtualization-containers/qemu/hw/vmapple/cfg.c`
- **Purpose:** Exposes a RAM-backed VMApple configuration region consumed by guest firmware/OS.
- **Important symbols/config:** Packed-like `VMAppleCfg` layout (version, CPU count, ECID, RAM size, MACs, serial/model/soc strings, CPU ID table), properties (`nr-cpus`, `ecid`, `ram-size`, `rnd`, MACs, identity strings), reset copies template config into RAM.
- **Dependencies:** SysBus RAM MMIO, QOM device properties, MACAddr/network types, error handling.
- **Integration role:** Machine populates dynamic fields (CPU count, UUID/ECID, RAM, random seed) then maps region at `0x00400000`.
- **Risks:**
  - Many `unk*` fields are opaque compatibility constants.
  - Fixed-length string constraints can fail realize if too long.
  - CPU count hard limit `<= 0x80` from struct layout.
- **Study notes:** This is a compatibility contract file; field offsets matter more than semantics.

## `sources/virtualization-containers/qemu/hw/vmapple/meson.build`
- **Purpose:** Build wiring for VMApple subcomponents.
- **Important symbols/config:** Conditional compilation on `CONFIG_VMAPPLE_*`; `vmapple.c` tied to `CONFIG_VMAPPLE` in `specific_ss`.
- **Dependencies:** Kconfig symbols generated into Meson config.
- **Integration role:** Connects feature flags to object file inclusion.
- **Risks:** Mis-set config symbol can silently omit a device file.
- **Study notes:** Use alongside Kconfig to understand what is always in machine vs optional.

## `sources/virtualization-containers/qemu/hw/vmapple/trace-events`
- **Purpose:** Declares tracepoints for AES and BDIF emulation paths.
- **Important symbols/config:** `aes_*` read/write/command/data dump events, `bdif_*` MMIO and vblk read events.
- **Dependencies:** QEMU trace generator; consumed via local `trace.h`.
- **Integration role:** Primary observability surface for command decoding and DMA behavior.
- **Risks:** `aes_dump_data` may expose sensitive payloads when tracing is enabled.
- **Study notes:** Enable these events during boot-debug to validate protocol sequencing.

## `sources/virtualization-containers/qemu/hw/vmapple/trace.h`
- **Purpose:** Local include shim for generated trace header.
- **Important symbols/config:** Includes `trace/trace-hw_vmapple.h`.
- **Dependencies:** Generated tracing artifacts.
- **Integration role:** Unifies tracepoint availability across VMApple source files.
- **Risks:** Build breaks if trace generation naming/path changes.
- **Study notes:** Minimal file; mainly confirms trace namespace `hw_vmapple`.

## `sources/virtualization-containers/qemu/hw/vmapple/virtio-blk.c`
- **Purpose:** VMApple-specific virtio-blk variant (Apple PCI IDs, Apple “type” field, barrier opcode handling).
- **Important symbols/config:** `VMAppleVirtIOBlk`, `VMAppleVirtIOBlkPCI`, `VIRTIO_BLK_T_APPLE_BARRIER`, variant property (`aux`/`root`), config patching of `max_secure_erase_sectors` with `apple_type`.
- **Dependencies:** Base `virtio-blk` and `virtio-pci` classes, PCI config helpers, VMApple enum/property helpers.
- **Integration role:** Provides guest-visible block device shape expected by Apple stack while reusing core virtio data path.
- **Risks:**
  - Barrier requests are accepted as no-op (ordering semantics may differ from hardware intent).
  - Temporarily advertises zoned feature to expand config layout, despite not implementing zones.
  - Realize hard-fails when variant is unspecified.
- **Study notes:** Key compatibility trick is config-space field repurposing plus Apple vendor/device IDs post-realize.

## `sources/virtualization-containers/qemu/hw/vmapple/vmapple.c`
- **Purpose:** Defines the `-M vmapple` machine: memory map, IRQ map, CPU bring-up, device graph, firmware boot flow.
- **Important symbols/config:** `VMAppleMachineState`, `memmap[]`, `irqmap[]`, `create_*` device builders (GIC, BDIF, AES, CFG, PCIe, UART/RTC/GPIO, gfx, pvpanic), machine class defaults (`max_cpus=32`, `default_cpu_type=host`, compat props).
- **Dependencies:** ARM CPU/GICv3 boot infrastructure, HVF runtime expectations, PCIe host bridge (`gpex`), virtio, USB, firmware loader, power/reset notifiers.
- **Integration role:** Central integrator that wires all VMApple devices and starts guest at firmware base.
- **Risks:**
  - Uses `exit(1)` on missing firmware/drives (hard process termination).
  - Global `gpio_key_dev` is static (not instance-scoped).
  - Several hard-coded addresses/IRQs/constants require strict guest compatibility.
  - Disables EL2/EL3 on CPUs; correct for target guest model but constraining.
- **Study notes:** Read this as the authoritative topology/boot contract; other files are device-level implementations plugged in here.

