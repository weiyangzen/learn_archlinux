# Research: sources/virtualization-containers/qemu/hw/net/igb_common.h

Source group: `group-036283-ed8f88d6d5c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/net/ftgmac100.c`
- **Purpose:** Emulates Faraday FTGMAC100 MAC + PHY behavior (descriptor DMA TX/RX, MMIO regs, IRQs, link/MII handling), and also defines a separate AST2600 Aspeed MII controller device that proxies PHY ops to FTGMAC100.
- **Important symbols/configuration:** `FTGMAC100_*` register/bit macros, `FTGMAC100Desc`, descriptor ownership bits (`TXDMA_OWN`, `RXPKT_RDY`), `ftgmac100_do_tx`, `ftgmac100_receive`, `do_phy_ctl`/`do_phy_new_ctl`, `ftgmac100_filter`, `FTGMAC100State` VMState fields, properties `aspeed` and `dma64`.
- **Dependencies:** QEMU net core (`qemu_new_nic`, queues, packet send/flush), DMA API (`dma_memory_read/write`), MII constants/helpers, migration VMState, sysbus/MMIO framework, zlib `crc32`, checksum helper (`net_checksum_calculate`).
- **Integration role:** SysBus NIC model used by machines (notably Aspeed variants) with optional 64-bit descriptor address extension and optional separate Aspeed MII MMIO block.
- **Risks:** Several registers/features are logged as unimplemented (HPTX/MACSR, partial PHY pages), RX polling timing is informational only, descriptor handling relies on guest-provided ring layout and can drop/truncate on malformed descriptors/oversize frames; PHY IRQ model is simplified (polling-oriented comment).
- **Study notes:** Start from `ftgmac100_write` (control plane), then TX path (`NPTXPD` -> `ftgmac100_do_tx`) and RX path (`ftgmac100_receive`), then migration fields and `realize` for device variants.

### `sources/virtualization-containers/qemu/hw/net/i82596.c`
- **Purpose:** Full Intel i82596 (Apricot/PA-RISC style) emulation with CU/RU state machines, command processing, descriptor-based TX/RX, filtering, stats, throttling, queueing, and LASI port interface.
- **Important symbols/configuration:** SCB/CU/RU constants (`SCB_CUC_*`, `SCB_RUC_*`, `CU_*`, `RX_*`), command bits (`CMD_FLEX`, `CMD_EOL`, `CMD_SUSP`, `CMD_INTR`), config-byte macros (`I596_*`), descriptor structs (`i82596_*_descriptor`), `i82596_translate_address`, `command_loop`, `examine_scb`, `signal_ca`, timers (`i82596_bus_throttle_timer`, `i82596_flush_queue_timer`).
- **Dependencies:** QEMU timers, net core, system physical memory helpers (`lduw_be_phys`, `address_space_read/write`), tracepoints, zlib `crc32`, VMState migration.
- **Integration role:** Core logic shared by machine-specific wrappers via `i82596_common_init`, I/O port entrypoints (`i82596_ioport_writew/readw`), polling hook, and net callbacks (`i82596_receive`, `i82596_can_receive`).
- **Risks:** Heavy reliance on fixed memory offsets and big-endian memory helpers increases maintenance fragility; many error paths mark partial completion and continue, so guest-visible edge cases depend on descriptor correctness; debug `printf` in dump/init path can leak noisy host logs; command/RU interaction is complex and prone to subtle state bugs.
- **Study notes:** Read in this order: reset/init, address translation modes, TX flow (`i82596_transmit`), RX flow (`i82596_receive_packet`), command engine (`examine_scb` + `command_loop`), then timers/queue flushing and migration fields.

### `sources/virtualization-containers/qemu/hw/net/i82596.h`
- **Purpose:** Public state/ABI header for i82596 emulation.
- **Important symbols/configuration:** Device constants (`I82596_IOPORT_SIZE`, port opcodes), queue/buffer sizing (`PACKET_QUEUE_SIZE`, `PKT_BUF_SZ`), full `I82596State` layout (SCB/CU/RU state, stats, timers, packet queue), exported entrypoints (`i82596_receive`, `i82596_poll`, `i82596_common_init`), `vmstate_i82596`.
- **Dependencies:** QEMU memory/address-space headers and net device types.
- **Integration role:** Contract between core implementation and board/device wrappers; migration compatibility depends on field stability/order matching `.c` VMState.
- **Risks:** Struct is large and tightly coupled to migration schema; any field type/order drift can break migration compatibility.
- **Study notes:** Keep this header beside `vmstate_i82596` while reviewing changes; verify added fields are mirrored in VMState.

### `sources/virtualization-containers/qemu/hw/net/igb.c`
- **Purpose:** PCIe Intel 82576 (`igb`) device wrapper that wires QEMU PCI/NIC/MSI-X/SR-IOV infrastructure to shared `igb_core` logic.
- **Important symbols/configuration:** `IGBState`, BAR layout (`E1000E_*_IDX/SIZE`), config write hook `igb_write_config`, MMIO/IO ops (`igb_mmio_*`, `igb_io_*`), net callbacks (`igb_nc_*`), EEPROM template `igb_eeprom_template`, realize/uninit/reset/migration hooks, property `x-pcie-flr-init`.
- **Dependencies:** PCIe core/capabilities (`msi`, `msix`, AER, ARI, SR-IOV, FLR), QEMU net stack, `igb_core.h`/`igb_common.h`, migration VMState for PCI + core state.
- **Integration role:** Front-end device model registered as `TYPE_IGB`; delegates packet datapath/register semantics to `igb_core`, while managing platform-facing PCI capabilities and BARs.
- **Risks:** Capability init/teardown ordering must stay consistent (especially SR-IOV/MSI-X); IO window register-index filtering returns warnings/zero for unsupported ranges, which may hide guest misprogramming; correctness heavily depends on `igb_core` behavior not shown here.
- **Study notes:** Treat this file as glue/lifecycle code; deep functional behavior is in `igb_core*`.

### `sources/virtualization-containers/qemu/hw/net/igb_common.h`
- **Purpose:** Shared constants and register-index enum generation for igb/igbvf models.
- **Important symbols/configuration:** `TYPE_IGBVF`, VF BAR indices/sizes, macro family `defreg*` mapping `E1000_*` byte offsets to dword indices, large enum of register indices consumed by core logic, MMIO API declarations (`igb_mmio_read/write`, `igb_vf_reset`).
- **Dependencies:** `igb_regs.h` for raw register definitions.
- **Integration role:** Canonical register namespace bridge between datasheet-style `E1000_*` offsets and array-indexed core register storage/access.
- **Risks:** Macro-generated enum is dense and easy to break when adding/removing regs; aliases and indexed forms can introduce subtle collisions if not audited.
- **Study notes:** When debugging register accesses, convert between byte offset and enum index via `>> 2` convention used by `defreg`.

