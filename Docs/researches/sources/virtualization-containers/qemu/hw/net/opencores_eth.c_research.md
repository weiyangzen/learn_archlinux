# Research: sources/virtualization-containers/qemu/hw/net/opencores_eth.c

Source group: `group-036285-5e4fc0c4a4a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/lance.c`
- **Purpose:** SysBus wrapper for AMD PC-Net/LANCE on SPARC (`TYPE_LANCE`), reusing shared `pcnet` core.
- **Important symbols/config:** `lance_mem_ops` (16-bit native-endian MMIO), `parent_lance_reset` GPIO reset input, `lance_properties` (`dma` link + NIC props), `vmstate_lance` version 3.
- **Dependencies:** `hw/net/lance.h` (`SysBusPCNetState`), `pcnet_*` core APIs, `ledma_memory_read/write` from SPARC DMA path.
- **Integration role:** Bridges board wiring (MMIO, IRQ, DMA callbacks, reset line, bootindex) to common PCNet emulation.
- **Risks:** Access size is fixed to 2 bytes; wrong bus hookup or DMA link misconfiguration can silently break guest networking.
- **Study notes:** Compare with `pcnet-pci.c` to understand what is core vs transport/bus glue.

### `sources/virtualization-containers/qemu/hw/net/lasi_i82596.c`
- **Purpose:** PA-RISC LASI LAN front-end around shared Intel i82596 core.
- **Important symbols/config:** PA-specific offsets (`PA_*`), split-word write handling via `last_val/val_index`, SeaBIOS helper at `PA_GET_MACADDR`, big-endian 32-bit MMIO ops.
- **Dependencies:** `i82596_common_init`, `i82596_ioport_{readw,writew}`, `address_space_memory` for firmware MAC copyout.
- **Integration role:** Emulates LASI register semantics and translates them into generic i82596 device operations.
- **Risks:** `SWAP32` macro is unused; split-write sequencing logic is subtle and guest-order dependent; `user_creatable=false` limits standalone usage.
- **Study notes:** Check PA firmware/SeaBIOS interactions around `PA_GET_MACADDR` when debugging boot-time NIC discovery.

### `sources/virtualization-containers/qemu/hw/net/mcf_fec.c`
- **Purpose:** ColdFire FEC NIC model with descriptor-driven TX/RX and MII register emulation.
- **Important symbols/config:** `mcf_fec_state`, many FEC interrupt/status bits, descriptor format `mcf_fec_bd`, MIB counters (`mib[64]`), `FEC_MAX_FRAME_SIZE`.
- **Dependencies:** Physical memory helpers (`cpu_physical_memory_*`), `qemu_send_packet`, `mii.h` constants, zlib `crc32`.
- **Integration role:** Full sysbus NIC endpoint for ColdFire machines, including IRQ fanout (`irq[FEC_NUM_IRQ]`) and DMA ring walking.
- **Risks:** Multiple TODOs (loopback/hash filtering/MIB control), fixed-size frame buffer truncation behavior, descriptor loop guard (`FEC_MAX_DESC`) prevents hangs but may mask guest bugs.
- **Study notes:** RX path (`mcf_fec_receive`) is central: buffer space probing, CRC append, descriptor advancement, and IRQ generation.

### `sources/virtualization-containers/qemu/hw/net/meson.build`
- **Purpose:** Build wiring for all `hw/net` device sources by config symbols.
- **Important symbols/config:** `CONFIG_LANCE`, `CONFIG_LASI_82596`, `CONFIG_COLDFIRE`, `CONFIG_NE2000_*`, `CONFIG_NPCM7XX/8XX`, shared `net_{tx,rx}_pkt.c` for several PCI NICs.
- **Dependencies:** Meson feature symbols generated from QEMU config/targets.
- **Integration role:** Decides which device models compile into system emulators and which helpers are reused.
- **Risks:** Mis-set config gates can drop required files or duplicate helper inclusion assumptions.
- **Study notes:** Use this file as the map from source file to target enablement.

