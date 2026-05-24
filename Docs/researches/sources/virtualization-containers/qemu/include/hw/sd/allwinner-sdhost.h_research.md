# Research: sources/virtualization-containers/qemu/include/hw/sd/allwinner-sdhost.h

Source group: `group-036418-3d687070036c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/sd/allwinner-sdhost.h`

- **Purpose**
  - Declares QEMU model types/state for Allwinner SD host controllers (sun4i/sun5i/sun50i variants), with a shared abstract base.
- **Important symbols/config**
  - Type names: `TYPE_AW_SDHOST`, `TYPE_AW_SDHOST_SUN4I`, `..._SUN5I`, `..._SUN50I_A64`, `..._SUN50I_A64_EMMC`.
  - `AwSdHostState`: SysBus device state, SD bus endpoint (`SDBus`), MMIO region, IRQ, DMA context (`dma_mr`, `dma_as`), transfer counter, and a large set of emulated hardware registers.
  - `AwSdHostClass`: per-SoC behavior knobs: `max_desc_size`, `is_sun4i`, `can_calibrate`.
- **Dependencies**
  - QOM/object typing (`qom/object.h`), sysbus infra (`hw/core/sysbus.h`), SD bus/card APIs (`hw/sd/sd.h`).
- **Integration role**
  - SoC-specific subclasses populate class fields; generic SD host implementation uses these class capabilities plus register state to emulate commands/data/DMA via `SDBus`.
- **Risks**
  - Large register surface increases reset/bitfield drift risk.
  - Variant flags (`is_sun4i`, calibration support) can cause subtle behavior divergence if misconfigured.
  - DMA correctness depends on `dma_mr`/`dma_as` wiring.
- **Study notes**
  - Trace where each register is reset and accessed in corresponding `.c` files.
  - Verify descriptor handling against `max_desc_size` per variant.

---

## `sources/virtualization-containers/qemu/include/hw/sd/aspeed_sdhci.h`

- **Purpose**
  - Declares Aspeed-specific SDHCI wrapper with multi-slot support for AST families.
- **Important symbols/config**
  - Types: `TYPE_ASPEED_SDHCI` plus `-ast2400/-ast2500/-ast2600/-ast2700`.
  - Constants: `ASPEED_SDHCI_NUM_SLOTS=2`, register window size `0x100`.
  - `AspeedSDHCIState`: contains `slots[2]` of `SDHCIState`, `num_slots`, shared MMIO/IRQ, and controller-local `regs[]`.
  - `AspeedSDHCIClass.capareg`: per-family capabilities register template.
- **Dependencies**
  - Generic SDHCI core (`hw/sd/sdhci.h`), QOM typing.
- **Integration role**
  - Bridges Aspeed SoC model to reusable SDHCI engines; likely demuxes register accesses/IRQs across slots.
- **Risks**
  - Slot count and `num_slots` mismatch bugs.
  - Capability register (`capareg`) mismatch can break guest driver feature probing.
- **Study notes**
  - Confirm how MMIO map selects slot and how IRQ aggregation is implemented.

---

## `sources/virtualization-containers/qemu/include/hw/sd/bcm2835_sdhost.h`

- **Purpose**
  - Declares Raspberry Pi BCM2835 proprietary SDHOST controller model (non-SDHCI path).
- **Important symbols/config**
  - Type: `TYPE_BCM2835_SDHOST`.
  - FIFO depth constant: `BCM2835_SDHOST_FIFO_LEN=16`.
  - `BCM2835SDHostState`: command/argument/status/response regs, config/EDM/power/host block counters, FIFO state (`fifo_pos`, `fifo_len`, `fifo[]`), data counter, IRQ, and `SDBus`.
- **Dependencies**
  - SysBus, SD bus APIs, QOM.
- **Integration role**
  - Provides Broadcom-specific host behavior used by Raspberry Pi machine models; connects to SD card via `SDBus`.
- **Risks**
  - FIFO position/length edge cases (underflow/overflow) likely sensitive.
  - Mixed signed fields (`int32_t fifo_pos/fifo_len`) may need careful bounds handling.
- **Study notes**
  - Check how this controller interacts with alternate SD controller routing (common on bcm2835 platforms).

---

## `sources/virtualization-containers/qemu/include/hw/sd/cadence_sdhci.h`

- **Purpose**
  - Declares Cadence SDHCI wrapper around generic SDHCI core.
- **Important symbols/config**
  - `CADENCE_SDHCI_REG_SIZE=0x100`, `CADENCE_SDHCI_NUM_REGS`.
  - `CadenceSDHCIState`: SysBus parent, `container` + `iomem`, attached `BusState *bus`, controller-private `regs[]`, embedded `SDHCIState sdhci`.
  - Type macro: `TYPE_CADENCE_SDHCI`.
- **Dependencies**
  - Generic SDHCI model (`hw/sd/sdhci.h`) and QEMU object/sysbus types through that include chain.
