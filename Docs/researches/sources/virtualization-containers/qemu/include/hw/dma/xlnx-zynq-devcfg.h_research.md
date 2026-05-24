# Research: sources/virtualization-containers/qemu/include/hw/dma/xlnx-zynq-devcfg.h

Source group: `group-036381-1517868dd123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/dma/bcm2835_dma.h`
- **Purpose**: Declares QEMU state for Raspberry Pi BCM2835 DMA controller and per-channel register shadow.
- **Important symbols/config**: `TYPE_BCM2835_DMA`, `BCM2835_DMA_NCHANS` (16), `BCM2835DMAChan` (`cs`, `conblk_ad`, `ti`, addresses, lengths, `debug`, `irq`), `BCM2835DMAState` (`iomem0`, `iomem15`, `dma_mr`, `dma_as`, `int_status`, `enable`).
- **Dependencies**: `SysBusDevice` (`hw/core/sysbus.h`), QOM type system (`qom/object.h`), IRQ and memory/address-space abstractions.
- **Integration role**: Sysbus MMIO DMA engine model with multiple channels, likely split register windows (`iomem0` and `iomem15`) and bus-mastering through `dma_as`.
- **Risks**: Descriptor/address fields are `uint32_t` (32-bit addressing assumptions); channel state consistency and IRQ behavior depend on implementation not shown here.
- **Study notes**: Follow implementation for how control blocks (`conblk_ad`/`nextconbk`) are fetched and how `enable`/`int_status` gate channel execution.

### `sources/virtualization-containers/qemu/include/hw/dma/i8257.h`
- **Purpose**: Interface/state for Intel 8257 ISA DMA controller emulation.
- **Important symbols/config**: `TYPE_I8257`; `I8257Regs` includes current/base counters, mode/page registers, `IsaDmaTransferHandler`; `I8257State` contains controller registers (`status`, `command`, `mask`, `flip_flop`), 4 channels (`regs[4]`), BH scheduling fields, and I/O port lists. Public init API: `i8257_dma_init(Object *parent, ISABus *bus, bool high_page_enable)`.
- **Dependencies**: ISA bus/device (`hw/isa/isa.h`), ioport framework (`system/ioport.h`), QOM.
- **Integration role**: Classic ISA DMA backend for legacy devices; exposes channel and controller I/O regions and asynchronous DMA progression via bottom-half (`QEMUBH`).
- **Risks**: Flip-flop and page register semantics are historically tricky; async BH scheduling (`dma_bh_scheduled`, `running`) can hide reentrancy/order bugs.
- **Study notes**: Verify port map selection (`base`, `page_base`, `pageh_base`) and `high_page_enable` behavior against guest expectations.

### `sources/virtualization-containers/qemu/include/hw/dma/pl080.h`
- **Purpose**: Arm PrimeCell PL080/PL081 DMA controller model definition.
- **Important symbols/config**: `TYPE_PL080`, `TYPE_PL081`, `PL080_MAX_CHANNELS` (8), per-channel struct (`src`, `dest`, `lli`, `ctrl`, `conf`), controller interrupt/mask fields (`tc_*`, `err_*`), `nchannels`, recursion guard `running`, three IRQ lines (`irq`, `interr`, `inttc`), `downstream` MemoryRegion property and `downstream_as`.
- **Dependencies**: Sysbus + QOM, QEMU memory/address-space.
- **Integration role**: Sysbus DMA master with multiple interrupt outputs and configurable downstream target for bus transactions.
- **Risks**: `running` indicates recursion/reentrancy hazard; PL080 vs PL081 channel-count/behavior differences must be enforced in source.
- **Study notes**: Inspect realization/property wiring for `"downstream"` and interrupt aggregation logic to match documented DMACINTR/ERR/TC behavior.

### `sources/virtualization-containers/qemu/include/hw/dma/sifive_pdma.h`
- **Purpose**: State definition for SiFive platform DMA controller.
- **Important symbols/config**: `SIFIVE_PDMA_CHANS` (4), `SIFIVE_PDMA_IRQS` (8), `SIFIVE_PDMA_REG_SIZE` (`0x100000`), `SIFIVE_PDMA_CHAN_NO(reg)` macro (channel extraction from register offset), per-channel config/exec register shadows including 64-bit addr/byte fields.
- **Dependencies**: Sysbus only in header; QEMU IRQ and memory region types via sysbus include.
- **Integration role**: Sysbus MMIO DMA controller with two IRQs per channel and separate “next” vs “exec” transfer state.
- **Risks**: Large MMIO region and channel-number macro rely on offset conventions; mistakes in register decoding could cross-channel corrupt state.
- **Study notes**: Confirm channel state machine (`state`) transitions and mapping of 64-bit fields on 32-bit guest accesses in implementation.

