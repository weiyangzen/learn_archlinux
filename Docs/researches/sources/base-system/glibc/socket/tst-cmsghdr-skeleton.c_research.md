# Research: sources/base-system/glibc/socket/tst-cmsghdr-skeleton.c

Source group: `group-002582-70fa25adac1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/socket/Makefile`
- **Purpose:** Build definition for the `socket` subdir in glibc, including exported headers, socket API routines, helper objects, and tests.
- **Key symbols/config:** `headers`, `routines`, `routines_no_fortify` (excludes `recv`/`recvfrom` from `_FORTIFY_SOURCE`), `tests`, `tests-internal`, `tests-time64`, `aux := sa_len`, per-file `CFLAGS-*` enabling exceptions/unwind tables on core I/O wrappers.
- **Dependencies:** Includes `../Makeconfig` and `../Rules`; relies on glibc build-system conventions for symbol generation and test harness wiring.
- **Integration role / risk:** Central registration point; if a routine/test is omitted here, it silently disappears from build coverage. Fortify and unwind flag choices are ABI/diagnostics-sensitive.

## `sources/base-system/glibc/socket/Versions`
- **Purpose:** Symbol version script for socket-related libc exports.
- **Key symbols/config:** Public sets across `GLIBC_2.0`, `GLIBC_2.2.4` (`sockatmark`), `GLIBC_2.10` (`accept4`), `GLIBC_2.17` (`recvmmsg`, `sendmmsg`), plus `GLIBC_PRIVATE` (`__sendmmsg`, `__recv`, `__socket`).
- **Dependencies:** Linked by libc map/versioning machinery.
- **Integration role / risk:** Preserves ABI compatibility. Wrong version placement breaks old binaries or internal call paths.

## `sources/base-system/glibc/socket/accept.c`
- **Purpose:** Stub fallback for `accept`.
- **Key symbols/config:** `accept(...)` sets `errno=ENOSYS`, returns `-1`; `libc_hidden_def (accept)`; `stub_warning (accept)`.
- **Dependencies:** `<sys/socket.h>`, errno macros.
- **Integration role / risk:** Used when no sysdeps override exists. Risk is runtime ENOSYS on unsupported targets.

## `sources/base-system/glibc/socket/accept4.c`
- **Purpose:** Stub fallback for `accept4`.
- **Key symbols/config:** `__libc_accept4(...)` ENOSYS stub; `weak_alias (__libc_accept4, accept4)`; `stub_warning`.
- **Dependencies:** socket types/flags.
- **Integration role / risk:** Alias layering supports internal/public naming; unsupported targets return ENOSYS.

## `sources/base-system/glibc/socket/bind.c`
- **Purpose:** Stub fallback for `bind`.
- **Key symbols/config:** Internal `__bind` ENOSYS stub, weak-alias to `bind`.
- **Dependencies:** socket ABI.
- **Integration role / risk:** Requires sysdeps implementation for usable networking.

## `sources/base-system/glibc/socket/connect.c`
- **Purpose:** Stub fallback for `connect`.
- **Key symbols/config:** `__connect` ENOSYS stub; weak alias to `connect`; `libc_hidden_def (__connect)`.
- **Dependencies:** socket ABI.
- **Integration role / risk:** Hidden definition enables internal direct calls; behavior is nonfunctional without override.

## `sources/base-system/glibc/socket/getpeername.c`
- **Purpose:** Stub fallback for `getpeername`.
- **Key symbols/config:** Direct `getpeername` ENOSYS stub + `stub_warning`.
- **Dependencies:** socket headers.
- **Integration role / risk:** No internal alias layer here; unsupported targets fail at runtime.

## `sources/base-system/glibc/socket/getsockname.c`
- **Purpose:** Stub fallback for `getsockname`.
- **Key symbols/config:** `__getsockname` ENOSYS stub; weak alias to public `getsockname`.
- **Dependencies:** socket ABI.
- **Integration role / risk:** Internal/public split similar to other wrappers.

