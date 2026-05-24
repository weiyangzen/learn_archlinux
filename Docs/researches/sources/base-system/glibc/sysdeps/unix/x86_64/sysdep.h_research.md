# Research: sources/base-system/glibc/sysdeps/unix/x86_64/sysdep.h

Source group: `group-003212-78f9ac0877b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/x86_64/sysdep.S`

**Purpose**
- Implements `__syscall_error` for x86_64: maps a failed raw syscall result into libc semantics by storing thread-local `errno` and returning `-1`.

**Important symbols / configuration**
- Global symbols: `errno`, `syscall_error`; function body labeled `__syscall_error`.
- Conditional translation:
  - If `EWOULDBLOCK_sys` exists and differs from `EAGAIN`, converts that kernel error code to `EAGAIN`.
- TLS `errno` write paths:
  - `#ifdef PIC`: loads `errno@GOTTPOFF` then stores via `%fs:...`.
  - `#else`: direct `%fs:errno@TPOFF` store.
- Final return normalization: `or $-1, %RAX_LP` ensures return register is `-1`, then `ret`.

**Dependencies**
- `sysdep.h` for ABI/macros (`RAX_LP`, `C_SYMBOL_NAME`, `END`).
- `errno.h` for error constants.
- `tls.h` for TLS model usage.
- `dl-sysdep.h` only when building in `rtld` context (`IS_IN(rtld)`), for loader-specific errno handling configuration.

**Integration role**
- Sits on the syscall wrapper error path used by assembly syscall stubs on x86_64.
- Bridges kernel errno conventions and glibc user-visible behavior (`errno` in TLS + `-1` return).

**Risks / edge cases**
- Correctness depends on TLS relocation model (`GOTTPOFF` vs `TPOFF`) and `%fs` base setup.
- Any mismatch in errno translation constants (`EWOULDBLOCK_sys`) could cause subtle behavior drift.
- Highly ABI-sensitive assembly; small register/relocation mistakes would break all syscall error handling.

**Study notes**
- Compare with neighboring architecture implementations to confirm shared contract (`set errno`, return `-1`).
- Trace where wrappers branch/call into `__syscall_error` to understand full syscall fast/error path.

---

## `sources/base-system/glibc/sysdeps/unix/x86_64/sysdep.h`

**Purpose**
- Provides x86_64 assembler-side syscall helper macros/register aliases used by low-level glibc syscall stubs.

**Important symbols / configuration**
- Includes generic Unix and x86_64 sysdep layers:
  - `sysdeps/unix/sysdep.h`
  - `sysdeps/x86_64/sysdep.h`
- Under `__ASSEMBLER__`:
  - `DO_CALL(syscall_name, args)`: loads syscall number with `lea SYS_ify(syscall_name), %rax` then executes `syscall`.
  - Register aliases:
    - `r0` → `%rax` (primary return value).
    - `r1` → `%rbx` (secondary return value).
  - `MOVE(x,y)` → `movq x, y`.

**Dependencies**
- Relies on included sysdep headers for `SYS_ify` and broader calling/ABI macros.

**Integration role**
- Central macro layer used by x86_64 assembly syscall wrappers; can be included and `DO_CALL` redefined by other `sysdep.h` variants as needed.

**Risks / edge cases**
- Macro-level ABI assumptions are critical; changing register choices or call sequence impacts all assembly wrappers.
- `DO_CALL` ignores `args` directly here, implying argument setup is handled elsewhere; misuse by callers could be easy if conventions are unclear.

**Study notes**
- Read call-site macros in `sysdeps/unix/sysdep.h` and `sysdeps/x86_64/sysdep.h` to see complete argument marshalling and error-branch logic.
- Verify how `r1`/`MOVE` are used in multi-value or special syscall wrapper patterns.

