# Research: sources/virtualization-containers/qemu/hw/block/virtio-blk-common.c

Source group: `group-036225-5d9494b58630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/block/pflash_cfi02.c`

- **Purpose**: Emulates CFI parallel flash (AMD/Fujitsu command set) as a QEMU `SysBusDevice`, including read/program/erase/autoselect/CFI-query behavior and backing storage sync.
- **Important symbols/config**:
  - `PFlashCFI02` holds flash geometry, IDs, command-state machine (`cmd`, `wcycle`, `bypass`), CFI table, timer, ROMD mapping state, erase bookkeeping bitmap.
  - Command sequencing is implemented in `pflash_write()` (`wcycle`-driven unlock/program/erase logic).
  - `pflash_read()` implements mode-sensitive reads (array/status/ID/CFI), with DQ status toggling (`toggle_dq2/dq6/dq7`, `assert_dq3`).
  - Config properties: `num-blocks*`, `sector-length*`, `width`, `mappings`, `big-endian`, `id*`, `unlock-addr*`, `drive`, `name`.
- **Dependencies**: QEMU memory regions (`memory_region_*`), block backend (`blk_*`), timers (`timer_*`), bitmap helpers, VM device model (`qdev`, `sysbus`), tracing hooks.
- **Integration role**: Provides legacy NOR flash behavior for boards/firmware images expecting AMD-style parallel flash command protocol; supports multi-region erase geometry and repeated alias mappings.
- **Risks/edge cases**:
  - Complex state machine (`wcycle` + `cmd`) is regression-prone.
  - Erase suspend/resume timing and status-bit behavior are emulated approximations.
  - Uses hardcoded CFI table defaults (not fully dynamic to all chip variants).
  - Partial feature gaps called out in file comments (no interleaving, no software data protection).
- **Study notes**: Best entry path is `pflash_write()` + `pflash_timer()` for behavior, then `pflash_cfi02_realize()` for geometry/validation and memory-mapping setup.

---

## `sources/virtualization-containers/qemu/hw/block/swim.c`

- **Purpose**: Minimal Macintosh SWIM floppy controller emulation focused on mode switching between IWM and SWIM/ISM register sets, enough to satisfy Linux driver expectations.
- **Important symbols/config**:
  - Register/latch constants define IWM and SWIM register maps and bit meanings.
  - `iwmctrl_write()/read()` emulate latch-selected register access and detect IWM→ISM switch sequence (`1,0,1,1` on status bit).
  - `ismctrl_write()/read()` handles ISM-side phase/mode/parameter registers and mode fallback to IWM.
  - `SWIMDrive` realization validates 512-byte block size, binds drive backend, sets media change callback.
- **Dependencies**: QEMU `SysBusDevice`, custom `SWIMBus`/drive child devices, block backend config helpers, migration vmstate, tracepoints.
- **Integration role**: Exposes MMIO floppy controller with child-drive topology; primarily compatibility plumbing rather than full floppy datapath emulation.
- **Risks/edge cases**:
  - Functional scope is intentionally narrow (“basic support”).
  - Handshake responses are mostly stubbed (e.g., “no drive present” behavior in one path).
  - `fd_recalibrate()` is empty, signaling incomplete mechanical emulation.
- **Study notes**: Focus on memory-region swapping (`iwm` vs `ism`) and migration fields to understand preserved controller state.

---

## `sources/virtualization-containers/qemu/hw/block/trace-events`

- **Purpose**: Declares tracepoints for hw/block components (fdc, pflash, swim, virtio-blk, xen-block, etc.).
- **Important symbols/config**:
  - pflash events mirror command-state transitions and erase/program activity.
  - swim events log register reads/writes and mode switches.
  - virtio-blk and xen-block events capture request lifecycle and backend orchestration.
