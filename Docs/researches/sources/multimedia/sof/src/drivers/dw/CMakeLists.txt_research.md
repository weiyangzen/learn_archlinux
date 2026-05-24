# Research: sources/multimedia/sof/src/drivers/dw/CMakeLists.txt

Source group: `group-025838-c6940946717b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/drivers/dw/CMakeLists.txt`
- **Purpose**: Build-time source selection for Synopsys DesignWare (`dw`) drivers in SOF.
- **Important config gates**:
  - `CONFIG_DW_DMA` -> adds `dma.c`
  - `CONFIG_DW_GPIO` -> adds `gpio.c`
  - `CONFIG_DW_SPI` -> adds `ssi-spi.c`
- **Integration role**: Ties Kconfig feature flags to actual driver compilation units; no logic beyond conditional inclusion.
- **Risks**: Mis-set Kconfig flags can silently exclude required drivers and cause runtime probe failures elsewhere.
- **Study notes**: Cross-check platform defconfigs to ensure `DW` subfeatures match hardware and expected IPC/audio paths.

## `sources/multimedia/sof/src/drivers/dw/Kconfig`
- **Purpose**: Defines feature toggles for DesignWare driver family.
- **Important symbols**:
  - `DW` (top-level capability guard)
  - `DW_DMA` (DMA controller support)
  - `DW_DMA_AGGREGATED_IRQ` (platform model where IRQ is per-controller, not per-channel)
  - `DW_SPI`, `DW_GPIO` (SPI/GPIO support toggles)
- **Dependencies/configuration model**: `DW_DMA/DW_SPI/DW_GPIO` are scoped under `if DW`; all default `n`.
- **Integration role**: Canonical enablement layer for the `dw` driver subtree, consumed by CMake and `#if CONFIG_*` in source.
- **Risks**: `DW_DMA_AGGREGATED_IRQ` behavior is platform-sensitive; wrong setting can break IRQ handling semantics.
- **Study notes**: Verify where `select DW` occurs in platform Kconfig and how aggregated IRQ is handled in platform IRQ glue.

## `sources/multimedia/sof/src/drivers/dw/dma.c`
- **Purpose**: Full DesignWare DMA engine implementation for SOF DMA API (`dma_ops`), covering channel lifecycle, descriptor programming, interrupts, and buffer position accounting.
- **Important symbols/structures**:
  - `struct dw_dma_ptr_data`: software pointer tracking (`current_ptr/start/end/hw_ptr/buffer_bytes`)
  - `struct dw_dma_chan_data`: per-channel private state (`lli`, current LLI, cfg regs, ptr state)
  - `dw_dma_ops`: exported ops table (`channel_get/put/start/stop/pause/release/copy/status/set_config/...`)
  - `DW_DMA_BUFFER_PERIOD_COUNT`: depends on `CONFIG_DMA_HW_LLI`
- **Key configuration/compile-time branches**:
  - `CONFIG_DMA_HW_LLI`: hardware LLP mode vs SW reload path
  - `!CONFIG_DMA_HW_LLI`: notifier callback `dw_dma_chan_reload_lli_cb()` reloads next LLI in IRQ context
  - `CONFIG_DMA_SUSPEND_DRAIN`: suspend+drain FIFO before stop
  - `CONFIG_DMA_FIFO_PARTITION`: FIFO partition setup
  - `__ZEPHYR__`: cache maintenance differences
- **Core flow**:
  - `probe` allocates channels + per-channel private data, enables DMAC clock (`pm_runtime_get_sync`), runs `dw_dma_setup`.
  - `set_config` builds LLI chain from SG list, configures widths/direction/handshake, sets cyclic/end behavior, updates cache.
  - `start/stop/pause/release/copy` drive transfer state machine with strict `COMP_STATE_*` transitions.
  - `get_data_size` computes avail/free with ring-pointer math and optional xrun detection in HW-LLI mode.
- **Dependencies**:
  - SOF DMA core (`sof/lib/dma.h`), notifier, PM runtime, cache ops, spinlocks/atomic, platform DW hooks (`platform_dw_dma_*`), DW register macros from `sof/drivers/dw-dma.h`.
- **Integration role**:
  - Shared DMA backend used by host, DAI, and IPC page-table copy clients (as noted in file header).
  - Platform-specific behavior delegated through `platform_dw_dma_*` helpers.
