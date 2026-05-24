# Research: sources/virtualization-containers/qemu/hw/sd/sdmmc-internal.h

Source group: `group-036323-d3a1b9c6713e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/sd/sdhci.c`

**Purpose**
- Emulates an SD Host Controller Interface (SDHCI, primarily spec v2/v3) with MMIO registers, IRQ behavior, PIO/SDMA/ADMA data paths, migration state, and board/vendor quirks.

**Important symbols/configuration**
- Core lifecycle: `sdhci_initfn`, `sdhci_common_realize`, `sdhci_reset`, `sdhci_poweron_reset`, `sdhci_common_class_init`.
- MMIO surface: `sdhci_read`, `sdhci_write`, `sdhci_mmio_ops`.
- Command/data flow: `sdhci_send_command`, `sdhci_data_transfer`, `sdhci_end_transfer`.
- PIO data path: `sdhci_read_dataport`, `sdhci_write_dataport`, block helpers.
- DMA paths: `sdhci_sdma_transfer*`, `sdhci_do_adma`, `get_adma_description`.
- Interrupt logic: `sdhci_slotint`, `sdhci_update_irq`, insertion timer handling.
- Capability validation: `sdhci_check_capareg`, `sdhci_check_capab_freq_range`.
- Variants/quirks:
  - Freescale eSDHC BE/LE (`esdhc_read/write`, hostctl/TRNMOD remapping, endian-specific MMIO ops).
  - i.MX uSDHC setup (`imx_usdhc_init`).
  - Samsung S3C extra-register ignore shim.
- Properties: common SDHCI props + `pending-insert-quirk`, `dma` link, `wp-inverted`.
- Migration: `sdhci_vmstate` plus optional subsection `sdhci_pending_insert_vmstate`.

**Dependencies**
- SD bus backend: `sdbus_*` command/data/line/voltage APIs.
- QEMU infra: timers, DMA memory API, `AddressSpace`, `MemoryRegion`, QOM type system, IRQ API, VMState migration.
- Trace/logging: `trace_sdhci_*`, `qemu_log_mask`.

**Integration role**
- Acts as the shared SD host controller backend for multiple machine/device types (generic sysbus SDHCI and vendor-specific derivatives), translating guest register operations into SD bus operations and DMA memory traffic.

**Risks**
- High state complexity across command inhibit bits, stop-at-gap state, timer-rescheduled ADMA chunks, and IRQ masking/signaling can cause subtle guest-visible regressions.
- DMA descriptor parsing assumes little-endian descriptor layout; mismatches can break guest DMA flows.
- Vendor register remapping (especially eSDHC hostctl/TRNMOD behavior) is fragile and tightly coupled to Linux driver quirks.
- Migration correctness depends on transient state/timers and buffer contents being restored consistently.

**Study notes**
- Read in this order: reset/init path -> MMIO write path (`TRNMOD/CMDREG`, `BLKSIZE`, interrupt regs) -> transfer engines (PIO/SDMA/ADMA) -> variant wrappers.
- Focus on where interrupts are status-gated (`*stsen`) vs signal-gated (`*sigen`) to understand why pending bits may exist without IRQ line assertion.

---

## `sources/virtualization-containers/qemu/hw/sd/sdmmc-internal.h`

**Purpose**
- Internal shared constants for SD/MMC card emulation, especially eMMC `EXT_CSD` indices and RPMB request/response/result codes.

**Important symbols/configuration**
- Type declaration: `TYPE_SDMMC_COMMON`, `DECLARE_OBJ_CHECKERS(SDState, SDCardClass, ...)`.
- `EXT_CSD_*` indices split roughly into:
  - Mode/config fields (host-writable or mixed R/W).
  - Properties/capability fields (read-only capabilities and sizes).
- Partition config masks: `EXT_CSD_PART_CONFIG_*`.
- Reliable write flags: `EXT_CSD_WR_REL_PARAM_*`.
- RPMB protocol constants: request IDs, `RPMB_RESP(req)`, result codes.

**Dependencies**
- Consumed by SD/eMMC emulation code (not implemented here), including command decode/switch handling and RPMB flows.

**Integration role**
- Single source of truth for register-byte offsets and bit masks used when building/parsing `EXT_CSD` behavior and RPMB transactions.

