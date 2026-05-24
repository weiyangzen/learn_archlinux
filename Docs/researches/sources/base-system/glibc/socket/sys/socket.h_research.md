# Research: sources/base-system/glibc/socket/sys/socket.h

Source group: `group-002585-784b56f9c2c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/socket/sys/socket.h`

**Purpose**
- Public glibc socket API header: declares core BSD/POSIX socket functions, shared socket data types, and behavior-affecting feature-gated extensions.
- Bridges portable user-facing API (`socket`, `bind`, `connect`, `send*`, `recv*`, `accept`, `setsockopt`, etc.) to OS-specific constants/types from `bits/socket.h`.

**Important symbols / configuration**
- `SHUT_RD`, `SHUT_WR`, `SHUT_RDWR`: `shutdown()` mode constants.
- `__SOCKADDR_ARG` / `__CONST_SOCKADDR_ARG`:
  - Either plain `struct sockaddr*` types, or GNU transparent unions (when `__USE_GNU` + GCC support) accepting multiple sockaddr family structs without cast friction.
- GNU extension type: `struct mmsghdr` for batched message syscalls (`sendmmsg`, `recvmmsg`).
- Time64 redirect machinery via `__USE_TIME64_REDIRECTS`, `__REDIRECT`, and fallback aliasing (`sendmsg`→`__sendmsg64`, etc.).
- Feature test macro gates:
  - `__USE_GNU`: `accept4`, `sendmmsg`, `recvmmsg`, transparent-union behavior.
  - `__USE_XOPEN2K`: `sockatmark`.
  - `__USE_MISC`: legacy `osockaddr`, `isfdtype`.
  - `__USE_FORTIFY_LEVEL > 0`: includes `bits/socket2.h` fortified wrappers.

**Dependencies**
- `features.h` and glibc feature macro system.
- `bits/socket.h` for platform-specific constants and structs (`sockaddr`, `msghdr`, `linger`, `SO_*`, `AF_*`, etc.).
- `bits/types/struct_iovec.h`, `stddef.h`, optional `bits/types/struct_osockaddr.h`.
- Optional fortified helper header `bits/socket2.h`.

**Integration role**
- Central ABI contract for socket operations in user space; nearly all network/socket code including higher-level libs depends on this header.
- Encodes libc policy decisions (cancellation-point annotations, symbol redirection for 64-bit time compatibility, GNU extension exposure) while preserving source compatibility across standards/profiles.

**Risks / gotchas**
- API surface changes with feature macros can cause portability drift between builds.
- Transparent union behavior is compiler/extension-sensitive; C++/non-GNU paths differ.
- Time64 redirects can surprise symbol-level tooling or mixed-header/mixed-lib builds.
- Many functions are cancellation points (explicitly noted), important for threaded cancellation-safe design.
- Address-length handling (`socklen_t*`) remains a common source of truncation/incorrect-size bugs.

**Study notes**
- Read together with `bits/socket.h` to understand actual constant/type values on target arch/kernel ABI.
- Track which calls are `__THROW` vs cancellation points to reason about exception/cancellation semantics.
- For hardening research, follow fortify path in `bits/socket2.h` and compare wrapper diagnostics/runtime checks.

---

### `sources/base-system/glibc/socket/sys/un.h`

**Purpose**
- Declares AF_UNIX/AF_LOCAL socket address structure and related helper macro for Unix-domain sockets.

**Important symbols / configuration**
- `struct sockaddr_un`:
  - Uses `__SOCKADDR_COMMON (sun_)` from `bits/sockaddr.h`.
  - `sun_path[108]` fixed-size pathname buffer.
- `SUN_LEN(ptr)` (under `__USE_MISC`):
  - Computes effective sockaddr length as `offsetof(sockaddr_un, sun_path) + strlen(sun_path)`.

**Dependencies**
- `sys/cdefs.h` for declaration macros/attributes.
- `bits/sockaddr.h` for common sockaddr member macro.
- Under `__USE_MISC`: `stddef.h` (`offsetof`) and `string.h` (`strlen` prototype).

**Integration role**
- Standard Unix-domain addressing contract used with `bind`, `connect`, `sendto`, etc. declared in `sys/socket.h`.
- Provides canonical struct layout expected by kernel interfaces and libc wrappers.

**Risks / gotchas**
- `sun_path` length limit (108) can truncate/overflow if not validated.
- `SUN_LEN` uses `strlen`; invalid for non-NUL-terminated `sun_path` payloads and not appropriate for abstract namespace addresses that may include leading NUL bytes.
- Feature-gated macro availability (`__USE_MISC`) may affect portability of code relying on `SUN_LEN`.

**Study notes**
- Distinguish pathname-based Unix sockets vs abstract namespace semantics when computing length.
- When auditing code, verify explicit length calculation and bounds checks instead of assuming full `sizeof(sockaddr_un)` is always correct.

