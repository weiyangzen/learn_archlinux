# Research: sources/base-system/glibc/stdlib/sys/random.h

Source group: `group-002605-abdd9b496f10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/stdlib/sys/errno.h`

### Purpose
Thin wrapper header in glibc’s `sys/` namespace that simply includes the canonical [`errno.h`] interface.

### Important Symbols / Configuration
- Defines no symbols itself.
- Behavior is entirely inherited from `<errno.h>`.

### Dependencies
- Direct dependency: `<errno.h>`.

### Integration Role
- Provides compatibility for code including `<sys/errno.h>` instead of `<errno.h>`.
- Helps preserve historical include paths without duplicating definitions.

### Risks
- Minimal local risk (no logic/macros here).
- Potential confusion for readers expecting definitions in this file; real declarations/macros live in `<errno.h>`.

### Study Notes
- Treat as an alias/forwarding header.
- Any errno semantics, thread-local behavior, or macro values must be studied in the main glibc errno headers/sources, not here.

---

## `sources/base-system/glibc/stdlib/sys/random.h`

### Purpose
Declares user-facing interfaces for obtaining random bytes in glibc:
- `getrandom(...)`
- `getentropy(...)`
and defines corresponding `getrandom` flags.

### Important Symbols / Configuration
- Include guard: `_SYS_RANDOM_H`.
- Feature includes:
  - `<features.h>` (glibc attributes/macros like `__BEGIN_DECLS`, `__wur`, `__attr_access`)
  - `<sys/types.h>` (`size_t`, `ssize_t`)
- Flags:
  - `GRND_NONBLOCK` = `0x01`
  - `GRND_RANDOM` = `0x02`
  - `GRND_INSECURE` = `0x04`
- APIs:
  - `ssize_t getrandom(void *buffer, size_t length, unsigned int flags)`
    - Returns bytes written or `-1` on error.
  - `int getentropy(void *buffer, size_t length)`
    - Returns `0` on success or `-1` on error.
- Attributes:
  - `__wur` (warn if return value ignored)
  - `__attr_access((__write_only__, 1, 2))` (buffer write contract for diagnostics)

### Dependencies
- C linkage control macros via glibc internal headers.
- OS/kernel entropy interface is implied by API intent (actual implementation elsewhere).

### Integration Role
- Public contract layer for entropy acquisition in libc.
- Establishes ABI-visible constants and prototypes used by applications and higher-level libraries.
- `getentropy` offers a simpler success/failure wrapper-style API compared to byte-counting `getrandom`.

### Risks
- Callers must handle partial fills from `getrandom` (return value may be `< length`).
- `GRND_NONBLOCK` may fail if entropy is not ready; code must handle retry/fallback paths.
- `GRND_INSECURE` explicitly signals weaker guarantees; misuse could reduce security posture.
- Ignoring return values is dangerous despite `__wur` warning intent.

### Study Notes
- This file is declaration-focused; implementation, errno mapping, blocking behavior, and length limits should be traced in corresponding glibc source and kernel interaction layers.
- Verify consumer code distinguishes:
  - byte-count semantics (`getrandom`)
  - strict success/failure semantics (`getentropy`).