### `sources/virtualization-containers/qemu/hw/net/msf2-emac.c`
- **Purpose:** SmartFusion2 EMAC model with DMA descriptors, MAC filtering, and embedded PHY register emulation.
- **Important symbols/config:** registerfield definitions (`REG32/FIELD`), descriptor `EmacDesc`, IRQ synthesis via `DMA_IRQ_MASK/IRQ`, `ahb-bus` link property.
- **Dependencies:** `address_space_*` on `dma_as`, `mii.h`, NIC core APIs, migration state (`vmstate_msf2_emac`).
- **Integration role:** SysBus NIC for SoC platforms; requires external AHB memory region link for DMA.
- **Risks:** TX marks `UNDERRUN` and disables DMA at end unconditionally; simplistic FIFO/timing behavior; RX overflow disables RX DMA.
- **Study notes:** Validate guest driver expectations around `DMA_{TX,RX}_STATUS` packet counters and W1C-like decrement semantics.

### `sources/virtualization-containers/qemu/hw/net/mv88w8618_eth.c`
- **Purpose:** Marvell MV88W8618 (MusicPal) Ethernet model with ring descriptors and minimal PHY register surface.
- **Important symbols/config:** MMIO offsets (`MP_ETH_*`), RX/TX descriptor structs, queue arrays (`tx_queue`, `rx_queue`, `cur_rx`), optional 2-byte suffix (`vlan_header`).
- **Dependencies:** DMA helpers via `AddressSpace`, `qemu_send_packet`, NIC API, `dma-memory` link property.
- **Integration role:** Board-specific sysbus NIC used by MusicPal platform emulation.
- **Risks:** RX scans circular rings and accepts first owned fitting buffer only; interrupt clear behavior (`s->icr &= value`) is unusual and easy to misread.
- **Study notes:** Trace queue pointer progression (`CRDP*`, `CTDP*`, `cur_rx`) when packet loss occurs.

### `sources/virtualization-containers/qemu/hw/net/ne2000-isa.c`
- **Purpose:** ISA bus wrapper for generic `ne2000` core.
- **Important symbols/config:** device state with `iobase`/`irq` properties, VMState wrapper, explicit bootindex property visitor handlers.
- **Dependencies:** `ne2000_setup_io`, `ne2000_reset`, ISA IO/IRQ registration.
- **Integration role:** Exposes NE2000 on legacy ISA systems with configurable port/IRQ.
- **Risks:** Minimal validation beyond bootindex checks; relies on core behavior entirely.
- **Study notes:** Good example of legacy QOM property getter/setter style.

### `sources/virtualization-containers/qemu/hw/net/ne2000-pci.c`
- **Purpose:** PCI wrapper for shared NE2000 logic (`RTL8029` identity).
- **Important symbols/config:** BAR0 IO region (0x100), vendor/device IDs, ROM file `efi-ne2k_pci.rom`, VMState v3.
- **Dependencies:** `ne2000.c` core, PCI IRQ allocation, NIC APIs.
- **Integration role:** Presents NE2000 as conventional PCI NIC for older guests/firmware.
- **Risks:** Very thin wrapper; lifecycle correctness depends on core and proper `exit` cleanup (`qemu_del_nic`, `qemu_free_irq`).
- **Study notes:** Compare with ISA variant to separate bus concerns from protocol emulation.

### `sources/virtualization-containers/qemu/hw/net/ne2000.c`
- **Purpose:** Core NE2000/8390 emulation: registers, onboard RAM, DMA engine, TX/RX datapath, IRQ logic.
- **Important symbols/config:** register constants (`E8390_*`, `EN0_*`...), ISR/TSR/RSR bits, ring memory layout (`NE2000_PMEM_*`), VMState with compatibility `post_load`.
- **Dependencies:** QEMU net layer, tracing, checksum/hash helpers (`net_crc32`), memory region IO callbacks.
- **Integration role:** Shared by both ISA and PCI front-ends.
- **Risks:** Legacy emulation quirks and hacks for old guests; many implicit hardware assumptions (alignment/wrap semantics), potential corner cases in remote DMA/address wrap.
- **Study notes:** Start with `ne2000_receive`, `ne2000_ioport_write`, and ASIC DMA helpers to understand guest-visible behavior.

