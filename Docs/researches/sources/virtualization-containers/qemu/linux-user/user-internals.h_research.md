# Research: sources/virtualization-containers/qemu/linux-user/user-internals.h

Source group: `group-036484-281c5bd017c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/linux-user/strace.list`

- **Purpose**: Declarative syscall trace table for linux-user QEMU; maps `TARGET_NR_*` syscall numbers to syscall names, optional format strings, argument-printer callbacks, and return-printer callbacks.
- **Important symbols/config**:
  - Entry shape: `{ nr, "name", "fmt"|NULL, print_args_fn|NULL, print_ret_fn|NULL }`.
  - Heavy `#ifdef TARGET_NR_*` gating makes the table target-arch/ABI dependent.
  - Comment warns format-string edits must stay compatible with string locking in `strace.c`.
- **Dependencies**:
  - `TARGET_NR_*` constants from syscall number headers.
  - `print_*` and `print_syscall_ret_*` helpers defined elsewhere in linux-user syscall/strace code.
- **Integration role**: Central dispatch metadata used by runtime syscall tracing/logging to render guest syscalls in readable form.
- **Risks**:
  - Format strings can desync from actual argument types/order.
  - Missing printers reduce observability (`NULL` path).
  - Arch-specific duplication/legacy entries (`old*`, `osf_*`, `unused*`) can mask regressions.
- **Study notes**:
  - Treat this as ABI-facing logging contract, not execution logic.
  - When adding syscall support, update both handler and trace entry/printer coverage.

## `sources/virtualization-containers/qemu/linux-user/syscall_defs.h`

- **Purpose**: Core linux-user ABI definition header: target-side constants, ioctl encodings, syscall-related structs, signal/stat/statfs layouts, and arch-conditional ABI variants.
- **Important symbols/config**:
  - `TARGET_SYS_*` socketcall op numbers; `IPCOP_*` IPC multiplexed op numbers.
  - ioctl encoding system: `TARGET_IOC_*`, `TARGET_IO*` macros with arch-dependent `SIZEBITS/DIRBITS`.
  - Huge set of `struct target_*` ABI mirrors (`sockaddr*`, time structs, sigaction/siginfo, stat/stat64/statfs/statx, sched/open_how, etc.).
  - Arch feature knobs like `USE_UID16`, `TARGET_ARCH_WANT_SYS_OLD_MMAP`, `TARGET_STAT_HAVE_NSEC`.
- **Dependencies**:
  - Includes: `syscall_nr.h`, `target_signal.h`, `target_resource.h`, `termbits.h`, `target_mman.h`, `socket.h`, `target_errno_defs.h`, `target_fcntl.h`.
  - Host/kernel type headers indirectly via included files.
- **Integration role**: Shared ABI contract for syscall marshaling/unmarshaling, ioctl translation, and structure thunking across linux-user subsystem.
- **Risks**:
  - Any struct layout/packing mistake breaks guest compatibility silently.
  - Arch `#if` complexity is high; easy to regress one target while fixing another.
  - Kernel/userspace drift (new fields/ioctls) requires careful incremental updates.
- **Study notes**:
  - Read with target ABI matrix in mind (32/64-bit, endian, per-arch packing).
  - Cross-check with `syscall_types.h` and thunk logic for conversion correctness.

## `sources/virtualization-containers/qemu/linux-user/syscall_types.h`

- **Purpose**: Type-descriptor registry for thunk engine; describes field-level layouts using `STRUCT(...)`/`STRUCT_SPECIAL(...)` macros for ioctl/syscall argument conversion.
- **Important symbols/config**:
  - Descriptor primitives: `TYPE_*`, `MK_STRUCT`, `MK_ARRAY`, `TYPE_PTRVOID`, `TYPE_NULL`.
  - Covers many kernel ABI structs (networking, block, fb/vt, dm/drm, btrfs, rtc, usbfs, sound, loop, etc.).
  - Conditional blocks keyed by target features/config (`TARGET_TCGETS2`, `CONFIG_USBFS`, BTRFS macros).
- **Dependencies**:
  - Consumed by thunk registration code (`thunk.c` + generated/related thunk tables).
  - Depends on constants/macros from kernel headers and `syscall_defs.h` include chain.
- **Integration role**: Declarative schema used to auto-convert host/target struct fields (size, alignment, endian) without handwritten converters for each type.
- **Risks**:
  - Descriptor drift from real C struct definitions causes subtle memory corruption.
  - Flexible/variable-size tails require special handling; descriptors can under-specify runtime bounds.
- **Study notes**:
  - Compare each descriptor against corresponding `struct target_*` definition.
  - `STRUCT_SPECIAL` types usually imply custom printers/converters.

## `sources/virtualization-containers/qemu/linux-user/thunk.c`

