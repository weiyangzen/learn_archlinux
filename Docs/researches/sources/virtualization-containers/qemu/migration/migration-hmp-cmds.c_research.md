# Research: sources/virtualization-containers/qemu/migration/migration-hmp-cmds.c

Source group: `group-036514-227a7b2fcc0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/migration/block-active.c`
- **Purpose:** Tiny helper layer to toggle block graph active/inactive during migration transitions.
- **Key symbols:** `migration_block_activate(Error **errp)`, `migration_block_inactivate(void)`.
- **Dependencies/integration:** Requires BQL (`assert(bql_locked())`), delegates to `bdrv_activate_all()` / `bdrv_inactivate_all()`, emits `trace_migration_block_activation`.
- **Risks/study notes:** Activation path reports copied `Error`; inactivation returns `false` on nonzero int error code. Locking precondition is strict.

## `sources/virtualization-containers/qemu/migration/block-dirty-bitmap.c`
- **Purpose:** Full live-migration stream format + sender/receiver state machine for **named dirty bitmaps** (including postcopy support and alias mapping).
- **Key symbols/config:**
  - Stream flags: `DIRTY_BITMAP_MIG_FLAG_*`, chunk format (`START`, `BITS`, `COMPLETE`, `EOS`).
  - State structs: `SaveBitmapState`, `DBMSaveState`, `LoadBitmapState`, `DBMLoadState`, global `dbm_state`.
  - Alias map validation/build: `construct_alias_map()`, `check_dirty_bitmap_mig_alias_map()`.
  - SaveVM hooks: `savevm_dirty_bitmap_handlers`, `dirty_bitmap_mig_init()`.
- **Dependencies/integration:** Uses block bitmap APIs (`bdrv_dirty_bitmap_*`), migration runtime (`migration_rate_exceeded`, postcopy state, `register_savevm_live`), QAPI mapping (`block_bitmap_mapping`), BQL and `QemuMutex` for split sender/receiver synchronization.
- **Risks:** Complex cancellation semantics (`cancelled` path must still consume stream); alias mismatches cancel bitmap migration but avoid desync with other migration sections; size/granularity checks prevent malformed stream abuse but still rely on bounded allocations.
- **Study notes:** Read in this order: flag encoding/headers -> setup/list building (`init_dirty_bitmap_migration`) -> bulk transfer loop -> load path (`dirty_bitmap_load_header/start/bits/complete`) -> before-vm-start reconciliation logic.

## `sources/virtualization-containers/qemu/migration/channel-block.c`
- **Purpose:** Implements a `QIOChannel` backend over `BlockDriverState` VMState region.
- **Key symbols:** `qio_channel_block_new`, read/write and pread/pwrite methods, `io_seek`, `io_close`, class init wiring.
- **Dependencies/integration:** Bridges `QIOChannel` vfuncs to `bdrv_{readv,writev}_vmstate`; marks channel seekable; flushes via `bdrv_flush` on close.
- **Risks/study notes:** No nonblocking support; `SEEK_END` unsupported (“VMstate size unknown”); async fd handler is stubbed.

## `sources/virtualization-containers/qemu/migration/channel-block.h`
- **Purpose:** Public type/interface for block-backed migration channel.
- **Key symbols:** `TYPE_QIO_CHANNEL_BLOCK`, `QIOChannelBlock { parent, bs, offset }`, `qio_channel_block_new`.
- **Integration:** Used where migration needs QIO abstraction over block VMState storage.
- **Risk/study note:** Offset is per-channel mutable state; caller must manage object lifetime/close semantics correctly.