- **Dependencies**: Consumed by QEMU tracing codegen; included via module-local `trace.h`.
- **Integration role**: Observability contract across block devices; critical for debugging state-machine and async I/O behavior.
- **Risks/edge cases**:
  - Message text mismatches can confuse diagnostics (e.g., duplicate “unlock0 failed” wording in one event label).
  - Trace schema changes can break downstream tooling/scripts expecting stable names.
- **Study notes**: Use these event names to map runtime logs back to control-flow hotspots in each C file.

---

## `sources/virtualization-containers/qemu/hw/block/trace.h`

- **Purpose**: Local trace include shim for this directory.
- **Important symbols/config**: Single include of generated header `trace/trace-hw_block.h`.
- **Dependencies**: QEMU trace code generation pipeline.
- **Integration role**: Lets source files call `trace_*` symbols declared in `trace-events`.
- **Risks/edge cases**: Build/config issues in tracing generation surface here as missing symbols.
- **Study notes**: No logic; useful only as linkage point between `trace-events` and C sources.

---

## `sources/virtualization-containers/qemu/hw/block/vhost-user-blk.c`

- **Purpose**: Implements `vhost-user-blk` virtio block frontend device that delegates dataplane to an external vhost-user backend over chardev.
- **Important symbols/config**:
  - Feature whitelist: `user_feature_bits`.
  - Lifecycle: `vhost_user_blk_connect()/disconnect()`, `vhost_user_blk_start()/stop()`, `set_status` and kick-triggered lazy start.
  - Config sync path: `vhost_dev_get_config` + `virtio_notify_config`; writable `wce` update via `vhost_dev_set_config`.
  - Migration subsection for inflight state (`vmstate_vhost_user_blk_inflight`) gated by protocol feature.
  - Key properties: `chardev`, `num-queues`, `queue-size`, `discard`, `write-zeroes`, `config-wce`, `inflight-migration`, force-shutdown behavior toggle.
- **Dependencies**: Virtio core, vhost core/user transport, character frontend events, migration vmstate.
- **Integration role**: Bridge between guest virtio-blk interface and external userspace backend process; handles reconnect and notifier wiring.
- **Risks/edge cases**:
  - Start/stop ordering around notifier setup is delicate.
  - Backend disconnect/reconnect races can drop service until reconnect callback path completes.
  - Inflight migration support depends on negotiated protocol features and proper region setup.
- **Study notes**: Trace startup path from `realize` → `realize_connect` → `connect` → `start`; then inspect `CHR_EVENT_*` handling for resilience behavior.

---

## `sources/virtualization-containers/qemu/hw/block/virtio-blk-common.c`

- **Purpose**: Shared virtio-blk config-size helper logic, especially feature-dependent `virtio_blk_config` sizing.
- **Important symbols/config**:
  - `feature_sizes[]` maps feature bits (`DISCARD`, `WRITE_ZEROES`, `ZONED`) to struct end offsets.
  - `virtio_blk_cfg_size_params` exposes min/max and feature map for `virtio_get_config_size()`.
- **Dependencies**: Virtio core helpers and Linux virtio blk header.
- **Integration role**: Prevents exposing unsupported tail fields in config space; used by both standard virtio-blk and vhost-user-blk paths.
- **Risks/edge cases**:
  - Incorrect offset mapping would break guest-visible config ABI.
- **Study notes**: Keep aligned with `struct virtio_blk_config` evolution and negotiated feature semantics.

---

## `sources/virtualization-containers/qemu/hw/block/virtio-blk.c`

- **Purpose**: Main in-process virtio block device implementation: request parsing, async I/O submission/completion, feature negotiation, config reporting, migration, and ioeventfd/dataplane management.
- **Important symbols/config**:
  - Request pipeline: `virtio_blk_handle_vq()` → `virtio_blk_handle_request()` with typed handlers (RW/flush/discard/write-zeroes/SCSI/get-id/zoned ops).
  - Request merging: `MultiReqBuffer`, sorting and contiguous merge in `virtio_blk_submit_multireq()`.
  - Zoned support: report/mgmt/append with `ZoneCmdData` and async callbacks.
  - Error policy: `virtio_blk_handle_rw_error()` obeys backend on-error policy (`STOP/REPORT/IGNORE`).
  - Dataplane control: `start_ioeventfd`/`stop_ioeventfd`, notifier attach/detach, per-vq `AioContext` mapping (`iothread` or explicit vq mapping).
  - Device properties include queueing, discard/write-zeroes limits, iothread mapping, cache behavior toggles.
