# sandbox_syscalls.h Research

## Purpose
Declares internal syscall-filter sandbox API.

## Important Symbols / Config
- `_alpm_sandbox_syscalls_filter(alpm_handle_t *handle)` returns `bool`.

## Dependencies
- Relies on ALPM handle type from shared headers.

## Integration Role
Imported by `sandbox.c` and invoked during child sandbox setup when syscall restriction is requested/enabled.

## Risks
- Caller must interpret false as hard failure and abort secure path accordingly.

## Study Notes
Header keeps the seccomp dependency hidden from most libalpm code.
