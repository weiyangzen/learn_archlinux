# Research: sources/virtualization-containers/qemu/hw/net/allwinner-sun8i-emac.c

Source group: `group-036281-6bbc6bfba0b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/net/Kconfig`
- **Purpose:** Build-time feature switches for QEMU NIC models in `hw/net`, including legacy, PCI/PCIe, SoC MACs, and CAN controllers.
- **Important config patterns:** `default y if PCI_DEVICES/PCIE_DEVICES`, hard `depends on` (bus/capability gates), and `select` for shared subfeatures (`NE2000_COMMON`, `PCNET_COMMON`, `NMC93XX_EEPROM`, `PTIMER`, `CAN_BUS`).
- **Dependencies:** Encodes platform constraints (`PCI`, `PCI_EXPRESS`, `MSI_NONBROKEN`, `ISA_BUS`, `VIRTIO`), not runtime dependencies.
- **Integration role:** Controls which device sources are compiled/visible; directly affects machine/device availability.
- **Risks:** `select` can force hidden options unexpectedly; defaults may enable broad device surface unless board config is strict.
- **Study notes:** Trace each symbol into corresponding `hw/net/*.c` registration type names to map Kconfig->device object coverage.

## FILE: `sources/virtualization-containers/qemu/hw/net/allwinner-sun8i-emac.c`
- **Purpose:** SysBus emulation of Allwinner Sun8i EMAC with DMA descriptor rings and basic PHY/MII behavior.
- **Important symbols/config:** Register map enums, `FrameDescriptor`, RX/TX descriptor flags, `allwinner_sun8i_emac_receive()`, `allwinner_sun8i_emac_transmit()`, `allwinner_sun8i_emac_mii_cmd()`.
- **Dependencies:** QEMU DMA APIs (`dma_memory_read/write`), NIC backend (`qemu_new_nic`, queue callbacks), migration (`vmstate_aw_emac`), `net_checksum_calculate`.
- **Integration role:** Device type `TYPE_AW_SUN8I_EMAC`; properties include `phy-addr` and required `dma-memory` link; IRQ+MMIO sysbus wiring.
- **Risks:** Several registers are stubbed/ignored; frame filtering/hash not meaningfully implemented; TX assembly buffer is fixed-size (2048), so large chains degrade to length-error handling.
- **Study notes:** Follow descriptor ownership transitions (`DESC_STATUS_CTL`) and IRQ state (`int_sta & int_en`) first; this explains most guest-visible behavior.

## FILE: `sources/virtualization-containers/qemu/hw/net/allwinner_emac.c`
- **Purpose:** Older Allwinner EMAC + RTL8201CP PHY emulation using software FIFOs instead of external DMA descriptor rings.
- **Important symbols/config:** `AwEmacState` RX/TX FIFOs, `aw_emac_receive()`, `aw_emac_write()` TX trigger via `EMAC_TX_CTL{0,1}`, MDIO helpers `RTL8201CP_mdio_read/write`.
- **Dependencies:** `fifo8`, zlib `crc32`, NIC queue API, VMState for FIFOs and PHY state.
- **Integration role:** SysBus device `TYPE_AW_EMAC`, NIC properties plus `phy-addr`, single IRQ, 4-byte MMIO accesses.
- **Risks:** Many MII regs logged as unimplemented; FIFO space is the main backpressure model (possible packet drops under load); RX framing relies on controller-specific magic/header format.
- **Study notes:** Compare RX/TX flow with Sun8i model to understand architectural shift from FIFO-based MAC to descriptor-DMA MAC.

## FILE: `sources/virtualization-containers/qemu/hw/net/cadence_gem.c`
- **Purpose:** Full-featured Cadence GEM MAC emulation with DMA descriptor rings, multiqueue IRQs, filtering/screening, and PHY handling.
- **Important symbols/config:** Large `REG32/FIELD` register model, descriptor helpers (`tx_desc_*`, `rx_desc_*`), receive path (`gem_receive`), transmit path (`gem_transmit`), register mask tables (`regs_ro/rtc/w1c/wo`).
- **Dependencies:** Address-space DMA, checksum/crc, net backend, QEMU registerfield macros, migration state of regs/PHY/descriptor pointers.
- **Integration role:** SysBus type `TYPE_CADENCE_GEM`; configurable queue/screener counts, jumbo limit, PCS/PHY wiring, optional external DMA memory region.
- **Risks:** Very large behavior surface with partial feature coverage; screening logic assumes protocol offsets and may be fragile on malformed/short frames; queue/mask side effects are complex and easy to regress.
- **Study notes:** Start with `gem_write()` side effects and `gem_init_register_masks()`; those define authoritative semantics for readable/writable/clear-on-read bits.