## `sources/base-system/glibc/socket/getsockopt.c`
- **Purpose:** Stub fallback for `getsockopt`.
- **Key symbols/config:** Public `getsockopt` ENOSYS stub.
- **Dependencies:** socket option types.
- **Integration role / risk:** If not overridden, all option reads fail.

## `sources/base-system/glibc/socket/isfdtype.c`
- **Purpose:** Stub fallback for descriptor-type probe API.
- **Key symbols/config:** `isfdtype (fildes, fdtype)` ENOSYS stub.
- **Dependencies:** `<sys/stat.h>` and errno.
- **Integration role / risk:** Consumers expecting BSD-style behavior must handle ENOSYS on unsupported ports.

## `sources/base-system/glibc/socket/listen.c`
- **Purpose:** Stub fallback for `listen`.
- **Key symbols/config:** `__listen` ENOSYS stub + weak alias `listen`.
- **Dependencies:** socket headers.
- **Integration role / risk:** Nonfunctional without sysdeps override.

## `sources/base-system/glibc/socket/opensock.c`
- **Purpose:** Real helper (not a stub) to open “some usable socket” for ioctl-style kernel interaction.
- **Key symbols/config:** `__opensock` tries `__socket` with `AF_UNIX`, then `AF_INET`, then `AF_INET6`; uses `SOCK_DGRAM|SOCK_CLOEXEC`; sets `ENOENT` if all fail.
- **Dependencies:** Internal `__socket`.
- **Integration role / risk:** Fallback ordering and CLOEXEC default are intentional. Returns last fd (negative) after errno rewrite to `ENOENT`, which can mask underlying specific errors.

## `sources/base-system/glibc/socket/recv.c`
- **Purpose:** Stub fallback for `recv`.
- **Key symbols/config:** `__recv` ENOSYS; hidden def + weak alias `recv`.
- **Dependencies:** socket/ssize_t ABI.
- **Integration role / risk:** Private symbol export in `Versions` matches this internal name.

## `sources/base-system/glibc/socket/recvfrom.c`
- **Purpose:** Stub fallback for `recvfrom`.
- **Key symbols/config:** `__recvfrom` ENOSYS + weak alias.
- **Dependencies:** sockaddr argument unions.
- **Integration role / risk:** Base fallback only.

## `sources/base-system/glibc/socket/recvmmsg.c`
- **Purpose:** Stub fallback for batched receive API.
- **Key symbols/config:** `recvmmsg(...)` ENOSYS stub.
- **Dependencies:** `struct mmsghdr`, optional timeout argument.
- **Integration role / risk:** Newer API gated by sysdeps availability; versioned as GLIBC_2.17.

## `sources/base-system/glibc/socket/recvmsg.c`
- **Purpose:** Stub fallback for `recvmsg`.
- **Key symbols/config:** `__recvmsg` ENOSYS; weak alias `recvmsg`.
- **Dependencies:** `struct msghdr`.
- **Integration role / risk:** Ancillary-data paths depend on real backend elsewhere.

## `sources/base-system/glibc/socket/sa_len.c`
- **Purpose:** Helper backing `SA_LEN` when `_HAVE_SA_LEN` is absent.
- **Key symbols/config:** `__libc_sa_len(sa_family_t)` switch mapping AF_* families to `sizeof(struct sockaddr_*)`; optional includes controlled by `HAVE_*` macros; hidden def.
- **Dependencies:** Base `netinet/in.h`, `sys/un.h`, optional protocol family headers.
- **Integration role / risk:** Compile-time feature macros determine coverage. Unknown family returns `0`; callers must treat as invalid/unsupported.

## `sources/base-system/glibc/socket/send.c`
- **Purpose:** Stub fallback for `send`.
- **Key symbols/config:** `__send` ENOSYS; hidden def + weak alias.
- **Dependencies:** socket ABI.
- **Integration role / risk:** Internal users may call `__send` directly per version map.

## `sources/base-system/glibc/socket/sendmmsg.c`
- **Purpose:** Stub fallback for batched send.
- **Key symbols/config:** `__sendmmsg` ENOSYS; hidden def + weak alias `sendmmsg`.
- **Dependencies:** `struct mmsghdr`.
- **Integration role / risk:** Internal/private symbol exists even when behavior is stubbed.

