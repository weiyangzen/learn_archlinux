# Research: sources/virtualization-containers/qemu/block/export/vhost-user-blk-server.h

Source group: `group-036086-abdc5655822b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/block/export/export.c`
- **Purpose:** Common block-export control plane: driver lookup, export creation, global registry, refcounted lifetime, shutdown, and QMP entry points.
- **Important symbols/config:** `blk_exp_drivers[]` (compile-time driver list), `block_exports` (`QLIST` on main thread), `blk_exp_add()` (validates IDs/options, sets perms/context, calls driver `create`), `blk_exp_request_shutdown()`, `blk_exp_close_all_type()`, QMP handlers `qmp_block_export_add/del/query`.
- **Dependencies:** Block graph/BlockBackend APIs (`bdrv_*`, `blk_*`), AioContext/IOThread APIs, QAPI errors/events, per-export driver vtables.
- **Integration role:** Central glue between management API and concrete exporters (NBD/FUSE/vhost-user-blk/VDUSE).
- **Risks:** Heavy reliance on main-thread ownership of global list; subtle behavior when `fixed-iothread=false` (context move failures tolerated); shutdown safety depends on correct external refcount handling by drivers/clients.
- **Study notes:** Follow control flow `qmp_block_export_add -> blk_exp_add -> drv->create`; then deletion path `blk_exp_request_shutdown -> blk_exp_unref -> blk_exp_delete_bh`.

## FILE: `sources/virtualization-containers/qemu/block/export/fuse.c`
- **Purpose:** Implements a raw-file FUSE export backed by a QEMU block node, including protocol parsing, I/O execution, and response writing.
- **Important symbols/config:** `FuseExport`, `FuseQueue`, `FUSE_MAX_READ_BYTES`, `FUSE_MAX_WRITE_BYTES`, `fuse_export_create/delete/shutdown`, `fuse_attach_handlers`, `co_read_from_fuse_fd`, `fuse_co_process_request`, per-op coroutines (`fuse_co_read/write/fallocate/getattr/...`), `blk_exp_fuse`.
- **Dependencies:** libfuse low-level session API, Linux FUSE ioctls (`FUSE_DEV_IOC_CLONE`), QEMU coroutine + block layer, AioContext FD handlers, atomic counters.
- **Integration role:** Concrete `BlockExportDriver` for `BLOCK_EXPORT_TYPE_FUSE`; plugs into generic lifecycle from `export.c`.
- **Risks:** Kernel/request-frame inconsistencies trigger hard halt (`halted`) to avoid corrupted protocol stream; mountpoint uniqueness is best-effort string check; permission semantics (`allow_other`, setattr) are security-sensitive; many cleanup branches require careful resource ordering.
- **Study notes:** Critical pipeline is `read_from_fuse_fd -> co_read_from_fuse_fd -> fuse_co_process_request`; draining correctness depends on `in_flight` and handler detach/reattach.

## FILE: `sources/virtualization-containers/qemu/block/export/meson.build`
- **Purpose:** Build wiring for export backends.
- **Important symbols/config:** Always builds `export.c`; conditionally adds `vhost-user-blk-server.c`, `fuse.c`, `vduse-blk.c`, and shared `virtio-blk-handler.c`; links `libvduse` only when enabled.
- **Dependencies:** Meson feature flags (`have_vhost_user_blk_server`, `fuse`, `have_vduse_blk_export`).
- **Integration role:** Defines which export drivers are compiled, matching `#ifdef` paths in C sources.
- **Risks:** Feature-flag mismatch between build and code expectations can cause missing driver registrations.
- **Study notes:** `virtio-blk-handler.c` is intentionally shared by both vhost-user and VDUSE paths.

## FILE: `sources/virtualization-containers/qemu/block/export/vduse-blk.c`
- **Purpose:** Exports block backend as a VDUSE virtio-blk device.
- **Important symbols/config:** `VduseBlkExport`, queue defaults (`VDUSE_DEFAULT_*`), `vduse_blk_exp_create/delete/request_shutdown`, `vduse_blk_vq_handler`, `vduse_blk_virtio_process_req`, inflight counter helpers, block dev ops (`resize`, `drained_*`), feature/config setup.
- **Dependencies:** `libvduse`, `eventfd`, virtio-blk protocol structs, shared `virtio_blk_process_req()`, QEMU AioContext notifiers.
- **Integration role:** Concrete `BlockExportDriver` for `BLOCK_EXPORT_TYPE_VDUSE_BLK`, lifecycle managed by `export.c`.
- **Risks:** `vduse_blk_virtio_process_req()` early-return error path (`in_len < 0`) does not decrement inflight, which can stall drain/shutdown and leak export ref; reconnect log file in temp dir may persist when destroy returns `-EBUSY`; no multithread export support.
- **Study notes:** Compare drained behavior with FUSE/vhost-user implementations; verify inflight accounting on all exits first.