### `sources/virtualization-containers/qemu/hw/net/ne2000.h`
- **Purpose:** Public state/API for NE2000 core and wrappers.
- **Important symbols/config:** `NE2000State` fields (register state, RAM, NIC/IRQ handles), memory size macros, exported helpers.
- **Dependencies:** `net/net.h`, QEMU memory types.
- **Integration role:** Contract between `ne2000.c` and bus-specific devices.
- **Risks:** Struct layout is migration-sensitive through VMState definitions in source.
- **Study notes:** Keep this open while reading `ne2000.c` for field meaning.

### `sources/virtualization-containers/qemu/hw/net/net_rx_pkt.c`
- **Purpose:** Generic RX packet parsing/analysis utilities (VLAN strip, protocol decode, checksum validation/fixups, RSS hash input preparation).
- **Important symbols/config:** `NetRxPkt` context, `net_rx_pkt_attach_iovec(_ex)`, `net_rx_pkt_calc_rss_hash`, `net_rx_pkt_validate_{l3,l4}_csum`, SCTP CRC path.
- **Dependencies:** `net/eth.h`, `net/checksum.h`, `net/tap.h`, `crc32c`, iovec utilities.
- **Integration role:** Shared helper for advanced NIC models with offload/RSS features.
- **Risks:** Heavy reliance on previously parsed offsets/protocol state; invalid/incomplete iov can produce false negatives.
- **Study notes:** Call ordering matters: attach/parse before checksum/RSS queries.

### `sources/virtualization-containers/qemu/hw/net/net_rx_pkt.h`
- **Purpose:** API surface for RX packet helper abstraction.
- **Important symbols/config:** `NetRxPktRssType`, attach/parse/getter/checksum APIs, inline helper `net_rx_pkt_attach_data`.
- **Dependencies:** `net/eth.h` and iovec types.
- **Integration role:** Stable interface consumed by NIC backends.
- **Risks:** Misuse (e.g., checksum calls before parse) is possible; header documents behavior but not strict runtime guards for all paths.
- **Study notes:** Useful checklist of supported RX offload operations.

### `sources/virtualization-containers/qemu/hw/net/net_tx_pkt.c`
- **Purpose:** Generic TX packet builder/parser/offload helper, including software checksum and GSO/fragmentation fallback.
- **Important symbols/config:** `NetTxPkt` context, header parsing, virtio header construction, `net_tx_pkt_send_custom`, TCP/UDP fragmentation pipeline.
- **Dependencies:** `net/eth`, checksum utils, virtio-net header semantics, optional PCI DMA mapping helper.
- **Integration role:** Shared infrastructure for modern emulated NICs that need consistent offload behavior across backends.
- **Risks:** Complex fragmentation paths; correctness depends on parsed header lengths and fragment accounting.
- **Study notes:** Key decision path is `net_tx_pkt_send_custom`: offload-capable backend vs software path.

### `sources/virtualization-containers/qemu/hw/net/net_tx_pkt.h`
- **Purpose:** Public API for TX packet abstraction.
- **Important symbols/config:** init/reset/add-fragment/parse/send/checksum methods, callback typedefs, PCI fragment helpers.
- **Dependencies:** `net/eth.h`, DMA address types.
- **Integration role:** Contract used by NIC models to implement transmit datapaths cleanly.
- **Risks:** Caller must enforce lifecycle (`init`/`reset`/`uninit`) and fragment ownership callbacks.
- **Study notes:** Read alongside `net_tx_pkt.c` to map required call sequences.

