# Research: sources/virtualization-containers/qemu/migration/ram.h

Source group: `group-036517-80614e37c822`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/migration/ram.c`

- **Purpose**
  - Core implementation of RAM live migration in QEMU across precopy, postcopy, mapped-ram file mode, multifd, RDMA, XBZRLE compression, COLO, and Linux UFFD write-tracking.
  - Owns both source-side send path and destination-side load path, plus bitmap/state lifecycle.

- **Important symbols / configuration**
  - `RAMState`: central migration runtime state (dirty counters, page search cursors, request queues, locks, postcopy hinting).
  - `PageSearchStatus`: per-channel scan cursor and host-page send boundaries.
  - `RAM_SAVE_FLAG_*` protocol usage in stream encode/decode paths (`save_page_header`, `ram_load_precopy`, `ram_load_postcopy`).
  - XBZRLE path: `xbzrle_init`, `save_xbzrle_page`, `xbzrle_cache_resize`, global `XBZRLE` buffers/cache.
  - Dirty tracking/sync: `migration_bitmap_sync`, `physical_memory_sync_dirty_bitmap`, `migration_bitmap_clear_dirty`, discard-aware bitmap cleanup.
  - Postcopy request handling: `ram_save_queue_pages`, `get_queued_page`, `ram_save_host_page_urgent`, page hint exchange.
  - Mapped RAM mode: `MappedRamHeader`, `mapped_ram_setup_ramblock`, `parse_ramblock_mapped_ram`, `read_ramblock_mapped_ram`.
  - Linux-only write tracking: `ram_write_tracking_*`, `poll_fault_page`, UFFD registration/protection.
  - Registration glue: `savevm_ram_handlers`, `ram_mig_init`.

- **Dependencies**
  - Migration core/config/stats (`migration.h`, `migration-stats.h`, `options.h`, `register.h`).
  - Memory and RAMBlock internals (`system/ramblock.h`, `system/physmem.h`, dirty log APIs).
  - Transfer backends (`multifd.h`, `rdma.h`, `qemu-file.h`).
  - Postcopy subsystem (`postcopy-ram.h`, return-path request flow).
  - Linux UFFD (`qemu/userfaultfd.h`) for background snapshot/write-tracking.
  - COLO path (`migration/colo.h`) and runstate/throttle/dirtylimit control.

- **Integration role**
  - Acts as the migration RAM engine behind savevm callbacks: setup, iterate, complete, load, cleanup, resume preparation.
  - Bridges migration transport and memory dirty-log semantics; ensures stream-level compatibility and page ownership semantics across channels.
  - Coordinates legacy and new modes simultaneously (per-section/per-round multifd sync, mapped-ram stream layout, postcopy preempt).

- **Risks / sharp edges**
  - Very long RCU critical sections in save/load loops can delay reclamation and complicate latency under pressure.
  - Concurrency complexity around `bitmap_mutex`, postcopy urgent queue, and page-hint handoff; correctness depends on strict lock/ordering assumptions.
  - Protocol/format assumptions are strict (flag combinations, alignment, page size matching, end markers); mismatches become hard failures.
  - Comments note endianness caveat for bitmap transfer (“big endian won’t work”) and compatibility padding concerns.
  - Many `assert`/`g_assert_not_reached` paths can terminate process in unexpected platform/state combinations.
  - Multiple modes interact (multifd + postcopy + mapped-ram + RDMA); regression risk is high when changing shared helpers.

- **Study notes**
  - Trace a full source flow: `ram_save_setup` → `ram_save_iterate` → `ram_save_complete`.
  - Trace destination flow: `ram_load_setup` → `ram_load_precopy`/`ram_load_postcopy` → `ram_load_cleanup`.
  - Cross-read with `migration/migration.c`, `migration/postcopy-ram.c`, `migration/multifd*.c`, `migration/rdma.c`, and `system/physmem` dirty-log APIs.
  - Pay attention to mode gates (`migrate_*()` checks) before modifying behavior; many branches are capability- and state-dependent.

### FILE: `sources/virtualization-containers/qemu/migration/ram.h`

- **Purpose**
  - Public interface and protocol constants for RAM migration module.

- **Important symbols / configuration**
  - Stream flags: `RAM_SAVE_FLAG_ZERO`, `MEM_SIZE`, `PAGE`, `EOS`, `CONTINUE`, `XBZRLE`, `HOOK`, `MULTIFD_FLUSH`.
  - Iteration helpers: `RAMBLOCK_FOREACH_NOT_IGNORED`, `RAMBLOCK_FOREACH_MIGRATABLE`.
  - Exported APIs for queueing postcopy pages, bitmap sync/reload, discard handling, write-tracking, COLO RAM cache, and accounting (`ram_transferred_add`, `ram_bytes_total`, etc.).

- **Dependencies**
  - Migration QAPI types, RAM address types, CPU common types, IO channel abstractions.

- **Integration role**
  - Defines the contract used by other migration components (postcopy return path, multifd/RDMA glue, COLO code, background snapshot logic).

- **Risks / sharp edges**
  - Flag-space is tightly constrained by page-aligned address encoding; adding new flags must preserve this invariant.
  - Macros rely on caller holding ramlist mutex or RCU; misuse can cause races/use-after-free patterns.
  - Header comments document removed/legacy flags; compatibility assumptions are easy to break if cleaned up carelessly.

- **Study notes**
  - Treat this header as migration RAM API boundary; verify every exported function against state preconditions in `ram.c`.
  - When extending stream format, audit both sender and loader paths and compatibility behavior across old/new peers.