- **Purpose**: Generic thunking runtime converting scalar/array/struct data between target and host ABI representations and printing decoded values for tracing.
- **Important symbols/config**:
  - Global registry: `StructEntry *struct_entries`, `max_struct_entries`.
  - Registration APIs: `thunk_register_struct`, `thunk_register_struct_direct`.
  - Core conversion: `thunk_convert(dst, src, type_ptr, to_host)`.
  - Debug print: `thunk_print`.
  - Bitmask translators: `target_to_host_bitmask_len`, `host_to_target_bitmask_len`.
- **Dependencies**:
  - `user/thunk.h` type system (`argtype`, `StructEntry`, `TYPE_*`, size/align helpers).
  - Byte-swap helpers `tswap*`; GLib allocators; `qemu_log`.
- **Integration role**: Low-level engine used by ioctl/syscall marshaling paths to safely translate binary layouts across differing ABIs.
- **Risks**:
  - Wrong size/alignment metadata propagates into incorrect field offsets.
  - Cross-width signedness paths (`TYPE_LONG` 32/64 mismatch) are bug-prone.
  - `TYPE_OLDDEVT` special-case handling relies on dynamic type-size correctness.
- **Study notes**:
  - Validate conversion paths per host/target long-size combination.
  - Struct-specific converters (`se->convert`) override generic behavior; audit those for edge cases.

## `sources/virtualization-containers/qemu/linux-user/trace-events`

- **Purpose**: Tracepoint declarations for linux-user subsystem (signal handling and mmap paths).
- **Important symbols/config**:
  - Signal trace events: `user_handle_signal`, `user_host_signal`, `user_setup_frame`, etc.
  - MM trace events: `target_mmap`, `target_mprotect`, `target_munmap`, completion event.
  - Uses QEMU trace format strings and typed argument signatures.
- **Dependencies**:
  - QEMU tracing build system generates C headers/sources from this file.
  - Emission sites in `signal.c`, `mmap.c`, and target-specific signal code.
- **Integration role**: Runtime observability layer for debugging guest signal delivery and address-space operations.
- **Risks**:
  - Format/signature mismatch with call sites can break trace build/runtime.
  - Sparse trace coverage outside listed areas limits root-cause visibility.
- **Study notes**:
  - Pair with generated `trace/trace-linux_user.h` and call-site grep to map event lifecycles.

## `sources/virtualization-containers/qemu/linux-user/trace.h`

- **Purpose**: Minimal include shim exposing generated linux-user trace API.
- **Important symbols/config**:
  - Single include: `#include "trace/trace-linux_user.h"`.
- **Dependencies**:
  - Generated header from trace-events processing.
- **Integration role**: Normalized include point for linux-user source files needing trace macros/functions.
- **Risks**:
  - Build-order/generation issues if trace artifacts are stale/missing.
- **Study notes**:
  - No logic here; significance is in build integration and include consistency.

## `sources/virtualization-containers/qemu/linux-user/uaccess.c`

- **Purpose**: Guest userspace memory access helpers (`lock_user`, copy helpers, guest string length) with access checks and optional remap-debug behavior.
- **Important symbols/config**:
  - `lock_user(type, guest_addr, len, copy)` checks `access_ok_untagged`, strips tags, maps guest-to-host.
  - `unlock_user` only compiled under `CONFIG_DEBUG_REMAP`.
  - `copy_from_user` / `copy_to_user` return `-TARGET_EFAULT` on invalid guest access.
  - `target_strlen` scans page-by-page with overflow/wrap protection.
- **Dependencies**:
  - `thread_cpu`, `cpu_untagged_addr`, `g2h_untagged`, `access_ok_untagged`, target errno macros.
  - GLib alloc/mem helpers; QEMU string utility.
- **Integration role**: Core safety boundary for syscall handlers touching guest pointers.
- **Risks**:
  - Incorrect `len`/direction at callers can leak or corrupt memory.
  - `CONFIG_DEBUG_REMAP` behavior differs from normal mode; bugs may be config-sensitive.
  - String scanning is O(length) and page-walk based; attacker-controlled pointers can stress it.
- **Study notes**:
  - Audit all syscall paths for strict lock/unlock symmetry and checked lengths.
  - Distinguish read vs write verify types carefully.

## `sources/virtualization-containers/qemu/linux-user/uname.c`

- **Purpose**: uname virtualization utilities: map emulated CPU to guest-visible machine string, retrieve/override kernel release, and parse release into numeric version.
- **Important symbols/config**:
  - `cpu_to_uname_machine(CPUArchState*)` has special ARM/i386 logic; fallback `UNAME_MACHINE`.
  - `sys_uname(struct new_utsname*)` copies host `uname` fields into kernel-style struct.
  - `relstr_to_int("x.y.z") -> 0xXXYYZZ`.
  - `get_osversion()` caches parsed release; respects `qemu_uname_release` override.
  - `init_qemu_uname_release()` enforces `UNAME_MINIMUM_RELEASE` floor.
- **Dependencies**:
  - `qemu_uname_release` global, target CPU feature/property APIs, `uname(2)`, `new_utsname`.