### `sources/virtualization-containers/qemu/hw/net/npcm7xx_emc.c`
- **Purpose:** Nuvoton NPCM7xx EMC (10/100) model with descriptor DMA, filtering, and split TX/RX IRQ lines.
- **Important symbols/config:** large unsupported-feature list, register file `regs[]`, descriptor read/write helpers, `MISTA/MIEN` interrupt synthesis, CAM0-only filtering.
- **Dependencies:** DMA memory APIs, zlib `crc32`, net packet classification helpers, migration.
- **Integration role:** SoC NIC for NPCM7xx machines; interacts with guest descriptors in system memory.
- **Risks:** Many intentional gaps (MII, multiple CAM entries, duplex modes, FIFOs); driver compatibility depends on unsupported paths not being required.
- **Study notes:** TX (`emc_try_send_next_packet`) and RX (`emc_receive`) are robustly instrumented and the best debug entry points.

### `sources/virtualization-containers/qemu/hw/net/npcm_gmac.c`
- **Purpose:** Nuvoton NPCM7xx/8xx GMAC model (newer gigabit path) with DMA descriptors and minimal MDIO/PHY behavior.
- **Important symbols/config:** extensive `REG32` map, cold-reset table, phy init table, DMA status state-machine fields, checksum insertion handling on TX descriptors.
- **Dependencies:** `mii.h`, DMA APIs, checksum utilities, migration, tracing.
- **Integration role:** Primary higher-speed MAC model for NPCM boards; separate from older EMC model.
- **Risks:** Unsupported timestamping and partial MII/PTP behavior; RX/TX descriptor logic is complex and easy to regress.
- **Study notes:** Inspect `gmac_update_irq`, `gmac_receive`, and `gmac_try_send_next_packet` for interrupt/dataflow correctness.

### `sources/virtualization-containers/qemu/hw/net/npcm_pcs.c`
- **Purpose:** Minimal NPCM8xx PCS companion block; mostly register defaults + soft reset via indirect register banks.
- **Important symbols/config:** indirect base selector (`NPCM_PCS_IND_AC_BA`), banked arrays (`sr_ctl`, `sr_mii`, `sr_tim`, `vr_mii`), reset bit `SR_MII_CTRL.RST`.
- **Dependencies:** registerfield macros, migration, sysbus MMIO.
- **Integration role:** Enables Linux GMAC bring-up expectations even without full PCS functionality.
- **Risks:** Explicitly incomplete functional model; only enough for init/boot paths.
- **Study notes:** Treat as boot-enablement stub, not a full PCS/SerDes implementation.

### `sources/virtualization-containers/qemu/hw/net/opencores_eth.c`
- **Purpose:** OpenCores 10/100 MAC + subset PHY model with separate register and descriptor MMIO regions.
- **Important symbols/config:** many register bitfields/macros, `Mii` submodel, descriptor ring in `desc[128]`, TX/RX descriptor flags (`TXD_*`, `RXD_*`).
- **Dependencies:** `cpu_physical_memory_*`, `mii.h`, net layer, multicast hash via `net_crc32`.
- **Integration role:** SysBus NIC for OpenCores-based SoCs.
- **Risks:** Feature interactions are bit-driven and dense; optional `RECSMALL` intentionally disabled due to Linux TAP behavior.
- **Study notes:** RX admission (`open_eth_receive`) combines promiscuous/hash/filter logic and descriptor ownership checks.

### `sources/virtualization-containers/qemu/hw/net/pcnet-pci.c`
- **Purpose:** PCI frontend for shared AMD PCNet core (`pcnet.c`), supporting IO + MMIO BARs and PCI DMA callbacks.
- **Important symbols/config:** APROM window handling (`pcnet_aprom_*`), BAR0 IO + BAR1 MMIO, PCI IDs/ROM, VMState includes PCI device + core state.
- **Dependencies:** PCI subsystem, `pcnet_*` common core, DMA read/write wrappers, timer/NIC lifecycle.
- **Integration role:** Standard PCI AMD LANCE/PCNet device used by many legacy guests.
- **Risks:** Mixed-width IO semantics depend on `BCR_DWIO`; incorrect guest access sizes may read all-ones and cause subtle driver issues.
- **Study notes:** Pair with `lance.c` to see how the same core is adapted for PCI vs SysBus/SPARC DMA.