- **Integration role**
  - Implements Cadence-specific front-end registers while delegating core host behavior to `SDHCIState`.
- **Risks**
  - Split between wrapper regs and SDHCI core regs can cause synchronization bugs.
  - Container/MMIO layering errors can expose wrong offsets.
- **Study notes**
  - Inspect read/write path to see which offsets hit `regs[]` vs `sdhci` callbacks.

---

## `sources/virtualization-containers/qemu/include/hw/sd/npcm7xx_sdhci.h`

- **Purpose**
  - Declares NPCM7xx SD/eMMC host model: SDHCI core plus NPCM-specific extension registers.
- **Important symbols/config**
  - Type: `TYPE_NPCM7XX_SDHCI`.
  - Register offsets/constants for preset values and boot timeout control (`NPCM7XX_PRSTVALS*`, `NPCM7XX_BOOTTOCTRL`, etc.).
  - Reset-value constants for SDHCI-visible and extension fields (e.g., `NPCM7XX_CAPAB_RESET`, `NPCM7XX_HCVER_RESET`).
  - `NPCM7xxRegisters`: `prstvals[6]` + `boottoctrl`.
  - `NPCM7xxSDHCIState`: SysBus parent, MMIO container, `bus`, extension regs, embedded `SDHCIState`.
- **Dependencies**
  - Generic SDHCI, QOM.
- **Integration role**
  - Adds Nuvoton-specific preset/boot-timeout behavior on top of standard SDHCI emulation.
- **Risks**
  - 16-bit preset register indexing/offset handling is error-prone.
  - Reset constants must match hardware expectations for firmware compatibility.
- **Study notes**
  - Validate reset/init flow uses all defined `*_RESET` constants consistently.

---

## `sources/virtualization-containers/qemu/include/hw/sd/sd.h`

- **Purpose**
  - Core SD/MMC card and SD bus abstraction API used by controllers and card devices.
- **Important symbols/config**
  - Card status/error bit macros (`OUT_OF_RANGE`, `ILLEGAL_COMMAND`, `READY_FOR_DATA`, etc.).
  - Capability enums: physical spec version, voltage (`sd_voltage_mv_t`), UHS mode (`sd_uhs_mode_t`).
  - `SDRequest` command struct (`cmd`, `arg`, `crc`).
  - QOM types: `TYPE_SD_CARD`, `TYPE_SD_CARD_SPI`, `TYPE_EMMC`, `TYPE_SD_BUS`.
  - `SDCardClass` virtual ops: command, read/write data, readiness, voltage, bus-line/read-only/insert status, CID/CSD setup.
  - `SDBusClass` callbacks for insertion/read-only notification.
  - `sdbus_*` helper API, including `sdbus_reparent_card`.
- **Dependencies**
  - QDev/QOM core (`hw/core/qdev.h`, `qom/object.h`).
- **Integration role**
  - Defines the contract between host controllers (SDHCI/proprietary) and card models; central for command/data-plane emulation.
- **Risks**
  - API misuse can deadlock transfers (contract expects partial I/O but at least 1 byte progress).
  - Reparenting card between buses is powerful but easy to misuse if state/interrupt handling is incomplete.
- **Study notes**
  - Track which controller models use byte APIs vs bulk APIs and how they handle backpressure (`receive_ready`/`data_ready`).

---

## `sources/virtualization-containers/qemu/include/hw/sd/sdhci.h`

- **Purpose**
  - Defines generic SDHCI v2.0 host controller state used by PCI and SysBus implementations and SoC wrappers.
- **Important symbols/config**
  - `SDHCIState`: union parent (`PCIDevice`/`SysBusDevice`), `SDBus`, MMIO, DMA address spaces, timers, IRQ, full SDHCI register model, FIFO/buffer state, configurable quirks/properties.
  - Quirk flag: `SDHCI_QUIRK_NO_BUSY_IRQ`.
  - Types/checkers: `TYPE_PCI_SDHCI`, `TYPE_SYSBUS_SDHCI`, plus family tags (`TYPE_FSL_ESDHC_*`, `TYPE_IMX_USDHC`, `TYPE_S3C_SDHCI`).
  - Config fields of note: `pending_insert_quirk`, `quirks`, `sd_spec_version`, `uhs_mode`, `wp_inverted`.
- **Dependencies**
  - PCI/sysbus infra, SD bus/card core, QOM.
- **Integration role**
  - Shared engine for standards-based host behavior; vendor models embed or subclass this state and add register shims/quirks.
- **Risks**
  - Very stateful model: timers, DMA, IRQ enables/status bits can desynchronize under edge cases.
  - Dual parent union demands strict type usage (PCI vs SysBus paths).
  - Quirk handling directly affects guest-visible interrupt behavior.
- **Study notes**
  - Prioritize reset semantics and IRQ generation paths; these are common regression points.
  - Map wrapper models (Aspeed/Cadence/NPCM) to which `SDHCIState` fields they override or preset.

