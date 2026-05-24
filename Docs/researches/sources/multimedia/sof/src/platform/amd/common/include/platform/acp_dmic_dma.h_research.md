# Research: sources/multimedia/sof/src/platform/amd/common/include/platform/acp_dmic_dma.h

Source group: `group-025941-99bb80f1e933`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/common/include/platform/acp_dma.h`

- **Purpose**: Common ACP DMA interface/types for AMD platform code. Defines per-stream buffer metadata and channel-private state plus core DMA helper APIs.
- **Important symbols/configuration**:
  - `ACP_MAX_STREAMS = 8`: max stream configs stored per channel.
  - `ACP_DMA_BUFFER_PERIOD_COUNT = 2`: likely double-period buffering assumption.
  - `ACP_SYST_MEM_WINDOW = 0x4000000`: system-memory window constant used by ACP DMA mapping logic.
  - `struct acp_dma_config`: base/size/read-write pointers, transfer sizes, system buffer sizing, physical offset, probe channel.
  - `struct acp_dma_chan_data`: channel index/direction and `config[ACP_MAX_STREAMS]`.
  - APIs: `amd_dma_reconfig`, `dma_setup`, `dma_config_descriptor`, `acp_dma_get_attribute`.
- **Dependencies**: `<stdint.h>` and external SOF DMA types not defined here (`struct dma_chan_data`, `struct dma_sg_elem_array`, `struct dma`, `acp_cfg_dma_descriptor_t`).
- **Integration role**: Shared low-level contract used by ACP DMA implementations and possibly DAI/DMIC-specific wrappers.
- **Risks/notes**:
  - Fixed `ACP_MAX_STREAMS` can cause bounds assumptions across callers.
  - Several `uint32_t` address-like fields may be limiting on wider-address systems unless platform guarantees 32-bit addressing.
  - Header exposes API contracts but no ownership/lifetime/thread-safety semantics; those must be verified in source files.

## `sources/multimedia/sof/src/platform/amd/common/include/platform/acp_dmic_dma.h`

- **Purpose**: DMIC-over-ACP DMA control surface and silence-processing state for AMD platform.
- **Important symbols/configuration**:
  - `DMIC_SETTLING_TIME_MS = 360`, `DMIC_SMOOTH_TIME_MS = 40`: timing constants for DMIC signal stabilization/smoothing behavior.
  - `struct acp_dmic_silence`: sample format/channel/rate fields plus counters, coefficient, filter buffer bookkeeping, and raw buffer pointers.
  - APIs: `acp_dmic_dma_start`, `acp_dmic_dma_stop`, `acp_dmic_dma_set_config`, `acp_dmic_dma_get_attribute`.
- **Dependencies**: `<stdint.h>`, `<platform/chip_registers.h>`, and external DMA framework types (`dma_chan_data`, `dma_sg_config`, `dma`).
- **Integration role**: Platform-specific DMIC DMA backend likely used by capture pipeline setup/start/stop and capability queries.
- **Risks/notes**:
  - Raw pointer fields in `acp_dmic_silence` imply strict memory ownership/alignment requirements not documented here.
  - Time constants are compile-time fixed; tuning flexibility likely requires code changes unless overridden elsewhere.

## `sources/multimedia/sof/src/platform/amd/common/include/platform/acp_sp_dma.h`

- **Purpose**: Serial-port (SP) DAI DMA interface for ACP-based audio paths.
- **Important symbols/configuration**:
  - `SP_FIFO_SIZE = 512`: FIFO sizing constant.
  - `SP_IER_DISABLE = 0x0`: interrupt-enable register disable value.
  - APIs: start/stop/config (`acp_dai_sp_dma_*`), `get_data_size` (avail/free), `get_attribute`, `interrupt` command handling.
- **Dependencies**: `<stdint.h>`, `<platform/chip_registers.h>`, and external DMA/IRQ types (`dma_chan_data`, `dma_sg_config`, `dma`, `enum dma_irq_cmd`).
- **Integration role**: DAI driver-facing DMA shim for SP playback/capture flow control and interrupt operations.
- **Risks/notes**:
  - FIFO-size constant may be hardware-generation-specific; portability depends on matching chip register definitions.
  - Interrupt API contract depends on `enum dma_irq_cmd` semantics defined elsewhere.

## `sources/multimedia/sof/src/platform/amd/common/include/platform/ipc.h`

- **Purpose**: AMD platform IPC/IRQ host-DSP handshake API surface.
- **Important symbols/configuration**:
  - `IRQ_NUM_EXT_LEVEL3 = 3`: external IRQ level identifier used by platform interrupt plumbing.
  - Host-side status/ack/message flag accessors and clear operations.
  - DSP-side ack/message setters and DSP status query.
  - `amd_irq_handler(void *arg)` entry point.
- **Dependencies**: `<stdint.h>`, `<platform/platform.h>`.
- **Integration role**: Centralized IPC register interaction layer between host and DSP firmware logic, tied into IRQ dispatch.
- **Risks/notes**:
  - Handshake correctness relies on strict ordering of flag set/clear calls; ordering rules are not documented in this header.
  - `void *arg` IRQ handler context is opaque here; caller/callee contract must be confirmed in implementation.

