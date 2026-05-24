# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/sys/cachectl.h

Source group: `group-003124-488df31e815d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sys/cachectl.h`
- **Purpose**: MIPS/Linux glibc header exposing cache-control entry points and importing kernel-defined cache operation bits.
- **Important symbols/configuration**:
  - Includes `<asm/cachectl.h>` for op constants (authoritative kernel ABI values).
  - Public prototypes (gated by `__USE_MISC`): `cachectl`, `cacheflush`.
  - Internal/always-declared forms: `__cachectl`, `_flush_cache`.
  - `__THROW` and `__BEGIN_DECLS`/`__END_DECLS` maintain C ABI/C++ compatibility.
- **Dependencies**: `<features.h>`, kernel UAPI header `<asm/cachectl.h>`.
- **Integration role**: Thin libc-to-kernel interface layer for low-level cache maintenance used by legacy/runtime/JIT-like code on MIPS.
- **Risks**:
  - ABI dependence on kernel op-bit definitions; mismatches break behavior.
  - API availability differs with feature macros (`__USE_MISC`), causing portability surprises.
  - Cache ops are architecture-specific and easy to misuse (wrong region/op semantics).
- **Study notes**:
  - Trace implementation files for `__cachectl`/`_flush_cache` to confirm syscall mapping and error conventions.
  - Verify which op flags are actually supported by contemporary kernels/toolchains.

### `sys/sysmips.h`
- **Purpose**: Declares `sysmips(2)` interface and a limited command set retained for compatibility.
- **Important symbols/configuration**:
  - Command macros: `SETNAME`, `FLUSH_CACHE`, `MIPS_FIXADE`, `MIPS_RDNVRAM`, `MIPS_ATOMIC_SET`.
  - `sysmips(const int __cmd, ...)` is variadic; argument contract depends on command.
  - File explicitly documents syscall as deprecated.
- **Dependencies**: `<features.h>` only.
- **Integration role**: Legacy syscall shim for old MIPS software; glibc keeps declaration to avoid source breakage.
- **Risks**:
  - Variadic API is type-unsafe; wrong per-command arguments can corrupt behavior.
  - Deprecated interface may be unavailable/restricted in newer environments.
  - Some commands are privileged or platform-specific (hostname/NVRAM/cache behavior).
- **Study notes**:
  - Cross-check kernel `sysmips` command handling to understand which commands remain functional.
  - Prefer modern replacements in new code; treat this as compatibility-only surface.

### `sys/ucontext.h`
- **Purpose**: Defines MIPS user context structures (`greg_t`, `fpregset_t`, `mcontext_t`, `ucontext_t`) for signal/context APIs.
- **Important symbols/configuration**:
  - `greg_t` fixed as 64-bit even on o32 (kernel-aligned assumption).
  - Register counts: `__NGREG`/`__NFPREG` (and `NGREG`/`NFPREG` under `__USE_MISC`).
  - `__ctx` macro renames fields based on feature visibility (`fld` vs `__fld`).
  - `_MIPS_SIM == _ABIO32` selects a different `mcontext_t` layout (legacy correction path noted in comments).
  - `ucontext_t` includes flags, link, stack, machine context, and signal mask.
- **Dependencies**: `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`, `<sgidefs.h>`.
- **Integration role**: Core ABI contract for `getcontext/setcontext/makecontext`-style flows and signal frame interpretation.
- **Risks**:
  - Layout is ABI-critical; any mismatch with kernel/signal trampoline breaks unwinding/restoration.
  - Dual o32/non-o32 definitions increase compatibility complexity.
  - Header itself warns interface is “messed up” and potentially subject to breaking fixes.
- **Study notes**:
  - Compare with kernel signal context structs to confirm field order/size alignment per ABI.
  - Validate consumers (libpthread, unwinders, debuggers) against both `__USE_MISC` naming modes.

### `sys/user.h`
- **Purpose**: MIPS `struct user` and register-offset definitions primarily for GDB/core-file tooling compatibility.
- **Important symbols/configuration**:
  - Inlines kernel-like `EF_*` register offsets instead of including kernel headers to avoid 32/64 kernel header variance.
  - Separate `EF_*` tables and `EF_SIZE` for `_ABIO32` vs non-o32.
  - Defines ABI-specific `struct user` with register storage and core metadata (`u_tsize`, `start_code`, `signal`, `u_comm`, etc.).
- **Dependencies**: `<sgidefs.h>`, `<stddef.h>`.
- **Integration role**: Stable-ish debugger-facing layout bridge so GDB can locate registers and interpret core dumps across MIPS ABIs.
- **Risks**:
  - Comment explicitly warns against non-GDB use; semantics are narrow and historical.
  - Hardcoded copied kernel definitions can drift from newer kernel realities.
  - Structure sizing/word-size assumptions are fragile across ABI/toolchain combinations.
- **Study notes**:
  - Treat as compatibility artifact, not general process-introspection API.
  - For correctness work, diff these offsets/layouts against current kernel and GDB expectations for each MIPS ABI.

