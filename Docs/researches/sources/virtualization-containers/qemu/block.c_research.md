# Research: sources/virtualization-containers/qemu/block.c

Source group: `group-036046-b26ee66cac6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/block.c`

### Purpose
Core block-layer implementation for QEMU `BlockDriverState` lifecycle and graph management.  
This file handles node creation/open/reopen/close, child-link wiring, permission propagation, backing-chain manipulation, AioContext migration, runtime option parsing, and format/protocol probing.

### Important symbols and configuration
- Global registries:
  - `graph_bdrv_states`: named nodes in the block graph.
  - `all_bdrv_states`: all allocated BDS objects.
  - `bdrv_drivers`: registered block drivers.
- Driver lookup/loading:
  - `bdrv_find_format()`, `bdrv_find_protocol()`, `block_module_load(...)`.
- Runtime options:
  - `bdrv_runtime_opts`, `bdrv_create_opts_simple`.
  - Common flags/options mapping in `update_flags_from_options()` / `update_options_from_flags()`.
- Security/policy toggle:
  - `use_bdrv_whitelist`, `bdrv_format_is_whitelisted()`.
- Child contract:
  - `child_of_bds` (`BdrvChildClass`) defines attach/detach/drain/AioContext callbacks.
- Permission model:
  - `BLK_PERM_*`, cumulative parent perms, `bdrv_refresh_perms()` and transactional updates.
- Concurrency/locking markers:
  - `GRAPH_RDLOCK/WRLOCK`, `GLOBAL_STATE_CODE()`, `IO_CODE()`, drain sections, transaction framework.
- Reopen pipeline:
  - `bdrv_reopen_queue_*`, `bdrv_reopen_prepare/commit/abort`, `bdrv_reopen_multiple()`.

### Dependencies
- QEMU internals:
  - Block core (`block_int.h`, `blockjob.h`, `dirty-bitmap.h`, `block-backend.h`), coroutine and main-loop APIs, module loader, QAPI/QObject/QDict/QemuOpts, transaction helpers, RCU.
- OS/platform paths:
  - Windows path semantics (`is_windows_drive*`), BSD device probing headers.
- Tied subsystems:
  - Block jobs, block backends (`blk_*`), QMP-facing graph/node listing (`bdrv_named_nodes_list()`, `bdrv_get_xdbg_block_graph()`).

### Integration role
- Central “orchestrator” between:
  - user-facing options (`-drive`, `-blockdev`, `json:` pseudo-protocol),
  - driver vtables (`bdrv_open`, `bdrv_reopen_prepare`, `bdrv_child_perm`, etc.),
  - live graph rewrites (attach/replace/drop/append nodes),
  - and runtime safety (permissions, drain state, AioContext migration).
- Exposes high-level operations consumed across QEMU:
  - image create/open/delete, backing-file open/change, chain surgery, activation/inactivation, media operations, debug breakpoints.

### Risks and tricky areas
- Locking and drain invariants are strict; many helpers require nodes drained plus graph lock in specific mode.
- Reopen and node-replacement are transaction-heavy; partial failures rely on correct abort handlers.
- Permission propagation is asymmetric and recursive; subtle regressions can break jobs or shared access.
- Mixed option typing (`-drive` stringy vs `-blockdev` typed QAPI) is explicitly called out and can affect reopen equality checks.
- Format probing of raw-like images remains compatibility-driven and historically risky (`CVE-2008-2004` noted in comments).
- Filename/backing resolution has legacy paths (`json:`, relative backing, protocol parsing) with multiple edge cases.
- `bdrv_schedule_unref()` defers unref via BH; lifetime assumptions can be surprising if callers expect immediate teardown.

### Study notes
- Best reading order:
  1. Open path: `bdrv_open_inherit()` -> `bdrv_fill_options()` -> `bdrv_open_common()` -> `bdrv_open_driver()`.
  2. Graph wiring: `bdrv_attach_child_*`, `bdrv_replace_child_noperm()`, `bdrv_set_file_or_backing_noperm()`.
  3. Permission engine: `bdrv_get_cumulative_perm()` -> `bdrv_child_perm()` -> `bdrv_refresh_perms()` and friends.
  4. Reopen flow: queue construction (`bdrv_reopen_queue_child`) then `bdrv_reopen_multiple()`.
  5. AioContext migration: `bdrv_change_aio_context()` + transaction commit callbacks.
- Keep a mental split between:
  - “noperm” graph mutations (structure only),
  - and subsequent permission refresh transactions (policy enforcement).