## FILE: `sources/virtualization-containers/qemu/hw/net/dp8393x.c`
- **Purpose:** NS SONIC DP8393x NIC emulation (legacy/mips-era style), including CAM filtering, resource rings, and watchdog timer.
- **Important symbols/config:** SONIC register constants, command dispatcher `dp8393x_do_command()`, memory access helpers (`dp8393x_get/put`) honoring word/dword and endianness modes, RX/TX paths.
- **Dependencies:** SysBus + DMA `AddressSpace`, QEMU timers, NIC queue API, zlib crc32, migration of CAM/regs.
- **Integration role:** Device type `TYPE_DP8393X`; requires `dma_mr` link and supports `it_shift` and `big_endian` properties to match board bus layout.
- **Risks:** State machine is command-bit driven and sensitive to ordering; mixed-width/endian addressing can cause subtle guest compatibility bugs; receive resource exhaustion handling (`last_rba_is_full`) is easy to mis-handle.
- **Study notes:** Use helper combiners (`dp8393x_crda/rbwc/ttda/...`) as ground truth for 32-bit pointer math from 16-bit regs.

## FILE: `sources/virtualization-containers/qemu/hw/net/e1000.c`
- **Purpose:** PCI Intel 8254x e1000 emulation with legacy+extended descriptors, VLAN/checksum/TSO support, EEPROM+PHY emulation, and migration compatibility.
- **Important symbols/config:** `E1000State`, MMIO reg dispatch tables (`macreg_readops/writeops`), TX engine (`start_xmit/process_tx_desc/xmit_seg`), RX engine (`e1000_receive_iov`), interrupt mitigation timers (`mit_timer`, `RADV/TADV/ITR`).
- **Dependencies:** PCI DMA APIs, `e1000_common.h` register indices, `e1000x_common` helpers, MII definitions, migration subsections.
- **Integration role:** Registers multiple PCI device variants (`e1000`, `e1000-82544gc`, `e1000-82545em`), sets BARs, ROM, net client callbacks, and config-write flush behavior.
- **Risks:** Emulation is intentionally partial in places (`mac_reg_access` flags); mitigation timing is approximate; migration compatibility logic is intricate (TSO props and old-version behavior).
- **Study notes:** Read in this order: reset path -> RX/TX engines -> interrupt cause flow (`ICR/ICS/IMS`) -> migration subsections.

## FILE: `sources/virtualization-containers/qemu/hw/net/e1000_common.h`
- **Purpose:** Shared enum mapping hardware register offsets to dword-indexed array slots for e1000/e1000e-related code.
- **Important symbols/config:** `defreg(x)` macro and large enum of canonical/alias register indices.
- **Dependencies:** `e1000_regs.h` address macros.
- **Integration role:** Central index contract used by MMIO dispatch tables and `mac_reg[]` access across implementations.
- **Risks:** Alias-heavy list can hide collisions or accidental misuse of address-vs-index constants.
- **Study notes:** Treat this as the index namespace; hardware byte offsets must be shifted (`>>2`) before lookup.

## FILE: `sources/virtualization-containers/qemu/hw/net/e1000_regs.h`
- **Purpose:** Register address/bitfield definitions and descriptor structs for Intel e1000-family emulation (plus some cross-gen helpers).
- **Important symbols/config:** `E1000_*` CSR offsets, masks/parsing macros (IVAR/PSRCTL/etc.), PHY register constants, `struct e1000_tx_desc`, TX checksum option bits.
- **Dependencies:** Includes `e1000x_regs.h` for shared/extended definitions.
- **Integration role:** Low-level spec vocabulary consumed by `e1000_common.h`, `e1000.c`, and e1000e core code.
- **Risks:** Mixes base and extended-generation constants; not every defined register is implemented in each device model.
- **Study notes:** Keep this file as reference only; behavior truth lives in device C files’ read/write handlers.

## FILE: `sources/virtualization-containers/qemu/hw/net/e1000e.c`
- **Purpose:** PCIe Intel 82574L device wrapper that wires BARs/capabilities/MSI/MSI-X/network peer/migration around `e1000e_core`.
- **Important symbols/config:** `E1000EState`, MMIO/IO proxy handlers (`e1000e_core_read/write`), MSI-X init/cleanup, net peer init with vnet-hdr probing, VMState blocks for core/timers/queues.
- **Dependencies:** `e1000e_core.h` (main datapath logic), PCIe/MSI/MSI-X frameworks, net/tap/vnet APIs, migration framework.
- **Integration role:** Type `TYPE_E1000E` as PCIe endpoint; properties for subsystem IDs, virtio-header usage, VET init, and timadj migration.
- **Risks:** Wrapper-core contract is strict; migration forbids changed subsystem IDs; `disable_vnet_hdr` changes offload path semantics and can affect performance/compat.
- **Study notes:** For behavior debugging, split analysis into wrapper lifecycle (this file) vs datapath/control logic (`e1000e_core.*`).

