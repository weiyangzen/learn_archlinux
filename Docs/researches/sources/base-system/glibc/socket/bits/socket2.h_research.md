# Research: sources/base-system/glibc/socket/bits/socket2.h

Source group: `group-002583-707055f3bdc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/socket/bits/socket2.h`

**Purpose**  
Provides `_FORTIFY_SOURCE`-style checked wrappers for socket receive APIs (`recv`, `recvfrom`) so compile-time object-size knowledge can prevent or warn about buffer overrun-prone calls.

**Important symbols / configuration**
- Include guard contract: errors if included directly; must come via `<sys/socket.h>` (`_SYS_SOCKET_H` check).
- Internal checked entry points: `__recv_chk`, `__recvfrom_chk`.
- Aliases to real libc symbols: `__recv_alias`, `__recvfrom_alias` via `__REDIRECT`.
- Warning variants: `__recv_chk_warn`, `__recvfrom_chk_warn` with `__warnattr(...)`.
- Fortify wrappers: overloadable `recv(...)` and `recvfrom(...)` marked `__fortify_function`.
- Size reasoning helpers/macros:
  - `__glibc_objsize0(__buf)` to compute known destination size.
  - `__glibc_safe_or_unknown_len(...)` fast path to alias.
  - `__glibc_unsafe_len(...)` warn path (only when `!__fortify_use_clang`).
- Clang-specific diagnostics: `__fortify_clang_overload_arg0`, `__fortify_clang_warning_only_if_bos0_lt(...)`.

**Dependencies**
- Relies on glibc fortify macro infrastructure (`__fortify_function`, object-size helpers, clang/gcc conditionals).
- Depends on socket ABI types/macros from `<sys/socket.h>` and related headers (`ssize_t`, `socklen_t`, `__SOCKADDR_ARG`).
- Depends on linker-visible libc internals for `__*_chk` and symbol redirection behavior.

**Integration role**
- Sits in glibc “bits” layer as an inline policy shim between user code and underlying `recv`/`recvfrom`.
- Preserves API/ABI surface while injecting safety checks without source changes in callers.
- Chooses among:
  - direct call (safe/unknown),
  - warning thunk (known unsafe, GCC-style path),
  - checked runtime thunk (`__*_chk`) for enforcement.

**Risks / edge cases**
- Diagnostics differ by compiler path (`__fortify_use_clang` toggles warn-thunk behavior), so warning consistency can vary across toolchains.
- “Unknown size” buffers may bypass strong compile-time diagnostics (still routed as safe/unknown).
- Any mismatch/bug in object-size inference macros can cause false negatives or noisy false positives.
- Internal symbol/redirection complexity can complicate debugging and symbol tracing.

**Study notes**
- Compare this file with other glibc `bits/*2.h` fortify wrappers to see common pattern.
- Track how `__recv_chk` / `__recvfrom_chk` are implemented in libc sources for runtime failure semantics.
- Verify compiler-specific behavior by building small test cases under GCC vs Clang with different `_FORTIFY_SOURCE` levels.