## `sources/virtualization-containers/qemu/migration/channel.c`
- **Purpose:** Central migration channel orchestration: parse addresses, connect incoming/outgoing, classify incoming streams (main/multifd/postcopy).
- **Key symbols/config:** `migration_connect_{outgoing,incoming}`, `migration_channel_identify`, `migration_channel_process_incoming`, `migration_channel_read_peek`, URI parser `migrate_uri_parse`, channel-list parser.
- **Dependencies/integration:** Dispatches to socket/fd/file/exec/rdma/tls modules; uses migration state checks (`migrate_multifd`, `migrate_postcopy_preempt`), magic numbers (`QEMU_VM_FILE_MAGIC`, `MULTIFD_MAGIC`).
- **Risks:** Channel type inference is best-effort for peekable channels; non-peekable channels rely on ordering assumptions; malformed URI/channel-list gives early `Error`.
- **Study notes:** Critical file for transport-agnostic migration control flow.

## `sources/virtualization-containers/qemu/migration/channel.h`
- **Purpose:** Declares migration channel APIs and internal channel type enum.
- **Key symbols:** `MigChannelType` (`CH_MAIN`, `CH_MULTIFD`, `CH_POSTCOPY`), parse/connect/process function declarations.
- **Integration:** Shared contract for transport-specific backends and migration core.

## `sources/virtualization-containers/qemu/migration/colo-failover.c`
- **Purpose:** COLO failover state transitions and trigger entry points.
- **Key symbols:** `failover_state` (atomic via cmpxchg), `failover_request_active`, `colo_failover_bh`, `qmp_x_colo_lost_heartbeat`.
- **Dependencies/integration:** Uses BH scheduling to defer failover work (`colo_do_failover`), COLO mode checks via `get_colo_mode()`.
- **Risks/study notes:** State machine correctness is critical; unexpected prior state logs hard error.

## `sources/virtualization-containers/qemu/migration/colo-stubs.c`
- **Purpose:** Non-replication build stubs for COLO symbols.
- **Behavior:** Mostly no-op/false; `migrate_start_colo_process` aborts if called.
- **Integration:** Selected by build when replication feature is disabled.
- **Risk note:** Intentional hard abort catches impossible runtime path.

## `sources/virtualization-containers/qemu/migration/colo.c`
- **Purpose:** Full COLO primary/secondary checkpointing, failover handling, and COLO-specific QMP operations.
- **Key symbols/config:**
  - Mode/status helpers: `get_colo_mode`, `migration_in_colo_state`.
  - Messaging protocol: `COLO_MESSAGE_*` send/recv helpers.
  - Primary loop: `colo_process_checkpoint` + `colo_do_checkpoint_transaction`.
  - Secondary loop/thread: `colo_process_incoming_thread`, `colo_incoming_process_checkpoint`.
- **Dependencies/integration:** Heavy coupling to replication (`replication_*`), VM state save/load APIs, network filter notifications, migration states/events, runstate/BQL, coroutines + threads.
- **Risks:** High concurrency complexity (BQL transitions, thread/coroutine handoff, failover races, vmstate loading guard); protocol/order mismatches can stall or force failover.
- **Study notes:** Understand failover state machine and message sequence before touching checkpoint logic.

## `sources/virtualization-containers/qemu/migration/cpr-exec.c`
- **Purpose:** CPR “exec” mode: persist migration state FD across `execvp`, then restore post-exec.
- **Key symbols:** env var `QEMU_CPR_EXEC_STATE`, `cpr_exec_{output,input,persist_state,unpersist_state}`, notifier `cpr_exec_notifier`.
- **Dependencies/integration:** Uses memfd (Linux), cloexec toggling, migration notifiers (`MIG_EVENT_DONE/FAILED`), block reactivation and VM resume fallback when exec fails.
- **Risks:** FD lifetime across exec is delicate; failure path must restore migration/block/VM state cleanly.

## `sources/virtualization-containers/qemu/migration/cpr-transfer.c`
- **Purpose:** CPR transfer mode over dedicated channel (unix socket / fd socket).
- **Key symbols:** `cpr_transfer_{output,input}`, HUP watch helpers.
- **Dependencies/integration:** QIO socket/listener APIs; stores watch `GSource` in `MigrationState` to detect peer close.
- **Risks/study notes:** Address type validation is strict; source lifecycle (`cpr_transfer_source_destroy`) must be cleaned under BQL.

