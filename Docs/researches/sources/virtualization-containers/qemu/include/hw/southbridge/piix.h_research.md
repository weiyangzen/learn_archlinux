# Research: sources/virtualization-containers/qemu/include/hw/southbridge/piix.h

Source group: `group-036421-202c18dcecd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/southbridge/ich9.h`

- **Purpose**
  - Declares the emulated ICH9 southbridge LPC/PM/SMBus-facing interface and register map constants used by QEMU machine/chipset code.
  - Defines `ICH9LPCState` as the core state carrier for PCI-to-ISA bridge behavior, ACPI/SMI plumbing, interrupt routing, reset control, and RCBA-backed chipset config space.

- **Important symbols/configuration**
  - `ich9_generate_smi(void)`: exported trigger hook for SMI generation.
  - `ICH9LPCState`: key fields include:
    - `PCIDevice d` (base QOM PCI device embedding),
    - `irr[PCI_SLOT_MAX][PCI_NUM_PINS]` fallback INTx→PIRQ routing map,
    - ACPI/PM/RTC/APM state (`pm`, `rtc`, `apm`),
    - SMI feature negotiation buffers (`smi_host_features*`, `smi_guest_features_le`, `smi_features_ok`, `smi_negotiated_features`),
    - reset-control register state (`rst_cnt`, `rst_cnt_mem`),
    - chipset config block (`chip_config[16KB]`) and `rcrb_mem`,
    - output IRQ lines `gsi[IOAPIC_NUM_PINS]`.
  - Register/bitfield macro groups:
    - LPC config offsets (`ICH9_LPC_PMBASE`, `ICH9_LPC_ACPI_CTRL`, `ICH9_LPC_RCBA`, PIRQ route regs),
    - PM I/O space map (`ICH9_PMIO_*`) including SMI enable/status bits,
    - RCBA/chipset config regs (`ICH9_CC_*`),
    - SMBus BAR and host control constants (`ICH9_SMB_*`),
    - SMI negotiated feature property and bit positions (`ICH9_LPC_SMI_NEGOTIATED_FEAT_PROP`, `ICH9_LPC_SMI_F_*`).

- **Dependencies**
  - Pulls in ISA/APM, ACPI ICH9 PM regs, IOAPIC constants, PCI/QOM device types, RTC model, memory region APIs, notifier infrastructure.
  - Strong compile-time coupling to QEMU device model internals (`PCIDevice`, `MemoryRegion`, `qemu_irq`, QOM macros).

- **Integration role**
  - Acts as the contract header for ICH9 southbridge implementation files and board/machine setup code that instantiate/configure LPC + PM + SMBus behavior.
  - Centralizes magic numbers for guest-visible PCI config/PMIO layout, enabling consistent migration, firmware interactions, and interrupt routing.

- **Risks**
  - Heavy macro-defined register map can drift from implementation or hardware spec if not kept synchronized.
  - Endianness-sensitive SMI feature negotiation (`*_le` buffers vs host-endian `uint64_t`) is error-prone.
  - Interrupt routing fallback (`irr`) broadens device-slot support beyond real hardware; behavior mismatches are possible.
  - Security/stability implications around reset/SMI locks (`SMI_LOCK`, feature lockdown) if enforcement is inconsistent.

- **Study notes**
  - Next read should be the corresponding `hw/southbridge/ich9*.c` implementation for:
    - PMIO read/write handlers,
    - SCI/SMI assertion paths,
    - fw_cfg feature-negotiation handshake and lock timing,
    - migration vmstate coverage of `ICH9LPCState`.

## `sources/virtualization-containers/qemu/include/hw/southbridge/piix.h`

- **Purpose**
  - Declares PIIX southbridge emulation state and basic constants for PIIX3/PIIX4 PCI-ISA bridge behavior in QEMU.
  - Provides legacy route/reset register definitions and device type identifiers.

- **Important symbols/configuration**
  - Route-control offsets: `PIIX_PIRQCA`..`PIIX_PIRQCD`.
  - Reset control I/O port: `PIIX_RCR_IOPORT` (`0xcf9`).
  - `PIIX_NUM_PIRQS = 4`.
  - `PIIXState` key fields:
    - embedded `PCIDevice dev`,
    - `pic_levels` 64-bit bitmap encoding PIRQ→PIC aggregation state,
    - IRQ wiring (`cpu_intr`, `isa_irqs_in`, `i8259_irq`),
    - integrated subdevices (`rtc`, `ide`, `uhci`, `pm`),
    - reset register state/region (`rcr`, `rcr_mem`),
    - feature toggles (`has_acpi`, `has_pic`, `has_pit`, `has_usb`, `smm_enabled`).
  - Type macros: `TYPE_PIIX_PCI_DEVICE`, `TYPE_PIIX3_DEVICE`, `TYPE_PIIX4_PCI_DEVICE`.

- **Dependencies**
  - Includes ACPI PIIX4 PM model, PCI IDE, UHCI, RTC, IRQ core, and PCI device infrastructure.
  - Compile-time check enforces bitmap encoding bound (`ISA_NUM_IRQS * PIIX_NUM_PIRQS <= 64`).

- **Integration role**
  - Serves as shared interface for machine models using legacy Intel southbridge emulation (PIIX3/4 era), especially i440fx-style platforms.
  - Concentrates state for combined ISA bridge + optional ACPI/USB/IDE blocks and IRQ fan-in/out behavior.

- **Risks**
  - IRQ bitmap packing logic is compact but brittle; indexing mistakes can silently misroute interrupts.
  - “Unused but migration-compatible” field (`pci_irq_levels_vmstate`) signals migration ABI constraints that can block struct cleanup.
  - Optional feature booleans can produce many runtime combinations; untested combinations may regress.

- **Study notes**
  - Follow up in PIIX implementation sources for:
    - PIRQ routing write handlers,
    - PIC level recomputation and IRQ raise/lower paths,
    - reset-control semantics at `0xcf9`,
    - vmstate/migration compatibility handling.

