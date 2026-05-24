# Research: sources/base-system/glibc/sysdeps/mach/hurd/x86/signal-defines.sym

Source group: `group-002802-38d7f4fcf99e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/Makefile`

- **Purpose:** Subdir-scoped build wiring for Hurd/x86 sysdeps in glibc.
- **Important symbols/config:**  
  `sysdep_routines += ioperm` and `sysdep_headers += sys/io.h` (only in `misc`);  
  `gen-as-const-headers += signal-defines.sym` (in `debug` and `setjmp`);  
  `gen-as-const-headers += ucontext_i.sym` (in `stdlib`);  
  `CFLAGS-RPC_mach_port_mod_refs.c` / `CFLAGS-RPC_gsync_wake.c` force `-mno-sse -mno-mmx` (in `mach`).
- **Dependencies:** glibc make fragments, generated-constants pipeline, Hurd Mach RPC source files.
- **Integration role:** Ensures architecture-specific routines/headers and generated offset constants are available where needed; enforces FPU/SIMD constraints for sensitive RPC paths.
- **Risks:** Subdir-conditional logic is easy to miss during refactors; SSE/MMX disable flags are correctness-critical (comment references `__sigreturn2` clobber/thrash concerns).
- **Study notes:** Track where `signal-defines.sym`/`ucontext_i.sym` outputs are consumed in asm/C; confirm whether more Mach RPC files need the no-SSE/no-MMX policy.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/dl-sysdep.c`

- **Purpose:** x86 Hurd dynamic-loader sysdep composition unit.
- **Important symbols/config:** Includes `sysdeps/x86/cpu-tunables.c` then `sysdeps/mach/hurd/dl-sysdep.c`; no local functions.
- **Dependencies:** glibc loader internals, x86 CPU tunables implementation, generic Mach/Hurd `dl-sysdep` layer.
- **Integration role:** Binds architecture-specific CPU tunables into the Hurd runtime linker path.
- **Risks:** Include-order coupling can affect macro/function visibility and initialization behavior.
- **Study notes:** Verify whether this translation unit exists mainly to specialize include stacking vs. standalone logic.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/exc2signal.c`

- **Purpose:** Converts Mach exception tuples into POSIX/legacy signal + subcode for x86 Hurd.
- **Important symbols/config:**  
  `exception2signal(...)` core mapper with `posix` switch;  
  exported `_hurd_exception2signal` (POSIX mode) and `_hurd_exception2signal_legacy`;  
  maps `EXC_BAD_ACCESS`, `EXC_BAD_INSTRUCTION`, `EXC_ARITHMETIC`, `EXC_SOFTWARE`, `EXC_BREAKPOINT`, etc.; sets `detail->error`, `detail->code`.
- **Dependencies:** `<mach/exception.h>`, Hurd signal detail structs/constants (`hurd/signal.h`), libc visibility macro `libc_hidden_def`.
- **Integration role:** Central normalization layer between Mach kernel faults and user-facing signal semantics used by signal delivery code.
- **Risks:** Semantic edge cases (legacy vs POSIX code mapping), undocumented Mach codes noted in comments, possible divergence from modern kernel behavior.
- **Study notes:** Cross-check mappings against signal ABI expectations and consumers in trampoline/signal handling paths.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/ioperm.c`

- **Purpose:** Implements `ioperm()` for Hurd/x86 via Mach I/O permission RPCs.
- **Important symbols/config:**  
  Compile-time gate `HAVE_I386_IO_PERM_MODIFY`;  
  privileged port fetch `__get_privileged_ports`;  
  permission object lifecycle `__i386_io_perm_create` -> `__i386_io_perm_modify`;  
  compatibility handling `MIG_BAD_ID -> ENOSYS`.
- **Dependencies:** `<sys/io.h>`, Hurd error helpers (`__hurd_fail`), Mach i386/x86_64 RPC headers, Mach port deallocation APIs.
- **Integration role:** User-space bridge for hardware port permissions in environments with supporting kernel RPCs.
- **Risks:** Privileged capability requirement can fail; old kernels return missing-RPC behavior; arithmetic `from + num - 1` requires careful bounds reasoning.
- **Study notes:** Validate exact error surfaces for callers and whether overflow checks are handled upstream/downstream.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/set-hooks-arch.h`

- **Purpose:** x86-specific macro for emitting relative hook entries in linker sections.
- **Important symbols/config:** `SET_RELHOOK(NAME, HOOK)` emits assembly with `.section "NAME","aR"` and `.dc.a HOOK - .`.
- **Dependencies:** GNU assembler section/directive semantics; symbol-set hook infrastructure in Hurd/glibc.
- **Integration role:** Supplies machine-dependent encoding for hook tables using relocatable-relative addresses.
- **Risks:** Toolchain/assembler portability sensitivity; section flags and relocation form must match runtime iterator expectations.
- **Study notes:** Compare with non-x86 `set-hooks-arch.h` variants to understand required invariants.

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/signal-defines.sym`

- **Purpose:** Defines generated constant offsets for assembly/C boundary in signal handling.
- **Important symbols/config:**  
  `HURD_SIGSTATE__SIGALTSTACK__OFFSET`;  
  `SIGALTSTACK__SS_SP__OFFSET`, `__SS_SIZE__OFFSET`, `__SS_FLAGS__OFFSET`;  
  all via `offsetof(...)`.
- **Dependencies:** `<hurd/signal.h>`, `<signal.h>`, glibc `gen-as-const` generation flow.
- **Integration role:** Keeps low-level code synchronized with C struct layouts without hardcoded offsets.
- **Risks:** ABI/layout drift if regenerated constants are stale or not wired into all relevant subdirs.
- **Study notes:** Identify generated header consumers (likely asm trampoline/setjmp/debug paths due to Makefile entries).

## `sources/base-system/glibc/sysdeps/mach/hurd/x86/trampoline.c`

- **Purpose:** Core x86 signal-delivery frame builder and trampoline assembly for Hurd threads.
- **Important symbols/config:**  
  `_hurd_setup_sighandler(...)` builds signal stack frame, `sigcontext`, optional `ucontext_t`/`siginfo_t`;  
  helpers `fill_siginfo`, `fill_ucontext`;  
  alternate-stack handling (`SA_ONSTACK`, `SS_ONSTACK`), `SA_SIGINFO` vs legacy args;  
  extended state handling (`i386_XFLOAT_STATE`, `__i386_get_xstate_size`, 64-byte alignment, `xstate_size`);  
  RPC-interruption path via `rpc_wait_trampoline`;  
  inline asm labels `trampoline`, `rpc_wait_trampoline`, `firewall`; ABI cleanup of DF flag.
- **Dependencies:** Hurd signal/userlink internals, Mach thread state APIs, architecture-specific `mach_i386.h`, `intr-msg.h`, `ucontext`, exception constants, `__sigreturn`.
- **Integration role:** Critical bridge from interrupted Mach thread state to user signal handler invocation and safe restoration/unwind behavior.
- **Risks:** Highly ABI- and layout-sensitive; mixed C/asm and per-arch register conventions are fragile; fault-handling paths (`_hurdsig_catch_memory_fault`) and RPC retry logic are complex and easy to regress.
- **Study notes:** Treat as high-risk for refactors; verify against GCC/GDB unwinder comments noted in source; test both x86_64 and i386 paths, especially `SA_SIGINFO`, altstack, nested signals, and interrupted RPC scenarios.

