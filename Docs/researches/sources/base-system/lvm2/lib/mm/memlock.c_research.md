# Research: sources/base-system/lvm2/lib/mm/memlock.c

Source group: `group-003824-8278853512c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/mm/memlock.c`

**Purpose**
- Implements LVM memory-locking and process-priority control around critical device-mapper operations to reduce swap/page-fault risk during suspend/resume-sensitive paths.
- Provides no-op stubs when `DEVMAPPER_SUPPORT` is not built.

**Important symbols/configuration**
- State/counters: `_mem_locked`, `_critical_section`, `_prioritized_section`, `_memlock_count_daemon`, `_priority_raised`.
- Reservation knobs loaded by `memlock_init()`:
  - `activation/reserved_stack` (`DEFAULT_RESERVED_STACK` when threaded),
  - `activation/reserved_memory`,
  - `activation/process_priority`,
  - `activation/use_mlockall`,
  - `activation/mlock_filter` (optional map blacklist override).
- Core APIs:
  - `critical_section_inc/dec(cmd, reason)`,
  - `memlock_inc_daemon/dec_daemon(cmd)`,
  - `memlock_unlock(cmd)`, `memlock_reset()`,
  - status getters `critical_section()`, `prioritized_section()`, `memlock_count_daemon()`.
- Locking engine:
  - `_memlock_maps()` parses `cmd->proc_dir + "/self/maps"` and calls `_maps_line()` to `mlock/munlock` selected regions.
  - Optional `mlockall(MCL_CURRENT|MCL_FUTURE)` path (`_use_mlockall`), forced for daemon mode.
- Allocation pre-touch:
  - `_allocate_memory()` reserves stack/heap and touches pages to pre-commit memory (glibc-specific logic using `mallinfo/mallinfo2` heuristics).
- Debug guard:
  - `DEBUG_MEMLOCK` + x86 `_disable_mmap()` patches `mmap` entrypoint with `HLT` to catch forbidden mmap during locked periods.

**Dependencies**
- Internal: logging/helpers from `lib/misc/lib.h`, config tree access, `toolcontext` (`cmd_context`), `dm_*` helpers (`dm_udev_get_sync_support`, `dm_get_suspended_counter`, `dm_snprintf`).
- OS/libc: `mlock`, `munlock`, `mlockall`, `munlockall`, `setpriority/getpriority`, `/proc/self/maps`, `mprotect`, `dlsym`, glibc allocator behavior.

**Integration role**
- Cross-cutting runtime safety layer used by higher-level activation/suspend flows.
- `reason == "suspending"` is a semantic trigger for full critical section behavior; other reasons still raise scheduling priority.
- Designed so memory can remain locked across multiple critical-section transitions until explicit `memlock_unlock()`.

**Risks / caveats**
- Strong Linux/glibc assumptions (`/proc/self/maps`, allocator internals, optional PLT patching).
- Runtime code patching (`_disable_mmap`) is architecture/linkage-sensitive and brittle if symbol resolution/layout differs.
- Lock/unlock accounting relies on counter discipline; mismatches can leave memory locked longer or unlock too early.
- `mlock` failures on anonymous uncommitted regions are partially tolerated (`ENOMEM` special case), so lock coverage may be incomplete.
- Global static state is process-wide, so threading/fork interactions require correct `memlock_reset()` usage.

**Study notes**
- Key control flow: `critical_section_inc`/`memlock_inc_daemon` -> `_lock_mem_if_needed` -> `_lock_mem` -> `_memlock_maps`.
- Unlock flow is deferred: `critical_section_dec` lowers section state; actual unlock happens when both critical and daemon counters drop, via `memlock_unlock`/`memlock_dec_daemon`.
- Map filtering behavior is central: defaults in `_blacklist_maps` can be replaced by config filter entries.

---

## `sources/base-system/lvm2/lib/mm/memlock.h`

**Purpose**
- Public interface for memlock/priority section management used by the rest of LVM.

**Important symbols/configuration**
- API declarations:
  - section lifecycle: `critical_section_inc/dec`, `critical_section()`, `prioritized_section()`
  - daemon lock lifecycle: `memlock_inc_daemon`, `memlock_dec_daemon`, `memlock_count_daemon()`
  - lifecycle/setup: `memlock_init`, `memlock_reset`, `memlock_unlock`.
- Header comments document intended semantic contract:
  - memory always locked inside critical section,
  - lock can persist after section exit until explicit unlock,
  - `memlock_reset()` needed after fork (polldaemon).

**Dependencies**
- Forward-declared `struct cmd_context`; implementation in `memlock.c`.

**Integration role**
- Defines the synchronization/memory-locking boundary between activation logic and low-level lock implementation.

**Risks / caveats**
- API is stateful and order-sensitive; misuse of inc/dec or missing unlock/reset can cause persistent elevated priority/locked state.

**Study notes**
- Treat this as contract + lifecycle guide; behavior details (filters, mlockall path, priority restoration) live in `memlock.c`.

---

## `sources/base-system/lvm2/lib/mm/xlate.h`

**Purpose**
- Endianness compatibility header providing/normalizing host↔little/big endian conversion macros across Linux, older glibc, and non-glibc systems.

**Important symbols/configuration**
- Includes:
  - Linux: `<endian.h>`, `<byteswap.h>`.
  - Non-Linux: `<machine/endian.h>` + local `bswap_16/32/64` macro definitions.
- Macro provisioning when missing: `htobe16/32/64`, `htole16/32/64`, `be16toh`, `le16toh`.
- Branches on `BYTE_ORDER == LITTLE_ENDIAN` to define conversions correctly.
- `__COVERITY__` block undefines endian macros first to force local redefinition and avoid static-analysis “unused header” issues.

**Dependencies**
- Requires endian constants/macros (`BYTE_ORDER`, `LITTLE_ENDIAN`) and fixed-width integer types where included.

**Integration role**
- Low-level portability shim likely included by serialization/on-disk metadata code needing deterministic byte-order transforms.

**Risks / caveats**
- Macro namespace collisions are possible if platform headers define nonstandard variants.
- Correctness depends on platform endian macros being present/accurate.
- Coverity-only undef/redef behavior differs from normal builds; analyzers may see slightly different preprocessor paths.

**Study notes**
- This file is intentionally “boring infrastructure”: value is cross-platform consistency, not runtime logic.
- If auditing data-format code, verify all on-disk/network field conversions route through these macros (or equivalent).

