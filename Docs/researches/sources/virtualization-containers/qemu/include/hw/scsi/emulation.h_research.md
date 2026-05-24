# Research: sources/virtualization-containers/qemu/include/hw/scsi/emulation.h

Source group: `group-036417-cf497a77b797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/scsi/emulation.h`

- **Purpose:** Declares a small SCSI block-limits emulation interface: a limits container (`SCSIBlockLimits`) plus a serializer/emulator entrypoint (`scsi_emulate_block_limits`).
- **Important symbols/configuration:** `SCSIBlockLimits` fields: `wsnz`, `min_io_size`, `opt_io_size`, `max_io_sectors`, and UNMAP-related limits (`max_unmap_descr`, `max_unmap_sectors`, `unmap_sectors`); `int scsi_emulate_block_limits(uint8_t *outbuf, const SCSIBlockLimits *bl)`.
- **Dependencies:** Uses fixed-width integer and boolean types; no direct include lines in this header, so include-order/type availability must be satisfied by includers.
- **Integration role:** Likely used by SCSI device emulation paths that need to construct/report block limit data into an output buffer.
- **Risks:** Buffer sizing/format correctness is fully implicit here (only `outbuf` pointer is passed); callers must guarantee valid layout size and endian/spec compliance handled by implementation.
- **Study notes:** Follow `scsi_emulate_block_limits` implementation and all callers to map exact binary layout, required output length, and how `wsnz`/UNMAP limits are translated.

## `sources/virtualization-containers/qemu/include/hw/scsi/esp.h`

- **Purpose:** Public interface/state definition for QEMU ESP SCSI controller emulation and its SysBus wrapper.
- **Important symbols/configuration:** `ESPState` (register files, FIFO/cmd FIFO, DMA hooks, SCSI bus/request pointers, async transfer buffer, migration compatibility fields); `SysBusESPState` (`iomem`, `pdma`, `it_shift`, embedded `ESPState`); register offsets (`ESP_*`), command bits/groups (`CMD_*`), status/interrupt/sequence/config bits (`STAT_*`, `INTR_*`, `SEQ_*`, `CFG1_*`), chip IDs (`TCHI_*`), limits (`ESP_MAX_DEVS`, FIFO sizes).
- **Dependencies:** `hw/scsi/scsi.h` (SCSIBus/SCSIDevice/SCSIRequest), `hw/core/sysbus.h` (SysBusDevice/MemoryRegion), `qemu/fifo8.h`, `qom/object.h`.
- **Integration role:** Sits between guest-visible controller registers/DMA and QEMU SCSI core request lifecycle via callbacks (`esp_command_complete`, `esp_transfer_data`, `esp_request_cancelled`, register read/write, reset, save hooks).
- **Risks:** High state complexity (DMA state, FIFO state, async buffers, current request/device pointers, IRQ/DRQ edges) plus migration-version compatibility fields increases regression risk during refactors.
- **Study notes:** Review `esp.c` for register state machine transitions, `CMD_*` dispatch paths, DMA callback contracts, and how `vmstate_esp` handles legacy (`mig_*`) fields across version upgrades.

## `sources/virtualization-containers/qemu/include/hw/scsi/scsi.h`

- **Purpose:** Core SCSI framework API/types for QEMU: bus/device/request objects, callbacks, request lifecycle, sense handling, drain/cancel semantics, and helper utilities.
- **Important symbols/configuration:** `SCSIRequest` (ownership refs, command, sense buffer, async I/O fields, cancel notifiers, SG list, queue linkage); `SCSIDevice` (block config, UA/sense state, request list lock, topology IDs, version/timeout, PR state); `SCSIBusInfo` and `SCSIReqOps` callback vtables; constants (`MAX_SCSI_DEVS`, sense sizes, `DEFAULT_IO_TIMEOUT`, disk quirk IDs).
- **Dependencies:** QEMU async/block/device/object infrastructure (`aio`, `aiocb`, `hw/block/block.h`, `qdev`, `qom`), SCSI utility definitions (`scsi/utils.h`), notification primitives.
- **Integration role:** This is the contract layer used by SCSI HBAs (like ESP), generic/scsi-disk backends, migration (`vmstate_scsi_device`), and command parsing/enqueue/complete flows.
- **Risks:** Concurrency and lifecycle hazards: mixed locking domains (`requests_lock`, BQL comments, IOThreads), refcounted request objects, cancel/retry paths, and migration persistence for in-flight requests.
- **Study notes:** Trace one end-to-end request path (`scsi_req_new` → `enqueue` → HBA callbacks → `complete/cancel`) and separately map drain behavior (`drained_begin/end`, `scsi_device_drained_*`) to understand pause/resume guarantees.

