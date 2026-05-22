# Research: sources/base-system/btrfs-progs/kernel-shared/async-thread.c

## Purpose
Implements Btrfs workqueue abstraction with optional ordered work completion and adaptive concurrency thresholding.

## Important Symbols / Config
- `struct btrfs_workqueue`: wraps kernel workqueue plus ordered list, pending counters, and threshold controls.
- Allocation and ownership APIs:
  - `btrfs_alloc_workqueue`, `btrfs_destroy_workqueue`
  - `btrfs_workqueue_owner`, `btrfs_work_owner`
- Scheduling path:
  - `btrfs_queue_work` -> `btrfs_work_helper`.
- Ordered completion path:
  - `run_ordered_work(...)` ensures ordered callback execution and safe free timing.
- Threshold logic:
  - `NO_THRESHOLD`, `DFT_THRESHOLD`.
  - `thresh_queue_hook`/`thresh_exec_hook` dynamically adjust `max_active`.
- Memory-ordering correctness:
  - `smp_mb__before_atomic` + `smp_rmb` pairing around `WORK_DONE_BIT`.

## Dependencies
- Includes `kernel-lib/bitops.h`, `kernel-lib/trace.h`, `async-thread.h`, `common/internal.h`.
- Uses kernel workqueue APIs and list/spinlock primitives.

## Integration Role
Provides shared async execution semantics for kernel-shared subsystems in userspace build context, including ordered post-processing behavior needed by some Btrfs workflows.

## Risks
- Concurrency-heavy code; list/flag misuse can cause ordering bugs or UAF.
- Threshold tuning is heuristic; misconfiguration can underutilize or overcongest workers.
- Ordered/free callback contracts are strict; caller mistakes can break lifetime guarantees.

## Study Notes
- Follow lifecycle: `btrfs_init_work` -> `btrfs_queue_work` -> optional ordered callbacks -> `ordered_free`.
- Pay attention to comments documenting non-reentrancy and recycling hazards.