## `sources/virtualization-containers/qemu/migration/cpr.c`
- **Purpose:** Core CPR state serialization/deserialization and FD registry.
- **Key symbols/config:**
  - Global state: `CprState cpr_state`, `cpr_fds_hash`, `cpr_state_file`.
  - FD APIs: `cpr_save_fd`, `cpr_find_fd`, `cpr_open_fd`, `cpr_walk_fd`.
  - VMState descriptors: `vmstate_cpr_fd`, `vmstate_cpr_state` (+ VFIO subsection).
  - I/O paths: `cpr_state_save/load/close`, mode handling (`MIG_MODE_CPR_TRANSFER/EXEC`).
- **Dependencies/integration:** Migration mode/options, vmstate framework, monitor FD parsing, cpr-exec/cpr-transfer backends.
- **Risks:** Duplicate FD key semantics preserved intentionally (“first wins” on load); incoming mode affects fd resolution behavior globally.

## `sources/virtualization-containers/qemu/migration/cpu-throttle.c`
- **Purpose:** Migration-driven vCPU throttling and periodic dirty-sync assist.
- **Key symbols/config:** throttle bounds `1..99%`, timeslice `10ms`, dirty sync timer every `5s`; APIs `cpu_throttle_set/stop/init`, `cpu_throttle_dirty_sync_timer`.
- **Dependencies/integration:** Schedules `async_run_on_cpu` sleepers; consults migration stats (`mig_stats.dirty_sync_count`), may call `migration_bitmap_sync_precopy(false)`.
- **Risks:** Excessive throttling can impact guest behavior; timer and atomic state interaction must remain race-safe.

## `sources/virtualization-containers/qemu/migration/dirtyrate.c`
- **Purpose:** Implements dirty-rate measurement (page sampling, dirty ring, dirty bitmap modes) via QMP/HMP.
- **Key symbols/config:**
  - Global state: `CalculatingState`, `DirtyStat`, `dirtyrate_mode`, `total_dirty_pages`.
  - Entry points: `qmp_calc_dirty_rate`, `qmp_query_dirty_rate`, HMP wrappers.
  - Mode workers: `calculate_dirtyrate_{sample_vm,dirty_ring,dirty_bitmap}`.
- **Dependencies/integration:** RAM block iteration, memory dirty-log APIs, CPU list generation checks, KVM dirty ring capability checks, thread + RCU use.
- **Risks:** Sampling is probabilistic; VM/RAM topology changes trigger retries; mode availability tightly tied to KVM dirty-ring configuration.
- **Study notes:** Validation logic in `qmp_calc_dirty_rate` is central for user-visible errors.

## `sources/virtualization-containers/qemu/migration/dirtyrate.h`
- **Purpose:** Dirty-rate constants, config structs, and shared stat structs.
- **Key config:** time bounds (`50..60000ms`), default sample pages (`512/GB`), min ramblock size (`128MB`), sample bounds (`128..16384`).
- **Integration:** Used by dirtyrate implementation and system dirtyrate APIs.
- **Risk note:** Constants strongly influence measurement overhead/accuracy tradeoff.

## `sources/virtualization-containers/qemu/migration/exec.c`
- **Purpose:** Migration transport via spawned command (`exec:` URI).
- **Key symbols:** `exec_connect_{outgoing,incoming}`, incoming watch callback, Windows helper `exec_get_cmd_path`.
- **Dependencies/integration:** Wraps `qio_channel_command_new_spawn`; hands resulting channel to generic migration channel processing.
- **Risks/study notes:** Command parsing/permissions/resource failures are primary failure modes.

## `sources/virtualization-containers/qemu/migration/exec.h`
- **Purpose:** Header for exec transport interface.
- **Key symbols:** outgoing/incoming connect declarations; Windows cmd-path helper.
- **Integration:** Included by channel dispatch layer.

