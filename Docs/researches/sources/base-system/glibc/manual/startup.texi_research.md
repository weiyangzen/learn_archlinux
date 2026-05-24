# Research: sources/base-system/glibc/manual/startup.texi

Source group: `group-002423-5d8d992fd4d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/manual/socket.texi`

- **Purpose:** Main GNU C Library manual chapter for socket IPC/networking, covering concepts, APIs, namespaces, connection/datagram workflows, databases (`hosts/services/protocols/networks`), and socket options.
- **Important symbols/config:** `PF_*`/`AF_*`, `SOCK_*`, `socklen_t`, `struct sockaddr{,_in,_in6,_un}`, `bind/connect/listen/accept/send/recv/sendto/recvfrom/shutdown/socketpair`, `getsockopt/setsockopt`, `MSG_*`, `SO_*`, byte-order funcs (`htons/htonl/...`), name/db APIs (`gethostby*`, `getservby*`, `getproto*`, `getnet*`), interface naming (`if_nametoindex`, etc.).
- **Dependencies:** Primarily `sys/socket.h`, plus `net/if.h`, `sys/un.h`, `netinet/in.h`, `arpa/inet.h`, `netdb.h`, and related ioctl/fcntl/select/signal behavior.
- **Integration role:** Foundational reference chapter linked broadly across the manual via `@ref`/`@xref`; embeds example snippets via `@include` (`mkfsock.c.texi`, `mkisock.c.texi`, `inetcli.c.texi`, etc.).
- **Risks/footguns:** Mix of modern and legacy guidance (classful IPv4, `gethostby*`, `inet_addr` obsolescence); many APIs documented as non-reentrant/`MT-Unsafe`; cancellation-point behavior noted on core calls; namespace/platform-specific behavior differences (notably Linux `shutdown` semantics).
- **Study notes:** Treat as API map + semantics catalog; prioritize modern replacements (`getaddrinfo`, `inet_pton/ntop`), strict address-length handling with `socklen_t`, and explicit byte-order discipline.

## FILE: `sources/base-system/glibc/manual/startup.texi`

- **Purpose:** Chapter on process/program basics at startup and termination: `main` arguments, environment model, aux vector, direct syscalls, and exit lifecycle.
- **Important symbols/config:** `main(argc, argv[, envp])`, `getopt`/`argp_parse` conventions, environment APIs (`getenv`, `secure_getenv`, `setenv`, `putenv`, `unsetenv`, `clearenv`, `environ`), `getauxval`/`AT_*`, `syscall(SYS_*)`, termination APIs (`exit`, `_exit`, `_Exit`, `abort`, `atexit`, `on_exit`, `EXIT_SUCCESS/FAILURE`).
- **Dependencies:** `stdlib.h`, `unistd.h`, `sys/auxv.h`, `sys/syscall.h`, `elf.h`; includes additional manual content via `@include getopt.texi` and `@include argp.texi`.
- **Integration role:** Core bridge chapter between runtime process model and many later subsystems (signals, exec, job control, locale, file/process APIs).
- **Risks/footguns:** Environment mutation APIs are explicitly not safe for multithreaded mutation; `putenv` lifetime aliasing hazards; `syscall` bypasses libc cancellation/wrapper semantics and forbids certain process/thread-affecting syscalls; exit status truncates to 8 bits.
- **Study notes:** Prefer high-level libc wrappers over raw `syscall`; in libraries prefer `secure_getenv`; use `atexit` for cleanup only when normal termination is sufficient.

## FILE: `sources/base-system/glibc/manual/stdbit.texi`

- **Purpose:** Documents C23 `<stdbit.h>` endianness macros and unsigned-bit manipulation function families.
- **Important symbols/config:** `__STDC_ENDIAN_{LITTLE,BIG,NATIVE}__`; families such as `stdc_leading_zeros_*`, `stdc_trailing_ones_*`, `stdc_first_*`, `stdc_count_*`, `stdc_has_single_bit_*`, `stdc_bit_width_*`, `stdc_bit_floor_*`, `stdc_bit_ceil_*`; plus type-generic forms without suffix.
- **Dependencies:** `stdbit.h`; optional compiler builtins (`__builtin_stdc_bit_*`) for extended unsigned types (notably newer GCC).
- **Integration role:** Arithmetic/bit-ops reference chapter introducing standardized C23 bit intrinsics for portable low-level code.
- **Risks/footguns:** Type-generic macro constraints (standard widths unless compiler extensions apply); sentinel semantics matter (`bit_ceil` returns `0` on overflow/unrepresentable result; several funcs return width/0 in edge cases).
- **Study notes:** Keep a quick edge-case table (`x==0`, all-ones input, overflow on ceil) when adopting these APIs to avoid logic bugs.

## FILE: `sources/base-system/glibc/manual/stdio-fp.c`

- **Purpose:** Small helper program to generate floating-point formatting output used as an example in `stdio.texi`.
- **Important symbols/config:** `print(double)` emits aligned columns with `%a`, `%f`, `%e`, `%g` using `printf("|%13.4a|%13.4f|%13.4e|%13.4g|")`; fixed test set in `main`.
- **Dependencies:** `stdio.h` only.
- **Integration role:** Documentation artifact generator, not a library/runtime feature implementation.
- **Risks/footguns:** Output depends on C `printf` formatting behavior (and locale-sensitive decimal rendering for some formats); `%a` requires C99+ support.
- **Study notes:** Useful as a compact regression probe for format-mode differences across float specifiers and magnitudes.