## `sources/base-system/glibc/socket/sendmsg.c`
- **Purpose:** Stub fallback for `sendmsg`.
- **Key symbols/config:** `__sendmsg` ENOSYS + weak alias.
- **Dependencies:** `struct msghdr`.
- **Integration role / risk:** SCM_RIGHTS and control-message functionality depends on sysdeps override.

## `sources/base-system/glibc/socket/sendto.c`
- **Purpose:** Stub fallback for `sendto`.
- **Key symbols/config:** `__sendto` ENOSYS + weak alias.
- **Dependencies:** sockaddr union types.
- **Integration role / risk:** Datagram send path unavailable without platform implementation.

## `sources/base-system/glibc/socket/setsockopt.c`
- **Purpose:** Stub fallback for `setsockopt`.
- **Key symbols/config:** `__setsockopt` ENOSYS + weak alias.
- **Dependencies:** socket option ABI.
- **Integration role / risk:** Option-setting tests require non-stub backend.

## `sources/base-system/glibc/socket/shutdown.c`
- **Purpose:** Stub fallback for `shutdown`.
- **Key symbols/config:** Public `shutdown(fd, how)` ENOSYS stub.
- **Dependencies:** socket constants (`SHUT_RD/WR/RDWR`) from headers.
- **Integration role / risk:** Real shutdown semantics verified by tests only where overridden.

## `sources/base-system/glibc/socket/sockaddr_un_set.c`
- **Purpose:** Real utility to safely initialize `sockaddr_un.sun_path`.
- **Key symbols/config:** `__sockaddr_un_set(struct sockaddr_un*, const char*)`; rejects names with `strlen >= sizeof(sun_path)` and sets `EINVAL`; assigns `AF_UNIX`; copies NUL terminator.
- **Dependencies:** `<string.h>`, `<sys/un.h>`.
- **Integration role / risk:** Enforces user-space limit stricter than kernel “exact size without NUL” edge case; avoids unterminated paths.

## `sources/base-system/glibc/socket/sockatmark.c`
- **Purpose:** Stub fallback for `sockatmark`.
- **Key symbols/config:** Returns ENOSYS.
- **Dependencies:** socket headers.
- **Integration role / risk:** OOB mark detection unavailable without sysdeps support.

## `sources/base-system/glibc/socket/socket.c`
- **Purpose:** Stub fallback for socket creation.
- **Key symbols/config:** `__socket(domain,type,protocol)` ENOSYS; hidden def + weak alias `socket`.
- **Dependencies:** core socket constants.
- **Integration role / risk:** Fundamental; if this stub is linked at runtime, networking is effectively disabled.

## `sources/base-system/glibc/socket/socketpair.c`
- **Purpose:** Stub fallback for `socketpair`.
- **Key symbols/config:** Public `socketpair` ENOSYS stub.
- **Dependencies:** socket headers.
- **Integration role / risk:** IPC over UNIX-domain pairs unavailable on unsupported targets.

## `sources/base-system/glibc/socket/tst-accept4.c`
- **Purpose:** Functional test for `accept4` flag propagation (`SOCK_NONBLOCK`, `SOCK_CLOEXEC`).
- **Key symbols/config:** Helpers `is_nonblocking`, `is_cloexec`, `client_connect`; loops over four flag combinations; verifies returned peer address matches client ephemeral address.
- **Dependencies:** glibc support wrappers (`xsocket`, `xaccept4`, `xbind`, etc.), loopback IPv4.
- **Integration role / risk:** Validates kernel/glibc interaction for accepted-socket flags. Requires working networking backend; not meaningful on stub-only ports.

## `sources/base-system/glibc/socket/tst-cmsg_cloexec.c`
- **Purpose:** Smoke test for `MSG_CMSG_CLOEXEC` behavior in `recvmsg` with SCM_RIGHTS.
- **Key symbols/config:** `send_fd`, `recv_fd`; checks received FD `FD_CLOEXEC` bit with/without `MSG_CMSG_CLOEXEC`.
- **Dependencies:** UNIX datagram `socketpair`, ancillary data macros, `fcntl`.
- **Integration role / risk:** Ensures descriptor-passing security semantics. Sensitive to ancillary parsing correctness.