## `sources/virtualization-containers/qemu/migration/fd.c`
- **Purpose:** Migration transport over existing monitor-provided fd.
- **Key symbols:** fd validation (`socket` or `pipe` only), `fd_connect_{outgoing,incoming}`.
- **Dependencies/integration:** Uses monitor fd lookup helpers; registers incoming watch to `migration_channel_process_incoming`.
- **Risks:** Explicitly rejects regular files (must use `file:` URI); ownership/close on failure paths handled carefully.

## `sources/virtualization-containers/qemu/migration/fd.h`
- **Purpose:** FD transport declarations.
- **Key symbols:** outgoing/incoming APIs for fd transport.

## `sources/virtualization-containers/qemu/migration/file.c`
- **Purpose:** File-based migration transport, including multifd secondary file channels and direct-I/O support.
- **Key symbols/config:** offset option parsing `,offset=`, `file_connect_{outgoing,incoming}`, `file_send_channel_create`, `file_write_ramblock_iov`, `multifd_file_recv_data`.
- **Dependencies/integration:** QIO file channels, multifd channel setup, migration parameters (`direct_io`, multifd channels), RAM block metadata for offset writes.
- **Risks:** O_DIRECT alignment assumptions; offset parsing modifies input string in place; iov slicing logic is critical to preserve correct file offsets.

## `sources/virtualization-containers/qemu/migration/file.h`
- **Purpose:** File transport API surface (connect, offset parsing, multifd helpers).
- **Integration:** Used by channel dispatcher and multifd file backend paths.

## `sources/virtualization-containers/qemu/migration/global_state.c`
- **Purpose:** Saves/restores migration-global runstate metadata via VMState section `globalstate`.
- **Key symbols:** `GlobalState` struct (legacy-compatible packed fields), `global_state_store*`, `global_state_post_load`, `register_global_state`.
- **Dependencies/integration:** Runstate enum parse, VM suspension flag handling, migration option `store_global_state`.
- **Risks:** Defensive null-termination for malicious streams; subtle suspended-state restoration logic to preserve semantics on resume.

## `sources/virtualization-containers/qemu/migration/meson.build`
- **Purpose:** Build wiring for migration sources and feature-conditional files.
- **Key config:** always-built migration core files; `replication` gate toggles `colo.c`/`colo-failover.c` vs `colo-stubs.c`; optional modules gated by `rdma`, `zstd`, `qpl`, `uadk`, `qatzip`, `CONFIG_VFIO`.
- **Integration note:** Useful map for feature availability and stub replacement behavior.

## `sources/virtualization-containers/qemu/migration/migration-hmp-cmds.c`
- **Purpose:** HMP command handlers/completions for migration status, control, parameters, and snapshots.
- **Key symbols:** `hmp_info_migrate*`, `hmp_migrate*`, parameter/capability setters, completion helpers.
- **Dependencies/integration:** Bridges HMP to QMP (`qmp_*`), pretty-prints complex `MigrationInfo`/`MigrationParameters`, parses URI via `migrate_uri_parse`.
- **Risks:** Manual parameter parsing/coercion is broad; some params intentionally disallowed in HMP (e.g., block bitmap mapping via QMP only).

## `sources/virtualization-containers/qemu/migration/migration-stats.c`
- **Purpose:** Atomic migration stats utilities, especially rate-limiting checks.
- **Key symbols:** global `mig_stats`, `migration_rate_exceeded/get/set/reset`, `migration_transferred_bytes`.
- **Dependencies/integration:** Combines qemu-file/multifd/rdma byte counters; uses `BUFFER_DELAY` cycle scaling.
- **Risks/study notes:** Rate limit values are per-cycle (not raw per-second inside loop), so callers must reset each cycle correctly.

## `sources/virtualization-containers/qemu/migration/migration-stats.h`
- **Purpose:** Defines `MigrationAtomicStats` counters and rate-limit constants/API declarations.
- **Key config:** `BUFFER_DELAY=100ms`, `RATE_LIMIT_DISABLED=0`.
- **Integration:** Shared by migration core, RAM migration, throttling, and reporting paths.
- **Risk note:** Many counters are best-effort estimates; consumers should treat them as telemetry, not strict accounting.