## FILE: `sources/virtualization-containers/qemu/block/export/vduse-blk.h`
- **Purpose:** Public declaration for VDUSE export driver symbol.
- **Important symbols/config:** `extern const BlockExportDriver blk_exp_vduse_blk;`
- **Dependencies:** `block/export.h`.
- **Integration role:** Enables registration from common export layer when `CONFIG_VDUSE_BLK_EXPORT` is enabled.
- **Risks:** Minimal; compile-time linkage surface only.
- **Study notes:** Acts as registration hook for `export.c` driver table.

## FILE: `sources/virtualization-containers/qemu/block/export/vhost-user-blk-server.c`
- **Purpose:** vhost-user block export server that presents a virtio-blk device over vhost-user protocol.
- **Important symbols/config:** `VuBlkExport`, `VuBlkReq`, `vu_blk_iface` callbacks (`get_features`, `queue_set_started`, `get/set_config`, `process_msg`), request path `vu_blk_process_vq -> vu_blk_virtio_process_req`, drain hooks, `vu_blk_exp_create/delete/request_shutdown`.
- **Dependencies:** `libvhost-user` types, QEMU `vhost-user-server` framework, shared `virtio_blk_process_req()`, block helpers and AioContext notifier APIs.
- **Integration role:** Concrete `BlockExportDriver` for `BLOCK_EXPORT_TYPE_VHOST_USER_BLK`.
- **Risks:** Explicitly non-multithread export; protocol/config write path only supports WCE byte updates; disconnect handling relies on custom `VHOST_USER_NONE` interception to avoid abrupt process exit.
- **Study notes:** Core lifecycle is delegated to `vhost_user_server_*`; this file mainly binds virtio-blk semantics and block backend callbacks.

## FILE: `sources/virtualization-containers/qemu/block/export/vhost-user-blk-server.h`
- **Purpose:** Public declaration for vhost-user-blk export driver symbol.
- **Important symbols/config:** `extern const BlockExportDriver blk_exp_vhost_user_blk;`
- **Dependencies:** `block/export.h`.
- **Integration role:** Included by common export registration (`export.c`) under `CONFIG_VHOST_USER_BLK_SERVER`.
- **Risks:** Minimal header surface.
- **Study notes:** Pure linkage declaration.

## FILE: `sources/virtualization-containers/qemu/block/export/virtio-blk-handler.c`
- **Purpose:** Shared virtio-blk request executor for server-style exports (vhost-user-blk and VDUSE).
- **Important symbols/config:** `virtio_blk_process_req()`, `virtio_blk_sect_range_ok()`, `virtio_blk_discard_write_zeroes()`, status mapping to `VIRTIO_BLK_S_*`, support for IN/OUT/FLUSH/GET_ID/DISCARD/WRITE_ZEROES.
- **Dependencies:** QEMU block coroutine APIs (`blk_co_*`), iovec helpers, virtio-blk wire structs/constants.
- **Integration role:** Common data-plane logic consumed by multiple export transports; keeps protocol semantics consistent.
- **Risks:** Strict validation rejects malformed ranges/alignment; callers must handle negative returns correctly for inflight/refcount cleanup; discard/write-zeroes flag handling intentionally conservative.
- **Study notes:** Best file to understand protocol correctness rules before transport-specific queue code.

## FILE: `sources/virtualization-containers/qemu/block/export/virtio-blk-handler.h`
- **Purpose:** Shared interface for virtio-blk handler state and request API.
- **Important symbols/config:** `VirtioBlkHandler` (`blk`, `serial`, `logical_block_size`, `writable`), sector constants, max discard/write-zeroes sectors, `virtio_blk_process_req()` declaration.
- **Dependencies:** `system/block-backend.h`.
- **Integration role:** Contract between transport layers (`vhost-user`/`VDUSE`) and shared virtio-blk request engine.
- **Risks:** Misconfigured `logical_block_size` or `writable` directly affects correctness/permission behavior.
- **Study notes:** Small but central ABI boundary inside this export subsystem.