- **Dependencies**: Block layer (`blk_*`, accounting, drain), virtio transport APIs, iothreads/AioContext, migration serialization helpers, tracing.
- **Integration role**: Core emulated block device for virtio transports; central storage path for many QEMU machine types.
- **Risks/edge cases**:
  - High concurrency complexity (BQL + per-AioContext + restart BH paths).
  - Migration correctness depends on queued request serialization and restart handling.
  - Zoned path has explicit O(n²)-ish iov copy comment; potential performance hotspot.
  - Feature/config interactions (WCE/CONFIG_WCE, zoned+discard constraints) must remain ABI-consistent.
- **Study notes**: Read in layers: request decode/completion first, then ioeventfd lifecycle, then migration and vq context assignment.

---

## `sources/virtualization-containers/qemu/hw/block/xen-block.c`

- **Purpose**: Xen PV block backend device management (`qdisk`): frontend handshake via xenstore, dataplane setup/teardown, vdev parsing/allocation, and dynamic drive/iothread object lifecycle.
- **Important symbols/config**:
  - `xen_block_find_free_vdev()` auto-allocates unused xv* device numbers by scanning frontend xenstore.
  - Frontend connect path reads ring refs/event-channel/protocol and starts dataplane (`xen_block_dataplane_start`).
  - `xen_block_realize()` exports backend capabilities (`feature-discard`, flush, ring order, sector size, info/mode) and creates dataplane.
  - `xen_block_set_vdev()` parses Xen VBD naming (`d*`, `xvd*`, `hd*`, `sd*`) into encoded major/minor-style number.
  - Backend instance hooks create/destroy drive node (`blockdev-add/del`) and dedicated iothread, then realize Xen device.
- **Dependencies**: Xen bus/backend infra, xenstore APIs, block/qmp object APIs, dataplane module, qdev properties, tracepoints.
- **Integration role**: Control-plane glue between Xen frontend state machine and QEMU block backend/dataplane execution.
- **Risks/edge cases**:
  - Multiple error/cleanup paths across xenstore, blockdev node creation, iothread creation, and device realization are easy to regress.
  - Protocol/ring-order validation determines whether frontend can attach at all.
  - Naming/numbering logic must match Xen VBD conventions; parsing bugs can misroute disks.
- **Study notes**: Follow lifecycle: backend create → drive/iothread/object setup → xenbus state transitions → dataplane connect/disconnect.

---

## `sources/virtualization-containers/qemu/hw/block/xen_blkif.h`

- **Purpose**: Xen blkif protocol compatibility header defining request/response layouts for x86_32/x86_64 variants and conversion helpers to native/common form.
- **Important symbols/config**:
  - Packed structs for 32-bit protocol and aligned structs for 64-bit protocol.
  - `DEFINE_RING_TYPES(...)` for common/native/32/64 ring APIs and `blkif_back_rings_t` union.
  - `blkif_get_x86_32_req()` / `blkif_get_x86_64_req()` normalize foreign-format requests, including discard special-case.
  - `enum blkif_protocol` and `XEN_BLKIF_SECTOR_SIZE`.
- **Dependencies**: Xen public interface headers (`blkif.h`, `protocols.h`) and ring macros.
- **Integration role**: ABI translation layer used by Xen block backend dataplane/control logic for mixed guest protocol widths.
- **Risks/edge cases**:
  - Struct packing/alignment errors are ABI-breaking.
  - Segment copy length relies on `nr_segments` bounds handling; correctness is critical for safe request interpretation.
- **Study notes**: Treat as wire-format contract; any change needs strict compatibility review against Xen guest expectations.

