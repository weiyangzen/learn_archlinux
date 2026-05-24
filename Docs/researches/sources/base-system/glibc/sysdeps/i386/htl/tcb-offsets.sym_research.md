# Research: sources/base-system/glibc/sysdeps/i386/htl/tcb-offsets.sym

Source group: `group-002713-14a599aacb88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/i386/htl/Implies`
- **Purpose:** Declares sysdeps layering: this i386/htl variant implies `x86/htl`.
- **Important symbols/config:** Single line `x86/htl` controls inherited implementation search order in glibc’s sysdeps mechanism.
- **Dependencies:** Relies on glibc sysdeps resolution logic and the presence of `sysdeps/x86/htl`.
- **Integration role:** Ensures i386 HTL reuses common x86 HTL code, with i386-specific overrides only where needed.
- **Risks:** Wrong or missing implication can silently select incorrect fallback code paths for thread/TLS internals.
- **Study notes:** Treat this as architecture inheritance metadata, not runtime code.

### `sources/base-system/glibc/sysdeps/i386/htl/Makefile`
- **Purpose:** Adds generated constants header input for this sysdeps slice during `csu` build.
- **Important symbols/config:**  
  - `ifeq ($(subdir),csu)` guard  
  - `gen-as-const-headers += tcb-offsets.sym`
- **Dependencies:** Build system support for `gen-as-const-headers` and symbol extraction from `.sym` files.
- **Integration role:** Hooks `tcb-offsets.sym` into startup/low-level constant generation so assembly/C agree on TCB layout offsets.
- **Risks:** If this hook is skipped (wrong subdir/build path), ABI-critical offsets may not be generated, causing subtle runtime breakage.
- **Study notes:** This is a build-plumbing file; key value is when/where `tcb-offsets.sym` is activated.

### `sources/base-system/glibc/sysdeps/i386/htl/machine-sp.h`
- **Purpose:** Provides i386-specific primitive to read current stack pointer.
- **Important symbols/config:**  
  - `__thread_stack_pointer()` macro  
  - Uses GCC extension statement-expression and fixed register binding: `asm("esp")`.
- **Dependencies:** `uintptr_t` type availability; compiler support for GNU C extensions and register asm naming.
- **Integration role:** Used by low-level thread/runtime code needing direct stack-pointer access without function-call overhead.
- **Risks:** Architecture/compiler-specific behavior; non-GNU compilers or changed ABI assumptions around `esp` can break this.
- **Study notes:** This is intentionally minimal and non-portable; portability is handled by per-arch sysdeps replacement.

### `sources/base-system/glibc/sysdeps/i386/htl/tcb-offsets.sym`
- **Purpose:** Defines exported offset constants into `tcbhead_t` for generated assembler-visible headers.
- **Important symbols/config:**  
  - `MULTIPLE_THREADS_OFFSET` → `tcbhead_t.multiple_threads`  
  - `SYSINFO_OFFSET` → `tcbhead_t.sysinfo`  
  - `POINTER_GUARD` → `tcbhead_t.pointer_guard`  
  - `SIGSTATE_OFFSET` → `tcbhead_t._hurd_sigstate`
- **Dependencies:** Headers: `<sysdep.h>`, `<tls.h>`, `<kernel-features.h>`; structure definition of `tcbhead_t`; `offsetof`.
- **Integration role:** Central ABI contract between C struct layout and assembly/runtime fast paths for threads, syscall helper info, hardening guard, and Hurd signal state.
- **Risks:** Any field reorder/type/layout change in `tcbhead_t` without synchronized rebuild/regression coverage can cause hard-to-debug corruption/crashes.
- **Study notes:** High-sensitivity file for ABI/layout correctness; verify generated constants whenever TLS/TCB internals change.