## `sources/base-system/glibc/socket/tst-cmsghdr-skeleton.c`
- **Purpose:** Shared test skeleton for `CMSG_NXTHDR` implementations.
- **Key symbols/config:** Macro-generated function name (`RUN_TEST_FUNCNAME`); stress cases for buffer-boundary and overflow handling via `cmsg_len`.
- **Dependencies:** Caller must define `CMSG_NXTHDR_IMPL`, `PAYLOAD`, and test macros.
- **Integration role / risk:** Exercises subtle pointer arithmetic/overflow conditions; catches UB-prone control-message traversal bugs.

## `sources/base-system/glibc/socket/tst-cmsghdr.c`
- **Purpose:** Harness that runs `tst-cmsghdr-skeleton.c` against both macro/inline path and out-of-line libc symbol `__cmsg_nxthdr`.
- **Key symbols/config:** Includes skeleton twice with different `CMSG_NXTHDR_IMPL`; loads libc via `xdlopen(LIBC_SO)` and resolves `xdlsym("__cmsg_nxthdr")`.
- **Dependencies:** dynamic loader test utilities.
- **Integration role / risk:** Prevents divergence between header-inline behavior and fallback shared-library implementation.

## `sources/base-system/glibc/socket/tst-connect.c`
- **Purpose:** Regression/behavior test for `connect`, especially second-connect error path.
- **Key symbols/config:** `open_socket_inet_tcp`, `start_server` (fork+accept), checks second `connect` on same socket returns `EISCONN`; validates `getpeername` data.
- **Dependencies:** IPv4 loopback, support wrappers, fork/wait.
- **Integration role / risk:** Covers connected-state semantics; flaky if environment forbids loopback/fork.

## `sources/base-system/glibc/socket/tst-shutdown.c`
- **Purpose:** Functional test matrix for `shutdown` semantics (`SHUT_RD`, `SHUT_WR`, `SHUT_RDWR`, and `ENOTSOCK`).
- **Key symbols/config:** `establish_connection` via `socketpair`; per-mode tests validate send/recv behavior and expected `EPIPE`/EOF transitions.
- **Dependencies:** UNIX stream sockets, x* support wrappers, `/dev/null` for ENOTSOCK.
- **Integration role / risk:** Good coverage of half-close semantics; relies on signal-safe send usage (`MSG_NOSIGNAL`) to avoid SIGPIPE aborts.

## `sources/base-system/glibc/socket/tst-sockaddr_un_set.c`
- **Purpose:** Unit test for `__sockaddr_un_set` boundary behavior.
- **Key symbols/config:** Directly includes implementation source (`sockaddr_un_set.c`) because symbol is not exported; tests empty path, normal path, max valid path (108 incl NUL), and overflow path (109 -> `EINVAL`).
- **Dependencies:** support check framework.
- **Integration role / risk:** Confirms ABI-size assumptions for `sun_path`; compile-time inclusion avoids linkage/export dependency.

## `sources/base-system/glibc/socket/tst-sockopt-time64.c`
- **Purpose:** Time64 variant build of sockopt smoke test.
- **Key symbols/config:** Simple include of `tst-sockopt.c`.
- **Dependencies:** build system’s `tests-time64` configuration.
- **Integration role / risk:** Ensures same logic is validated under time64 build modes without code duplication.

## `sources/base-system/glibc/socket/tst-sockopt.c`
- **Purpose:** Smoke test for `getsockopt`/`setsockopt` on `SO_LINGER`.
- **Key symbols/config:** Opens TCP socket, verifies default linger, sets linger `{1,30}`, re-reads and asserts persistence.
- **Dependencies:** AF_INET/TCP availability, support wrappers.
- **Integration role / risk:** Basic correctness check for option read/write plumbing; limited scope (single option).  

**Cross-file study note:** Most core socket APIs here are generic ENOSYS stubs; real behavior is expected from platform-specific `sysdeps` replacements. Tests in this directory validate final integrated implementations, not these stubs directly.