### `sources/virtualization-containers/qemu/include/hw/dma/xlnx-zdma.h`
- **Purpose**: QEMU model definition for Xilinx ZynqMP generic DMA (ZDMA).
- **Important symbols/config**: `ZDMA_R_MAX` (`0x204/4`), `XlnxZDMAState` enum (`DISABLED/ENABLED/PAUSED`), descriptor union `XlnxZDMADescr` (`addr`, `size`, `attr`, raw `words[4]`), device state includes `MemTxAttrs`, DMA address space, register array + `RegisterInfo`, internal data buffer `buf[2048]`.
- **Dependencies**: Sysbus, register framework (`hw/core/register.h`), DMA attrs/types (`system/dma.h`), QOM.
- **Integration role**: Register-driven DMA engine with explicit source/destination descriptor tracking and configurable bus attributes.
- **Risks**: Union overlay/endianness and descriptor word ordering must match hardware ABI; fixed internal buffer may constrain transfer modeling edge cases.
- **Study notes**: Check how `cfg.bus_width`, `attr`, and `error` affect transfer path and IRQ assertion.

### `sources/virtualization-containers/qemu/include/hw/dma/xlnx-zynq-devcfg.h`
- **Purpose**: Model definition for Xilinx Zynq PS7 Devcfg interface, including DMA command FIFO.
- **Important symbols/config**: `TYPE_XLNX_ZYNQ_DEVCFG`, `XLNX_ZYNQ_DEVCFG_R_MAX` (`0x100/4`), FIFO length macro (`10`), `XlnxZynqDevcfgDMACmd` (`src_addr`, `dest_addr`, `src_len`, `dest_len`), device register storage plus `RegisterInfo`.
- **Dependencies**: Sysbus, register framework, QOM.
- **Integration role**: MMIO peripheral with IRQ and queued DMA command handling likely tied to configuration/data movement flows.
- **Risks**: Small fixed FIFO (`dma_cmd_fifo_num`) implies overflow/underflow corner cases; behavior depends on implementation policy not present in header.
- **Study notes**: Inspect command enqueue/dequeue and IRQ trigger conditions; verify whether command lengths are bytes/words and any alignment rules.

### `sources/virtualization-containers/qemu/include/hw/dma/xlnx_csu_dma.h`
- **Purpose**: Xilinx CSU Stream DMA model plus class-level extension hook for read behavior.
- **Important symbols/config**: `TYPE_XLNX_CSU_DMA`, `XLNX_CSU_DMA_R_MAX`, state fields for DMA master (`dma_mr`, `dma_as`, `MemTxAttrs`), stream sink integration (`StreamSink *tx_dev`), timing (`ptimer_state *src_timer`), mode flags (`width`, `is_dst`, `r_size_last_word`), callback hooks (`notify`, `notify_opaque`), class virtual `MemTxResult (*read)(...)`.
- **Dependencies**: Sysbus, register framework, ptimer, stream framework.
- **Integration role**: Hybrid DMA/stream component that can push data to stream endpoints and supports polymorphic read implementation via class method.
- **Risks**: Timer-driven and callback-driven transfer flow can introduce ordering/reentrancy bugs; subclass `read` contract correctness is critical.
- **Study notes**: Trace who sets `notify` and `tx_dev`, and how class override `read` is used across machine variants.

### `sources/virtualization-containers/qemu/include/hw/dma/xlnx_dpdma.h`
- **Purpose**: Xilinx DisplayPort DMA (DPDMA) device interface and helper APIs.
- **Important symbols/config**: `XLNX_DPDMA_REG_ARRAY_SIZE` (`0x1000 >> 2`), six host buffers `data[6]`, per-channel completion flags `operation_finished[6]`, APIs:
  - `xlnx_dpdma_start_operation(...)`
  - `xlnx_dpdma_set_host_data_location(...)`
  - `xlnx_dpdma_trigger_vsync_irq(...)`
- **Dependencies**: Sysbus, DMA types (`system/dma.h`), QOM.
- **Integration role**: DMA engine used by display pipeline emulation; external components can provide host buffer destinations and trigger VSYNC IRQ signaling.
- **Risks**: Header itself notes missing max-size safety for host buffers (explicit `XXX`), so overflow/error-signaling behavior is a known gap.
- **Study notes**: Prioritize implementation review of descriptor parsing and buffer bounds; this file explicitly exposes a potential memory-safety concern.

