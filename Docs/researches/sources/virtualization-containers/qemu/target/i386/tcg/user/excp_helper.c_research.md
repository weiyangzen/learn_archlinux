# Research: sources/virtualization-containers/qemu/target/i386/tcg/user/excp_helper.c

Source group: `group-036722-86a4ac2953d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/i386/tcg/user/excp_helper.c`

**Purpose**
- User-mode x86 exception bridge for memory faults in TCG: records fault metadata in CPU state, then exits the CPU loop so host-side signal/exception handling can continue.

**Important symbols / configuration**
- `x86_cpu_record_sigsegv(...)`
  - Sets `env->cr[2]` to fault address (`CR2` semantics).
  - Builds x86 page-fault `error_code` from `maperr`, `MMUAccessType`, and user bit.
  - Forces `cs->exception_index = EXCP0E_PAGE` (page fault trap number behavior).
  - Clears interrupt-style delivery markers: `exception_is_int = 0`, `exception_next_eip = -1`.
  - Calls `cpu_loop_exit_restore(cs, ra)` to unwind to main loop with return-address restoration.
- `x86_cpu_record_sigbus(...)`
  - Delegates to `handle_unaligned_access(...)` for SIGBUS/unaligned access path.

**Dependencies**
- `cpu.h` for `CPUState`, `X86CPU`, `CPUX86State`, exception fields/constants.
- `tcg/helper-tcg.h` for loop-exit helpers.
- Implicit dependence on Linux user-mode signal frame expectations (`sigcontext.err`, `trapno`) via comment/documented behavior.

**Integration role**
- Called from user-mode memory access fault paths in i386 TCG.
- Ensures guest-visible trap metadata aligns with expected x86/Linux semantics before leaving translated execution.

**Risks**
- Tight coupling to signal ABI expectations; incorrect `error_code` bit composition would break guest fault diagnostics.
- Explicitly forcing `EXCP0E_PAGE` avoids losing trap number, but limits flexibility for alternate signaling paths.

**Study notes**
- Key design constraint: in user-only emulation, exception metadata must be encoded in existing CPU state fields before loop exit.
- Compare with system-mode exception flow to understand what is intentionally omitted here.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/user/meson.build`

**Purpose**
- Build wiring for user-mode i386 TCG helper sources in this directory.

**Important symbols / configuration**
- `i386_user_ss.add(when: ['CONFIG_TCG', 'CONFIG_USER_ONLY'], if_true: files(...))`
  - Compiles `excp_helper.c` and `seg_helper.c` only when both TCG and user-only mode are enabled.

**Dependencies**
- Meson target fragment `i386_user_ss` defined upstream in target build graph.
- Build-time config options: `CONFIG_TCG`, `CONFIG_USER_ONLY`.

**Integration role**
- Prevents these user-mode-only helpers from being linked into irrelevant configurations (e.g., non-user or non-TCG builds).

**Risks**
- Misconfigured conditions would cause missing symbols at link time or accidental cross-mode code inclusion.

**Study notes**
- Useful anchor for locating where user-only i386 control-flow/exception helpers enter the final binary.

---

### `sources/virtualization-containers/qemu/target/i386/tcg/user/seg_helper.c`

**Purpose**
- User-mode segmentation/interrupt/syscall helper logic for x86 TCG, especially fake interrupt delivery and segment loading behavior.

**Important symbols / configuration**
- `helper_syscall(env, next_eip_addend)`
  - Marks `EXCP_SYSCALL`, sets non-interrupt delivery, computes `exception_next_eip`, exits CPU loop.
- `do_interrupt_user(...)` (static)
  - For software interrupts (`is_int`), checks IDT gate DPL vs CPL and raises `#GP` (`EXCP0D_GPF`) on privilege violation.
  - Chooses IDT entry size via mode (`HF_LMA_MASK`: 16-byte in long mode, else 8-byte).
  - In user-only model, does not perform full hardware interrupt mechanics; only updates `env->eip` for `int`/`EXCP_SYSCALL`.
- `x86_cpu_do_interrupt(cs)`
  - Entrypoint used by CPU core: dispatches to `do_interrupt_user`, clears `old_exception` on successful delivery.
- `cpu_x86_load_seg(env, seg_reg, selector)`
  - Real/vm86 path: synthesizes segment cache from selector base/limit/access bits.
  - Protected mode path: defers to `helper_load_seg(...)`.

**Dependencies**
- `cpu.h` for CPU/env state and x86 flags/constants.
- `exec/helper-proto.h`, `tcg/helper-tcg.h`, `tcg/seg_helper.h` for helper interfaces.
- `accel/tcg/cpu-ldst.h` for `cpu_ldl_kernel` when reading IDT descriptors.

**Integration role**
- Connects translated instruction helpers (`syscall`, `int`, segment loads) to user-mode exception handoff model.
- Implements minimum architecturally relevant checks (notably interrupt privilege) without full kernel-mode transition emulation.

**Risks**
- Simplified user-only interrupt model may diverge from edge-case hardware behavior.
- Privilege check correctness depends on proper IDT descriptor fetch/parsing and `hflags` mode bits.
- `next_eip` handling is critical; wrong updates can desynchronize guest control flow around `int`/`syscall`.

**Study notes**
- This file is a good boundary marker between “architectural correctness required for user binaries” and “kernel transition behavior intentionally not emulated” in QEMU user mode.
- Track callers that set `exception_is_int`, `exception_next_eip`, and `exception_index` to understand full interrupt/syscall pipeline.

