# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/ifunc-impl-list.c

Source group: `group-003167-1512319332d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/Makefile`
- **Purpose:** Registers RISC-V multiarch string routines for glibc’s `string` subdir build.
- **Important symbols/configuration:**
  - `sysdep_routines += ...` includes generic/vector/noalignment variants for `memcpy`, `memset`, `strcat`, `strcmp`, `strcpy`, `strlen`, `strncmp`.
  - `CFLAGS-memcpy_noalignment.c += -mno-strict-align` enables unaligned access codegen for that variant.
  - `CFLAGS-memset-generic.c` and `CFLAGS-memcpy-generic.c` add `$(no-stack-protector)` (comment says static init path).
- **Dependencies:** glibc build system variables (`subdir`, `sysdep_routines`, per-file `CFLAGS-*` hooks).
- **Integration role:** This file is the build-time manifest; if a variant is missing here, IFUNC selectors can’t resolve to it.
- **Risks:** Drift between this list and IFUNC dispatch files causes link or runtime resolution issues.
- **Study notes:** Keep this synchronized with `ifunc-impl-list.c` and each wrapper file’s `extern __*` declarations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/ifunc-impl-list.c`
- **Purpose:** Enumerates available IFUNC implementations for runtime/diagnostic selection tables on RISC-V.
- **Important symbols/configuration:**
  - `__libc_ifunc_impl_list(...)`
  - Hardware probe keys: `RISCV_HWPROBE_KEY_CPUPERF_0`, `RISCV_HWPROBE_KEY_IMA_EXT_0`.
  - Conditions: fast misaligned access (`RISCV_HWPROBE_MISALIGNED_FAST`) and vector extension (`RISCV_HWPROBE_IMA_V`).
  - `IFUNC_IMPL` / `IFUNC_IMPL_ADD` entries for all 7 functions.
- **Dependencies:** `<ifunc-impl-list.h>`, `<sys/hwprobe.h>`, kernel hwprobe support via `__riscv_hwprobe`.
- **Integration role:** Central capability-gated registry matching wrapper selectors (`memcpy.c`, etc.).
- **Risks:** Any missing or reordered variant relative to wrappers can produce inconsistent behavior across IFUNC paths.
- **Study notes:** `memcpy` has a 3-tier policy (vector > noalignment > generic); others here are 2-tier (vector > generic).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/memcpy.c`
- **Purpose:** IFUNC-dispatched `memcpy` wrapper selecting the best RISC-V implementation.
- **Important symbols/configuration:**
  - `select_memcpy_ifunc(uint64_t dl_hwcap, __riscv_hwprobe_t hwprobe_func)`
  - Candidate impls: `__memcpy_vector`, `__memcpy_noalignment`, `__memcpy_generic`.
  - Dispatch priority: RVV first, then fast unaligned support, else generic.
  - `riscv_libc_ifunc(__libc_memcpy, select_memcpy_ifunc);`
  - `strong_alias(__libc_memcpy, memcpy)` and shared hidden alias glue.
- **Dependencies:** `<ifunc-init.h>`, `<riscv-ifunc.h>`, `<sys/hwprobe.h>`, symbols provided by variant objects.
- **Integration role:** Runtime resolver that binds public `memcpy` to architecture-appropriate backend.
- **Risks:** Probe failures silently fall back to generic; good for safety, may hide perf regressions.
- **Study notes:** `dl_hwcap` is unused here; selection is entirely hwprobe-driven.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/memset.c`
- **Purpose:** IFUNC-dispatched `memset` wrapper for RISC-V.
- **Important symbols/configuration:**
  - `select_memset_ifunc(...)` chooses `__memset_vector` if RVV present, else `__memset_generic`.
  - `riscv_libc_ifunc`, `strong_alias`, shared hidden alias pattern mirrors `memcpy.c`.
- **Dependencies:** Same IFUNC/hwprobe headers; variant symbols from separate objects.
- **Integration role:** Public `memset` entrypoint resolver for libc build.
- **Risks:** Only RVV feature-gated; no intermediate optimization path like `memcpy_noalignment`.
- **Study notes:** File-level comment and structure indicate template pattern reused across string funcs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/strcat.c`
- **Purpose:** IFUNC wrapper for `strcat`.
- **Important symbols/configuration:** `select_strcat_ifunc` selects `__strcat_vector` on RVV, else `__strcat_generic`; standard aliasing/hidden symbol sequence.
- **Dependencies:** IFUNC infra + hwprobe + variant implementations.
- **Integration role:** Hooks `strcat` into the same multiarch dispatch system as memory funcs.
- **Risks:** Correctness/perf depends on vector implementation parity with generic semantics.
- **Study notes:** Uses identical selection pattern to `strcmp/strcpy/strlen/strncmp`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/strcmp.c`
- **Purpose:** IFUNC wrapper for `strcmp`.
- **Important symbols/configuration:** `select_strcmp_ifunc` with RVV check and fallback to `__strcmp_generic`; `riscv_libc_ifunc` + alias exports.
- **Dependencies:** Same shared IFUNC/hwprobe stack.
- **Integration role:** Runtime specialization of string compare path.
- **Risks:** Vector compare edge cases (ordering/sign behavior) must match generic exactly.
- **Study notes:** Wrapper has no extra heuristics beyond RVV availability.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/strcpy.c`
- **Purpose:** IFUNC wrapper for `strcpy`.
- **Important symbols/configuration:** `select_strcpy_ifunc` chooses vector/generic by RVV bit; standard alias and hidden symbol handling.
- **Dependencies:** IFUNC framework, hwprobe syscall wrapper, backend symbols.
- **Integration role:** Dispatches public `strcpy` to selected backend inside libc.
- **Risks:** Fallback behavior is safe; performance on non-RVV depends fully on generic quality.
- **Study notes:** Consistent boilerplate makes these files easy to diff-review for accidental divergence.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/strlen.c`
- **Purpose:** IFUNC wrapper for `strlen`.
- **Important symbols/configuration:** `select_strlen_ifunc` RVV gate; `__strlen_vector` vs `__strlen_generic`; shared alias plumbing.
- **Dependencies:** Same as sibling wrappers.
- **Integration role:** Hot-path length computation gets runtime-tuned implementation.
- **Risks:** Vector path must preserve termination scan semantics exactly (including boundary handling).
- **Study notes:** Another direct instance of the common 2-choice selector pattern.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/multiarch/strncmp.c`
- **Purpose:** IFUNC wrapper for `strncmp`.
- **Important symbols/configuration:** `select_strncmp_ifunc` uses RVV check, then generic fallback; standard `riscv_libc_ifunc` and alias exports.
- **Dependencies:** IFUNC/hwprobe infra and variant object symbols.
- **Integration role:** Final listed string routine in this multiarch set, completing coverage with shared dispatch strategy.
- **Risks:** Must match `strncmp` length-bounded comparison semantics exactly across vector/generic variants.
- **Study notes:** Together with `ifunc-impl-list.c` and `Makefile`, this forms a strict triplet: build registration, implementation availability listing, and resolver logic.

