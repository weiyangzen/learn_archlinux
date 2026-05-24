# Research: sources/virtualization-containers/qemu/include/user/page-protection.h

Source group: `group-036466-a41e50466075`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/user/abitypes.h`
- **Purpose**: Defines target-ABI-sized/aligned primitive types (`abi_*`) for linux-user mode, plus ABI-aware long formatting and byte-swap helper.
- **Important symbols/config**:
  - `TARGET_ABI_BITS` (`32` for `TARGET_ABI32`, otherwise `TARGET_LONG_BITS`).
  - Per-target alignment overrides (`TARGET_M68K`, i386-32, SH4, OR1K, MICROBLAZE).
  - `abi_short/int/long/llong` and unsigned variants with `__attribute__((aligned(...)))`.
  - `TARGET_ABI_FMT_lx/ld/lu` for ABI-correct printf formats.
  - `tswapal()` dispatches to `tswap32` or `tswapl`.
- **Dependencies**: `exec/cpu-defs.h`, `user/tswap-target.h`, target macros (`TARGET_*`).
- **Integration role**: Core ABI contract used by syscall marshaling/thunking and user-mode target data layout.
- **Risks**:
  - Wrong target macro set can silently produce bad alignment/formatting.
  - 32-bit ABI on 64-bit host/target combinations is a common footgun.
- **Study notes**: Trace where `abi_long` and `TARGET_ABI_FMT_*` are used in syscall structs and formatting paths.

### `sources/virtualization-containers/qemu/include/user/cpu_loop.h`
- **Purpose**: Declares user-mode CPU main loop and signal/fault exit interfaces.
- **Important symbols/config**:
  - `adjust_signal_pc()` maps host signal PC to unwind-safe PC + guest access type.
  - `handle_sigsegv_accerr_write()` attempts write-fault recovery/retry.
  - `cpu_loop_exit_sigsegv/sigbus()` are `G_NORETURN` exits back to main loop with fault metadata.
  - `cpu_loop(CPUArchState *env)` main execution loop entry.
- **Dependencies**: `exec/vaddr.h`, `exec/mmu-access-type.h`, `CPUState`, `CPUArchState`, `sigset_t`.
- **Integration role**: Boundary between host signal delivery and guest exception semantics in linux-user TCG execution.
- **Risks**:
  - PC adjustment errors can misclassify read/write/exec faults.
  - Fault-retry logic must match page protection and TB invalidation behavior.
- **Study notes**: Pair with signal handler implementation and TCG CPU ops hooks to understand full fault path.

### `sources/virtualization-containers/qemu/include/user/guest-base.h`
- **Purpose**: Exposes guest-to-host virtual address base state for user emulation.
- **Important symbols/config**:
  - `guest_base` (host offset applied to guest addresses).
  - `have_guest_base` (whether mapping base is active/valid).
- **Dependencies**: `CONFIG_USER_ONLY`.
- **Integration role**: Shared global used by address conversion helpers and memory/syscall code.
- **Risks**:
  - Global state misuse in mixed initialization paths can corrupt address translation.
- **Study notes**: Find initialization site(s) and lifecycle around `-R reserved_va`/mapping setup.

### `sources/virtualization-containers/qemu/include/user/guest-host.h`
- **Purpose**: Inline helpers for guest↔host address conversion and validity checks.
- **Important symbols/config**:
  - Globals: `reserved_va`, `guest_addr_max`.
  - `cpu_untagged_addr_vaddr()` via `tcg_ops->untagged_addr` when available.
  - `g2h_untagged_vaddr`, `g2h_vaddr`, `h2g_valid`, `h2g_nocheck`, `h2g`.
  - `COMPILING_PER_TARGET` section provides `abi_ptr` variants to avoid sign-extension bugs.
- **Dependencies**: `exec/vaddr.h`, `user/guest-base.h`, `accel/tcg/cpu-ops.h`, `assert`.
- **Integration role**: Central translation layer consumed by syscall/memory helpers and target-independent code.
- **Risks**:
  - Using `vaddr` helpers instead of `abi_ptr` for syscall args can break addresses above 2GB on 32-bit guests.
  - `h2g_nocheck` bypasses safety; callers must enforce validity.
- **Study notes**: Audit callsites for incorrect signed `abi_long` address handling.

### `sources/virtualization-containers/qemu/include/user/mmap.h`
- **Purpose**: Declares linux-user mmap-family wrappers and allocation search helpers.
- **Important symbols/config**:
  - `mmap_next_start` optimization cursor for hintless mmaps.
  - `target_mmap/munmap/mremap/mprotect`.
  - `mmap_find_vma(start,size,alignment)`.
  - `mmap_fork_start/end` annotations (`TSA_NO_TSA`) for fork-time lock behavior.
- **Dependencies**: `user/abitypes.h`, host `off_t`.
- **Integration role**: Front door for guest virtual memory mapping semantics in user mode.
- **Risks**:
  - ABI width/alignment mismatches in args/returns can corrupt mappings.
  - `mmap_next_start` optimization must stay coherent with actual free-space state.
- **Study notes**: Correlate with page-protection subsystem and guest address range constraints.

### `sources/virtualization-containers/qemu/include/user/page-protection.h`
- **Purpose**: Page flag management and region queries for user-mode guest memory.
- **Important symbols/config**:
  - `page_unprotect`, `page_get_flags`, `page_set_flags`, `page_reset_target_data`.
  - Range queries: `page_check_range`, `page_check_range_empty`, `page_find_range_empty`.
  - Per-page side data API: `page_get_target_data(address,size)`.
  - Region walk/debug: `walk_memory_regions`, `page_dump`.
  - Locking contract documented for mmap lock.
- **Dependencies**: `exec/vaddr.h`, `exec/translation-block.h`, `CPUState`, `tb_page_addr_t`.
- **Integration role**: Connects guest memory map changes to code invalidation/TB coherence and metadata lifecycle.
- **Risks**:
  - Ignoring lock preconditions can race with mappings.
  - Incorrect `set_flags/clr_flags` use may desync write permissions vs `PAGE_WRITE_ORG`.
- **Study notes**: Follow callers that hold mmap lock; inspect TB invalidation on permission changes.

### `sources/virtualization-containers/qemu/include/user/safe-syscall.h`
- **Purpose**: Defines signal-race-safe host syscall mechanism for interruptible guest syscalls.
- **Important symbols/config**:
  - `safe_syscall_base(int *pending, long number, ...)` (assembly core).
  - `safe_syscall_set_errno_tail(int value)`.
  - Assembly markers: `safe_syscall_start`, `safe_syscall_end`.
  - Macro `safe_syscall(...)` passes `signal_pending` from task state.
- **Dependencies**: `get_task_state(thread_cpu)->signal_pending` context, signal handler PC inspection path.
- **Integration role**: Critical correctness layer ensuring guest EINTR/restart behavior matches kernel semantics without libc race.
- **Risks**:
  - Using libc `syscall` in interruptible paths can introduce lost-interrupt races.
  - Contract requires callers to handle `-1`/`errno==QEMU_ERESTARTSYS` correctly.
- **Study notes**: Map where guest syscall dispatch retries/rewinds PC after `QEMU_ERESTARTSYS`.

### `sources/virtualization-containers/qemu/include/user/signal.h`
- **Purpose**: Minimal user-mode signal translation declarations.
- **Important symbols/config**:
  - `target_to_host_signal(int sig)` mapping API with failure semantics.
  - `host_interrupt_signal` global.
- **Dependencies**: user-only build guard (`CONFIG_USER_ONLY`).
- **Integration role**: Used wherever guest signal numbers are translated for host signaling paths.
- **Risks**:
  - Bad mappings can misdeliver/lose signals.
- **Study notes**: Inspect per-target signal tables and failure handling for out-of-range/unsupported signals.

### `sources/virtualization-containers/qemu/include/user/thunk.h`
- **Purpose**: Generic host↔target data marshaling (“thunking”) for syscall structures/bitmasks.
- **Important symbols/config**:
  - `argtype` enum and builders `MK_PTR/MK_ARRAY/MK_STRUCT`.
  - `StructEntry`: field descriptors, offsets, converters, sizes/alignments, name.
  - Registration/conversion APIs: `thunk_register_struct*`, `thunk_convert`, `thunk_print`.
  - `thunk_type_size()`/`thunk_type_align()` inline logic for host vs target ABI, including `TYPE_OLDDEVT` per-arch quirks.
  - Bitmask translators: `target_to_host_bitmask_len`, `host_to_target_bitmask_len`.
- **Dependencies**: `cpu.h`, `user/abitypes.h`, target/host arch macros, `g_assert_not_reached`.
- **Integration role**: Foundation for translating complex syscall arguments and legacy ABI types safely.
- **Risks**:
  - Incorrect struct descriptors/offset tables cause silent memory corruption.
  - `TYPE_OLDDEVT` architecture-specific branches are fragile and easy to regress.
- **Study notes**: Review struct registration sites and verify size/alignment parity against kernel UAPI headers.

### `sources/virtualization-containers/qemu/include/user/tswap-target.h`
- **Purpose**: Target-long-size-aware swap helpers for target-endian conversions.
- **Important symbols/config**:
  - `tswapl` maps to `tswap32` or `tswap64` by `TARGET_LONG_SIZE`.
  - `bswaptls` maps to `bswap32s` or `bswap64s`.
- **Dependencies**: `exec/cpu-defs.h`, `exec/tswap.h`.
- **Integration role**: Low-level primitive reused by ABI and thunk/syscall conversion code.
- **Risks**:
  - Wrong `TARGET_LONG_SIZE` configuration breaks long-width data conversion globally.
- **Study notes**: Trace `tswapl/tswapal` usage in syscall argument and structure marshaling paths.

