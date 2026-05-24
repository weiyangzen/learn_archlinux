# Research: sources/gaming/wine/dlls/vcomp/Makefile.in

Source group: `group-019580-e9501229c995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/vcomp/Makefile.in`
**Purpose**
- Declares the Wine module build target `vcomp.dll` and its compilation units.

**Important symbols/configuration**
- `MODULE = vcomp.dll`
- `SOURCES = fork.c main.c`

**Dependencies**
- Relies on Wine’s `Makefile.in` build system conventions (module/spec linkage handled elsewhere).

**Integration role**
- Minimal build manifest tying low-level call wrapper (`fork.c`) and runtime/API implementation (`main.c`) into the exported `vcomp` DLL.

**Risks**
- No explicit risk in this file; correctness depends on symbol/export alignment with `vcomp.spec`.

**Study notes**
- Treat as the entry point for understanding file composition only; behavior lives in `fork.c`/`main.c`.

---

## `sources/gaming/wine/dlls/vcomp/fork.c`
**Purpose**
- Provides architecture-specific assembly implementation of `_vcomp_fork_call_wrapper`, a callback trampoline used to invoke OpenMP-style worker functions with reconstructed argument lists and ABI-correct register/stack setup.

**Important symbols/configuration**
- `_vcomp_fork_call_wrapper` defined per target:
  - `__i386__`, `__x86_64__`, `__arm__`, `__aarch64__`
- Uses `__ASM_GLOBAL_FUNC`, CFI/SEH directives for unwind/debug correctness.
- `#if 0 #pragma makedep arm64ec_x64` present but disabled.

**Dependencies**
- Wine asm macros from `wine/asm.h`
- Windows ABI expectations per architecture.

**Integration role**
- Called from `main.c` (`_vcomp_fork`, `c2vectparallel_wrapper`, worker thread path) to execute user callbacks with varargs payload safely across ABIs.

**Risks**
- Highly ABI-sensitive; small calling convention mistakes can cause silent corruption/crashes.
- Stack alignment and argument count handling differ by architecture; regressions are easy when adding platforms (e.g., arm64ec note suggests incomplete support path).

**Study notes**
- This file is the core ABI bridge; verify alongside call sites in `main.c` whenever changing callback signatures or vararg handling.

---

## `sources/gaming/wine/dlls/vcomp/main.c`
**Purpose**
- Main `vcomp` runtime implementation for Wine: OpenMP-like thread/team management, synchronization primitives, loop scheduling, reductions/atomics, and public `omp_*` + `_vcomp_*` APIs.

**Important symbols/configuration**
- Global runtime state:
  - `vcomp_context_tls`, `vcomp_module`, `vcomp_max_threads`, `vcomp_num_threads`, `vcomp_num_procs`, `vcomp_nested_fork`
  - shared lock `vcomp_section`, idle-worker list `vcomp_idle_threads`
- Key structs:
  - `vcomp_thread_data`, `vcomp_team_data`, `vcomp_task_data`
- Scheduling flags:
  - `VCOMP_DYNAMIC_FLAGS_STATIC`, `CHUNKED`, `GUIDED`, `INCREMENT`
- Thread/fork core:
  - `_vcomp_fork`, `_vcomp_fork_worker`, `_vcomp_barrier`
- Loop partitioning:
  - `_vcomp_for_static_simple_init(_i8)`, `_vcomp_for_static_init(_i8)`, `_vcomp_for_dynamic_init`, `_vcomp_for_dynamic_next`
- Atomics/reductions:
  - `_vcomp_atomic_*` and `_vcomp_reduction_*` for i1/i2/i4/i8/r4/r8
- OpenMP API surface:
  - `omp_get_*`, `omp_set_*`, lock APIs, `omp_in_parallel`, `omp_get_wtime/wtick`
- Extra vector helper:
  - `C2VectParallel` + `c2vectparallel_wrapper`

**Dependencies**
- Win32/Wine primitives: TLS, heaps, threads, critical sections, condition variables, interlocked ops, `GetSystemInfo`, `DllMain`.
- Wine debug/list/asm helpers.

**Integration role**
- Implements most exports listed in `vcomp.spec`.
- Uses `fork.c` trampoline to execute user parallel callbacks and vector-loop callbacks.
- Establishes per-thread context via TLS and participates in DLL lifecycle cleanup in `DllMain`.

**Risks**
- Partial implementation: several APIs are explicit stubs/semi-stubs (`omp_get_dynamic`, `_vcomp_flush`, etc.), which may diverge from native behavior.
- Arithmetic edge cases:
  - Division atomics don’t guard divide-by-zero.
  - Loop range math can overflow (some cases acknowledged in comments).
- Concurrency sensitivity:
  - Shared global critical section may become contention hot spot.
  - Worker idle timeout (5s) and module refcount/thread teardown are delicate.
- Type-punning for float/double CAS uses pointer reinterpretation patterns that are compiler/aliasing sensitive.

**Study notes**
- Start from `_vcomp_fork` to understand execution model, then `_vcomp_for_*` scheduling, then reductions.
- Compare behavior comments (“According to tests native vcomp…”) against Wine test coverage when modifying semantics.
- `C2VectParallel` is a specialized compatibility path worth isolating in tests.

---

## `sources/gaming/wine/dlls/vcomp/vcomp.spec`
**Purpose**
- Export definition file for `vcomp.dll`: names, calling conventions, aliases, and stub declarations.

**Important symbols/configuration**
- Exports broad `_vcomp_atomic_*`, `_vcomp_reduction_*`, scheduling, fork, barrier, critsect, and `omp_*` APIs.
- Aliases:
  - `_vcomp_reduction_u{1,2,4,8}` mapped to signed implementations.
  - nested lock init/destroy mapped to non-nested lock functions.
- Stubs declared for unimplemented functions (`_vcomp_copyprivate_*`, ordered APIs, some `_i8` dynamic loop variants, etc.).

**Dependencies**
- Must match implemented symbols/signatures in `main.c` and wrapper in `fork.c`.

**Integration role**
- Contract between Wine loader/PE exports and runtime implementation; determines what binaries can link/call.

**Risks**
- Signature mismatch risk is high (especially varargs and 64-bit integer types).
- Stubbed exports may satisfy linkage but fail runtime expectations for software relying on full OpenMP semantics.

**Study notes**
- Use this file as the authoritative API inventory; cross-check each non-stub export against `main.c` for behavioral completeness.

