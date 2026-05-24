# Research: sources/virtualization-containers/qemu/block/snapshot-access.c

Source group: `group-036083-75e8939da06c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/block/reqlist.c`
- **Purpose:** Small coroutine-safe request-range conflict helper used to serialize overlapping block requests.
- **Important symbols/config:** `reqlist_init_req`, `reqlist_find_conflict`, `reqlist_wait_one/all`, `reqlist_shrink_req`, `reqlist_remove_req`; overlap check via `ranges_overlap()`.
- **Dependencies:** QEMU coroutine queue (`qemu_co_queue_*`), intrusive list macros (`QLIST_*`), `CoMutex` handoff in waits.
- **Integration role:** Likely embedded by block drivers/jobs to avoid concurrent writes/reads on same byte ranges.
- **Risks:** Caller must hold proper external lock/list discipline; fairness depends on queue wakeups; incorrect `new_bytes` use trips `assert`.
- **Study notes:** Track where `BlockReqList` is owned and when `wait_queue_restart_all` is triggered to understand wakeup storms.

## `sources/virtualization-containers/qemu/block/snapshot-access.c`
- **Purpose:** Read-only-ish filter-format driver (`format_name = "snapshot-access"`) exposing snapshot APIs from a child node.
- **Important symbols/config:** `snapshot_access_open`, `snapshot_access_co_preadv_part`, `snapshot_access_co_block_status`, `snapshot_access_co_pdiscard`; writes return `-ENOTSUP`.
- **Dependencies:** `bdrv_co_preadv_snapshot`, `bdrv_co_snapshot_block_status`, `bdrv_co_pdiscard_snapshot`; graph lock annotations (`GRAPH_RDLOCK`).
- **Integration role:** Provides a node that accesses snapshot view without normal mutable block semantics.
- **Risks:** Assumes child implements snapshot-access APIs; permission model sets `nperm=0`, `nshared=BLK_PERM_ALL`, so correctness relies on child-side enforcement.
- **Study notes:** Compare with other read-only/filter drivers to see how permission passthrough and filename refresh are expected to behave.

## `sources/virtualization-containers/qemu/block/snapshot.c`
- **Purpose:** Central block-layer snapshot orchestration: find/create/delete/goto/list/load-tmp and multi-device “all” operations.
- **Important symbols/config:** `internal_snapshot_opts`; fallback chain logic (`bdrv_snapshot_fallback_child`); per-node ops (`bdrv_snapshot_*`); group ops (`bdrv_all_*`).
- **Dependencies:** BDS graph lock APIs, drain APIs, QDict cloning/subqdict extraction, error propagation helpers, BlockDriver snapshot callbacks.
- **Integration role:** Bridges QMP/HMP-style snapshot operations to driver callbacks, including fallback to primary child when safe.
- **Risks:** Complex reopen/fallback path in `bdrv_snapshot_goto` can fail mid-transition; correctness depends on drained/graph lock ordering; dirty bitmap guard blocks goto.
- **Study notes:** Follow `bdrv_snapshot_goto` linearly with lock state transitions; verify assumptions around “primary child only” fallback and chain safety.

## `sources/virtualization-containers/qemu/block/ssh.c`
- **Purpose:** SSH/SFTP protocol block driver (`protocol_name="ssh"`) supporting open/read/write/flush/truncate/create over remote files.
- **Important symbols/config:** `BDRVSSHState`; URI parsing (`parse_uri`, `ssh_parse_filename`); host key policy (`check_host_key*`); auth (`authenticate`); async coroutine I/O (`co_yield`, `ssh_read`, `ssh_write`); runtime opts include `host_key_check`.
- **Dependencies:** `libssh` + `sftp`, QEMU block APIs, coroutine mutex, fd handler wakeups, QAPI option visitors (`BlockdevOptionsSsh`).
- **Integration role:** Acts as a protocol backend consumed by format drivers; exposes strong runtime opts and legacy option translation.
- **Risks:** Security-sensitive host key modes (`none`/hash/known_hosts); partial nonblocking handling must correctly re-arm fd callbacks; only ssh-agent/publickey auth path implemented.
- **Study notes:** Inspect failure cleanup paths in `connect_to_ssh`; compare `host_key_check` legacy parsing vs structured QAPI fields; trace hooks in `trace-events` are useful for runtime debugging.

## `sources/virtualization-containers/qemu/block/stream.c`
- **Purpose:** Implements image streaming block job (flattening data from backing chain into active image and rebasing backing link).
- **Important symbols/config:** `StreamBlockJob`; core loop `stream_run`; graph mutation in `stream_prepare`; setup in `stream_start`; `STREAM_CHUNK=512KiB`.
- **Dependencies:** Block job framework, copy-on-read filter insertion, graph lock/drain/reopen APIs, block rate limiting.
- **Integration role:** Used by block-stream operations to remove intermediate backing dependencies while preserving guest-visible data.
- **Risks:** Graph topology can change during drains/reopens; error policy (`on_error`) may continue with latent failure; read-only temporary reopen must be reverted correctly in cleanup.
- **Study notes:** Focus on chain selection (`base_overlay`, `above_base`, `bottom` path) and why COR filter is inserted then dropped.