- **Integration role**: Controls guest perception of architecture/kernel version for compatibility-sensitive software paths.
- **Risks**:
  - Incorrect machine/release string can alter guest feature detection.
  - Release parser only consumes first three numeric components.
  - Static cache in `get_osversion` assumes stable config post-init.
- **Study notes**:
  - Check call sites where uname data influences syscall emulation branches.
  - ARM/i386 branches are intentionally heuristic, not exact CPU model identity.

## `sources/virtualization-containers/qemu/linux-user/uname.h`

- **Purpose**: Public interface for linux-user uname helpers.
- **Important symbols/config**:
  - Declarations: `cpu_to_uname_machine`, `sys_uname`.
  - Includes both `<sys/utsname.h>` and `<linux/utsname.h>` for struct compatibility.
- **Dependencies**:
  - Consumed by linux-user modules needing uname mapping or wrapped uname retrieval.
- **Integration role**: Header-level contract for uname virtualization utilities.
- **Risks**:
  - Dual utsname header usage can be platform-sensitive if host headers diverge.
- **Study notes**:
  - Keep function signatures in sync with `uname.c`; small API surface.

## `sources/virtualization-containers/qemu/linux-user/user-internals.h`

- **Purpose**: Central internal header for linux-user runtime: globals, syscall/ioctl interfaces, helper APIs, target/host ABI utilities, and arch-conditional helpers.
- **Important symbols/config**:
  - Core syscall entry: `do_syscall(...)`; error helper `is_error`.
  - `IOCTLEntry` schema (`target_cmd`, `host_cmd`, access flags, handler, arg types).
  - Global runtime state: `thread_cpu`, `qemu_uname_release`, `mmap_min_addr`, exec path vars.
  - ABI helper `target_offset64` and arch-specific `regpairs_aligned(...)`.
  - Parallel execution helper `begin_parallel_context(...)`.
- **Dependencies**:
  - Includes thunk APIs, log, TB flush/translation-block headers, and target-specific headers at end (`target_cpu.h`, `target_structs.h`).
- **Integration role**: Glue contract linking syscall dispatch, memory/map setup, signal/vm86 helpers, and target-specific extensions.
- **Risks**:
  - High coupling; signature/ABI changes ripple widely.
  - Arch-specific inline logic (register pairing/alignment) is easy to regress.
- **Study notes**:
  - Useful roadmap header for linux-user subsystem architecture.
  - Follow included target-specific headers last to resolve per-arch overrides.

## `sources/virtualization-containers/qemu/linux-user/user-mmap.h`

- **Purpose**: linux-user mmap/shm internal API and guest address layout globals.
- **Important symbols/config**:
  - Externs: `task_unmapped_base`, `elf_et_dyn_base` (compat layout tuning, including `-R` constrained guest VA space).
  - APIs: `target_madvise`, `target_shmat`, `target_shmdt`.
  - Notes describe `TASK_UNMAPPED_BASE` vs `ELF_ET_DYN_BASE` behavior for PIE/interpreter spacing.
- **Dependencies**:
  - Includes `user/mmap.h`; uses `CPUArchState`, `abi_ulong`.
- **Integration role**: Header contract for guest virtual memory placement and SysV shared memory hooks.
- **Risks**:
  - Wrong base calculations can break loader placement or brk growth.
  - Shared-memory attach/detach semantics must align with guest ABI and host constraints.
- **Study notes**:
  - Pair with mmap implementation and ELF loader logic for full placement flow.

## `sources/virtualization-containers/qemu/linux-user/vm86.c`

- **Purpose**: x86-only linux `vm86` syscall emulation support; transitions between 32-bit protected mode context and virtual-8086 guest execution state.
- **Important symbols/config**:
  - State save/restore: `save_v86_state`, `return_to_32bit`.
  - Trap/interrupt handling: `handle_vm86_trap`, `do_int`, revectored checks via bitmaps.
  - Entry API: `do_vm86(env, subfunction, vm86_addr)`; handles install-check and unsupported subfunctions.
  - Flag masks: `SAFE_MASK`, `RETURN_MASK`, `v86mask` selection by emulated CPU type.
- **Dependencies**:
  - `TaskState` fields (`target_v86`, `vm86_saved_regs`, `vm86plus`, `v86flags/mask`), x86 CPU segment helpers, user memory lock macros.
- **Integration role**: Niche compatibility path enabling legacy vm86 behavior in i386 linux-user emulation.
- **Risks**:
  - Complex flag/segment semantics; subtle correctness/security issues possible.
  - Unsupported vm86 subfunctions return `-TARGET_EINVAL` (behavior gaps).
  - Depends on correct guest-structure marshaling and interrupt vector assumptions.
- **Study notes**:
  - Best audited alongside x86 exception delivery and `target_vm86plus_struct` definitions.
  - Logging via `DEBUG_VM86` is valuable when debugging legacy DOS-like interrupt flows.