**Risks**
- Constant drift from spec can silently break command semantics.
- Typo risk exists in macro names (e.g., `RPMB_RESULT_COUTER_EXPIRED` spelling), which can propagate if referenced widely.

**Study notes**
- Map these indices against ext_csd handling code paths (switch/cmd6, partition access, RPMB command handlers) to verify each constant is actually used and interpreted with correct R/W semantics.

---

## `sources/virtualization-containers/qemu/hw/sd/ssi-sd.c`

**Purpose**
- Bridges an SSI/SPI peripheral interface to the SD bus model, emulating SPI-mode SD card command/data token protocol for guests using `mmc_spi`.

**Important symbols/configuration**
- Mode machine: `ssi_sd_mode` (`SSI_SD_CMD` through `SSI_SD_SKIP_CRC16`).
- Transfer engine: `ssi_sd_transfer` handles command framing, responses, data read/write tokens, CRC16 emission, multi-block stop token.
- Special CMD12 handling during read states to model stop-transmission timing constraints.
- SPI tokens/constants: `SSI_TOKEN_SINGLE`, `SSI_TOKEN_MULTI_WRITE`, `SSI_TOKEN_STOP_TRAN`, `DATA_RESPONSE_ACCEPTED`.
- Migration safety: `vmstate_ssi_sd`, `ssi_sd_post_load` state validation.
- Device wiring: `ssi_sd_realize` creates `sd-bus`; class sets `cs_polarity = SSI_CS_LOW` and `user_creatable = false`.

**Dependencies**
- SSI framework (`SSIPeripheral`), SD bus APIs (`sdbus_do_command`, byte read/write/data-ready checks), CRC helper (`crc_ccitt_false`), VMState migration framework.

**Integration role**
- Provides board-level compatibility path where SD card is wired over SPI/SSI rather than SDHCI/MMC host IP.

**Risks**
- CRC behavior is asymmetric (read CRC generated, write CRC ignored), which matches many uses but may hide strict-protocol issues.
- State machine correctness is sensitive to byte-level sequencing and stop/busy timing.
- Hard-coded 512-byte data chunking assumptions are visible in read/write transitions.

**Study notes**
- Trace a full CMD17/CMD18 + CMD12 sequence through `ssi_sd_transfer` states; then compare with multi-block write token flow (`0xfc`/`0xfd`) to understand divergence.

---

## `sources/virtualization-containers/qemu/hw/sd/trace-events`

**Purpose**
- Declares tracepoints for SD subsystem components (host controllers, core SD bus/card logic, and specific controller models).

**Important symbols/configuration**
- `sdhci_*` events cover command issue, response decode, ADMA loop/progress, register access, capability logging, buffer milestones.
- `sdbus_*` events expose command/data/line-level interactions between host controllers and card model.
- `sdcard_*` events instrument card command state machine and data operations.
- Additional families for `allwinner_sdhost`, `bcm2835_sdhost`, `pl181`, `aspeed_sdhci`.

**Dependencies**
- QEMU trace generation pipeline (`trace/trace-hw_sd.h`), build-time tracing backend selection.

**Integration role**
- Provides uniform observability across different SD host implementations and the shared SD core for debugging guest I/O behavior and regressions.

**Risks**
- Limited/noisy traces can miss root-cause ordering bugs in async IRQ/timer paths.
- Event format changes can impact existing debugging scripts/workflows.

**Study notes**
- For SDHCI debugging, correlate `sdhci_access` + `sdhci_send_command` + `sdbus_command/read/write` + IRQ-related events to reconstruct causality.

---

## `sources/virtualization-containers/qemu/hw/sd/trace.h`

**Purpose**
- Thin include wrapper that pulls in generated SD trace declarations.

**Important symbols/configuration**
- Single include: `#include "trace/trace-hw_sd.h"`.

**Dependencies**
- Generated trace header produced from `hw/sd/trace-events`.

**Integration role**
- Central include used by SD source files (`sdhci.c`, etc.) to call `trace_*` functions without direct dependency on generator paths.

**Risks**
- Build/config issues in trace generation surface here as missing-symbol compile errors.

**Study notes**
- Useful as linkage point: if trace calls fail to compile, verify `trace-events` parsing and generated header availability first.