- **Risks**:
  - Concurrency/state races around start/stop/reload if upper layers violate lifecycle expectations.
  - Descriptor/cache coherency bugs are sensitive to alignment and OS path (`Zephyr` vs non-`Zephyr`).
  - Pointer-based full/empty disambiguation in size calculations can misbehave if HW pointer reads are inconsistent.
  - Error paths in probe/config are complex; partial allocation cleanup must remain correct.
- **Study notes**:
  - Trace `platform_dw_dma_*` implementations next to understand class/transfer-size encoding and LLP register semantics.
  - Review IRQ top-half/bottom-half wiring to see how `DMA_IRQ_*` commands and notifier callbacks are dispatched.

## `sources/multimedia/sof/src/drivers/dw/gpio.c`
- **Purpose**: Minimal DesignWare GPIO backend (`gpio_get/probe/read/write/configure`) for SOF.
- **Important symbols**:
  - Registers: `PORTA_DAT_REG`, `PORTA_DIR_REG`, `PORTA_CTL_REG` (CTL currently unused)
  - Singleton device: `static struct gpio dw_gpio = { .base = DW_GPIO_BASE }`
- **Dependencies**:
  - Generic GPIO API (`sof/drivers/gpio.h`)
  - IOMUX integration (`iomux_get`, `iomux_configure`) via `gpio_data[port]` pin metadata
  - MMIO access helpers (`io_reg_*`)
- **Integration role**: Provides platform GPIO control (notably used by SPI driver for host IRQ signaling).
- **Risks**:
  - No explicit bounds checks on `port`; relies on caller/platform tables.
  - Only supports `id == 0` in `gpio_get`; multi-instance platforms need extension.
  - `PORTA_CTL_REG` is defined but unused; mode assumptions are implicit.
- **Study notes**:
  - Inspect platform `gpio_data` and mux tables to confirm valid port mapping and electrical mode defaults.

## `sources/multimedia/sof/src/drivers/dw/ssi-spi.c`
- **Purpose**: DesignWare SSI SPI-slave transport using DMA for SOF IPC exchange with host.
- **Important symbols/state**:
  - `struct spi`: aggregates GPIO, DMA channels, RX/TX buffers, platform data, IPC state, completion task.
  - `enum IPC_STATUS { IPC_READ, IPC_WRITE }`: ISR/task-side state machine.
  - `SPI_BUFFER_SIZE = 256`; fixed transfer staging buffers.
  - Register programming macros for CTRLR0/DMACR/thresholds and SPI mode bits.
- **Core behavior**:
  - `spi_probe` acquires DMA engines/channels, GPIO, enables SPI clock, allocates RX/TX DMA buffers, then `spi_slave_init`.
  - `spi_slave_init` arms RX DMA for IPC header, initializes LL task `spi_completion_work`.
  - `spi_completion_work`:
    - `IPC_READ`: invalidates RX cache, writes payload to hostbox, schedules IPC processing.
    - `IPC_WRITE`: stops TX, reconfigures back to RX header reception.
  - `spi_push` switches RX->TX, copies outbound message, writebacks cache, starts TX DMA/SPI, pulses GPIO IRQ to notify master.
- **Dependencies**:
  - SOF DMA legacy APIs, scheduler/LL tasking, IPC scheduler/mailbox, GPIO/IOMUX, cache ops, platform SPI data (`spi_platform_data` with base + FIFO handshakes).
- **Integration role**:
  - Acts as an alternative control-plane transport path (SPI slave IPC) bridging DSP and host.
  - Relies on DW DMA driver and DW GPIO driver at runtime.
- **Risks**:
  - Fixed 256-byte buffer can reject larger payloads (`-ENOBUFS`) and requires fragmentation upstream.
  - RX/TX direction switching and timing (`wait_delay(1)`) are hardware-sensitive.
  - Limited teardown/cleanup path shown (no full remove/uninstall for allocated channels/buffers in this file).
  - Error logs are terse (`"eSp"`, `"ePs"`), reducing diagnosability.
- **Study notes**:
  - Follow DMA completion event wiring to confirm exactly when `spi_completion_work` is triggered.
  - Verify platform handshake IDs and GPIO IRQ polarity/width against board integration docs.