## `sources/virtualization-containers/qemu/block/throttle-groups.c`
- **Purpose:** Shared throttling-group core managing token-bucket state and fair scheduling across multiple members/threads/AioContexts.
- **Important symbols/config:** `ThrottleGroup` object, `tokens[]`, `any_timer_armed[]`, round-robin helpers, `throttle_group_co_io_limits_intercept`, QOM properties (`x-iops-*`, `x-bps-*`, `limits`).
- **Dependencies:** QEMU object model (UserCreatable), `ThrottleState`/`ThrottleTimers`, global QEMU lock + per-group mutex, coroutine queues/timers.
- **Integration role:** Backend used by throttle filter nodes to enforce group-wide limits and fairness.
- **Risks:** Concurrency-heavy: correctness depends on lock ordering and `restart_pending` synchronization; timer ownership (`any_timer_armed`) is subtle and easy to regress.
- **Study notes:** Build a state-machine view for timer cases in `throttle_group_restart_tgm`; review attach/detach AioContext expectations before changing queue logic.

## `sources/virtualization-containers/qemu/block/throttle.c`
- **Purpose:** Throttle **filter driver** that intercepts block I/O and delegates rate control to throttle-group infrastructure.
- **Important symbols/config:** `throttle_open/close`, `throttle_co_preadv/pwritev/...`, reopen handlers for group switch, drain hooks toggling `io_limits_disabled`.
- **Dependencies:** `throttle-groups.c` APIs, child file node open, QemuOpts parsing for `throttle-group`.
- **Integration role:** User-facing block node (`driver=throttle`) inserted above another node to enforce shared limits.
- **Risks:** Misconfigured/missing group fails open; live group change during reopen unregisters/registers membership and can affect in-flight behavior.
- **Study notes:** Trace `throttle_group_co_io_limits_intercept` calls from each I/O path to understand exactly which ops are throttled.

## `sources/virtualization-containers/qemu/block/trace-events`
- **Purpose:** Tracepoint declarations for block subsystem (core I/O, jobs, protocol drivers, qcow2/qed/nvme/nbd/ssh, etc.).
- **Important symbols/config:** `stream_one_iteration`, `stream_start`, many `ssh_*` traces plus shared `sftp_error`.
- **Dependencies:** QEMU trace backend generation (`trace/trace-block.h`).
- **Integration role:** Observability surface; C files call `trace_*` macros generated from this file.
- **Risks:** Duplicate section labels/comments (two `# ssh.c` blocks) are intentional but can confuse grep-based maintenance.
- **Study notes:** Match trace names in code (`trace_...`) to this list when debugging runtime behavior.

## `sources/virtualization-containers/qemu/block/trace.h`
- **Purpose:** Thin include wrapper for generated block trace header.
- **Important symbols/config:** `#include "trace/trace-block.h"`.
- **Dependencies:** Build-time trace codegen.
- **Integration role:** Standard include point for block source files using trace macros.
- **Risks:** None in-file; breakage occurs if trace generation/build config is wrong.
- **Study notes:** No logic here; treat as glue.

## `sources/virtualization-containers/qemu/block/vdi.c`
- **Purpose:** VDI format driver: probe/open/read/write/create/check/block-status; supports dynamic and static images with constraints.
- **Important symbols/config:** `VdiHeader`, `BDRVVdiState`, constants (`VDI_SIGNATURE`, `VDI_UNALLOCATED`, `DEFAULT_CLUSTER_SIZE`), create opts (`size`, optional static/cluster-size depending build flags).
- **Dependencies:** QEMU block format APIs, endian helpers, UUID helpers, migration blocker API, coroutine RW lock for bmap.
- **Integration role:** Format-layer node over file protocol child; maps virtual blocks via in-memory little-endian block map.
- **Risks:** Limited feature support (no snapshots/backing UUID chains); write path has metadata update ordering sensitivities; live migration explicitly blocked.
- **Study notes:** Study allocation path in `vdi_co_pwritev` (RW-lock upgrade, full-cluster initialization, delayed header/bmap persist) for crash-consistency implications.

## `sources/virtualization-containers/qemu/block/vhdx-endian.c`
- **Purpose:** Endianness import/export helpers for VHDX on-disk structs.
- **Important symbols/config:** `vhdx_*_le_import/export` for headers, log descriptors, region and metadata tables.
- **Dependencies:** `qemu/bswap.h`, GUID endian helpers from `vhdx.h`.
- **Integration role:** Utility layer used by VHDX parser/writer code to keep serialization logic centralized.
- **Risks:** In-place mutation functions require callers to avoid double-conversion mistakes.
- **Study notes:** Verify call sites use consistent “import once after read / export before write” discipline.

## `sources/virtualization-containers/qemu/block/vhdx-log.c`
- **Purpose:** VHDX metadata log engine: discover active log sequence, validate entries/checksums, replay (flush) on open, and write+flush transactional log entries.
- **Important symbols/config:** Circular log helpers (`vhdx_log_peek_hdr`, `vhdx_log_read/write_sectors`, `vhdx_log_inc_idx`), validation (`vhdx_log_hdr_is_valid`, `vhdx_log_desc_is_valid`), replay (`vhdx_log_search`, `vhdx_log_flush`, `vhdx_parse_log`), write path (`vhdx_log_write_and_flush`).
- **Dependencies:** VHDX struct helpers (`vhdx-endian`), checksum helpers, synchronous/coroutine block I/O APIs, header update helpers in `vhdx` core.
- **Integration role:** Ensures VHDX crash consistency semantics by replaying pending metadata log before normal use and by journaling updates.
- **Risks:** High complexity around circular-buffer indices, partial-sector merge logic, sequence/checksum validation; read-only open refuses dirty log (operational impact).
- **Study notes:** Start from `vhdx_parse_log` for open-time behavior, then map write path (`vhdx_log_write_and_flush`) to understand durability ordering (`flush data -> write log -> flush log -> replay`).

