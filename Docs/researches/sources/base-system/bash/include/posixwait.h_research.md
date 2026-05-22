# Research: sources/base-system/bash/include/posixwait.h

## Purpose
Abstracts process wait status representation/macros between POSIX `int` status and legacy `union wait` models.

## Important Symbols / Config
- Include guard: `_POSIXWAIT_H_`.
- Include strategy:
  - `<sys/wait.h>` if available.
  - Fallback to local `unionwait.h` for non-POSIX contexts.
- Type alias:
  - `WAIT` -> `int` (POSIX)
  - `WAIT` -> `union wait` (legacy)
- Status accessor: `WSTATUS(t)`.
- Ensures `WNOHANG`/`WUNTRACED` exist.
- Supplies fallback status macros (`WSTOPSIG`, `WTERMSIG`, `WEXITSTATUS`, `WIFSTOPPED`, `WIFEXITED`, `WIFSIGNALED`, `WIFCORED`).

## Dependencies
- `HAVE_SYS_WAIT_H`, `_POSIX_VERSION`, and optional `unionwait.h`.

## Integration Role
Core compatibility layer for job control and child reaping semantics in shell process management.

## Risks
- Legacy/non-POSIX paths are hard to exercise on modern systems.
- Bit-layout assumptions in fallback models can be platform-sensitive.

## Study Notes
- The header explicitly documents differing parameter conventions between POSIX and non-POSIX status macros.
