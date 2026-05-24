# Research: sources/base-system/glibc/manual/examples/timespec_subtract.c

Source group: `group-002429-d890bb5f500b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/examples/README`
- **Purpose:** Declares that this directory contains source code used in the glibc reference manual.
- **Important symbols/configuration:** None; this is licensing/context metadata.
- **Dependencies:** None.
- **Integration role:** Sets legal expectations for reusing example files outside the manual text.
- **Risks:** License mismatch mistakes if consumers assume GFDL terms apply to code (the file states GPLv2+ for code).
- **Study notes:** Treat these examples as documentation artifacts first, production code second.

## `sources/base-system/glibc/manual/examples/add.c`
- **Purpose:** Demonstrates variadic function handling with `va_list`.
- **Important symbols/configuration:** `add_em_up(int count, ...)`, `va_start`, `va_arg`, `va_end`.
- **Dependencies:** `<stdarg.h>`, `<stdio.h>`.
- **Integration role:** Canonical small example for manual section on variadic APIs.
- **Risks:** No type safety across variadic args; caller/callee type/count mismatch is UB.
- **Study notes:** Good baseline for understanding ABI-level varargs mechanics.

## `sources/base-system/glibc/manual/examples/argp-ex1.c`
- **Purpose:** Minimal `argp` usage example.
- **Important symbols/configuration:** `argp_parse(0, argc, argv, 0, 0, 0)`.
- **Dependencies:** `<argp.h>`, `<stdlib.h>`.
- **Integration role:** Shows smallest valid call path into GNU `argp`.
- **Risks:** No custom parser/options; mostly useful for framework shape, not behavior.
- **Study notes:** Compare with ex2/ex3 to see how `struct argp` fields add functionality.

## `sources/base-system/glibc/manual/examples/argp-ex2.c`
- **Purpose:** Slightly richer `argp` setup with program metadata/help/version.
- **Important symbols/configuration:** `argp_program_version`, `argp_program_bug_address`, `doc`, `static struct argp argp = {0,0,0,doc}`.
- **Dependencies:** `<argp.h>`, `<stdlib.h>`.
- **Integration role:** Demonstrates GNU CLI conventions without defining options.
- **Risks:** Still no parsing callback; only framework-level behavior.
- **Study notes:** Shows that global metadata variables are consumed implicitly by `argp`.

## `sources/base-system/glibc/manual/examples/argp-ex3.c`
- **Purpose:** Full `argp` option + positional argument parsing example.
- **Important symbols/configuration:** `options[]`, `struct arguments`, `parse_opt`, `ARGP_KEY_ARG`, `ARGP_KEY_END`, `argp_usage`.
- **Dependencies:** `<argp.h>`, `<stdlib.h>` (also uses `printf`).
- **Integration role:** Teaches `argp_parse` with user state via `state->input`.
- **Risks:** `-q` and `-v` can both be set; conflict policy not resolved.
- **Study notes:** Good reference for validating required positional args and aliases (`silent` as alias for `quiet`).

## `sources/base-system/glibc/manual/examples/argp-ex4.c`
- **Purpose:** Advanced `argp` example with grouped help, optional args, custom key, and argument stealing.
- **Important symbols/configuration:** `OPT_ABORT`, `OPTION_ARG_OPTIONAL`, help header entries in `options[]`, `ARGP_KEY_NO_ARGS`, `state->next = state->argc`.
- **Dependencies:** `<argp.h>`, `<error.h>`, `<stdlib.h>`.
- **Integration role:** Demonstrates nontrivial CLI UX patterns in GNU style.
- **Risks:** `atoi` on `--repeat` has no validation; negative/invalid input passes through.
- **Study notes:** `state->next` manipulation is key for “consume remainder as free-form list” behavior.

## `sources/base-system/glibc/manual/examples/atexit.c`
- **Purpose:** Shows cleanup callback registration on normal process exit.
- **Important symbols/configuration:** `atexit(bye)`, `exit(EXIT_SUCCESS)`.
- **Dependencies:** `<stdlib.h>`, `<stdio.h>`.
- **Integration role:** Minimal lifecycle-hook example for termination handling.
- **Risks:** `atexit` handlers are not run on abnormal termination (`_exit`, signals, crash).
- **Study notes:** Good for teaching deterministic cleanup ordering on normal exit paths.

## `sources/base-system/glibc/manual/examples/db.c`
- **Purpose:** Reads and prints passwd/group database info for current UID.
- **Important symbols/configuration:** `getuid`, `getpwuid`, `getgrgid`, `struct passwd`, `struct group`.
- **Dependencies:** `<pwd.h>`, `<grp.h>`, `<unistd.h>`, `<sys/types.h>`, stdlib/stdio.
- **Integration role:** Demonstrates NSS-backed account/group lookup APIs.
- **Risks:** Uses non-reentrant APIs (`getpwuid`, `getgrgid`); not thread-safe.
- **Study notes:** Observe `gr_mem` iteration and basic failure handling for missing entries.

## `sources/base-system/glibc/manual/examples/dir.c`
- **Purpose:** Basic directory listing using iterative `readdir`.
- **Important symbols/configuration:** `opendir`, `readdir`, `closedir`, `DIR`, `struct dirent`.
- **Dependencies:** `<dirent.h>`, `<sys/types.h>`, `<stdio.h>`.
- **Integration role:** Intro example for directory stream APIs.
- **Risks:** Uses assignment in loop condition (`while (ep = readdir(dp))`), which is idiomatic but easy to misread.
- **Study notes:** Distinguish EOF vs error via `errno` if needed (not shown here).

## `sources/base-system/glibc/manual/examples/dir2.c`
- **Purpose:** Directory listing with `scandir` + `alphasort`.
- **Important symbols/configuration:** filter callback `one`, `scandir("./", &eps, one, alphasort)`.
- **Dependencies:** `<dirent.h>`, `<stdio.h>`.
- **Integration role:** Alternative to manual `readdir` loops when sorting/filtering is needed.
- **Risks:** Memory from `scandir` results is not freed in this sample.
- **Study notes:** Contrast with `dir.c`: more convenient API, higher allocation overhead.

## `sources/base-system/glibc/manual/examples/execinfo.c`
- **Purpose:** Captures and prints stack backtrace.
- **Important symbols/configuration:** `backtrace`, `backtrace_symbols`, `print_trace`, `dummy_function`.
- **Dependencies:** `<execinfo.h>`, `<stdio.h>`, `<stdlib.h>`.
- **Integration role:** Diagnostic pattern for crash/report tooling.
- **Risks:** Symbol quality depends on build flags (`-g`, frame pointers, linker options).
- **Study notes:** `backtrace_symbols` allocates memory; sample correctly frees it.

## `sources/base-system/glibc/manual/examples/filecli.c`
- **Purpose:** UNIX-domain datagram client sending and receiving a message.
- **Important symbols/configuration:** `SERVER`, `CLIENT`, `MAXMSG`, `MESSAGE`, `sendto`, `recvfrom`, external `make_named_socket`.
- **Dependencies:** `<sys/socket.h>`, `<sys/un.h>`, `<unistd.h>`, stdio/stdlib; also uses `strcpy`/`strlen` (string header implied).
- **Integration role:** Client half paired with `filesrv.c`; helper expected from `mkfsock.c`.
- **Risks:** Uses fixed `/tmp` paths; collision/stale socket files and TOCTOU issues possible.
- **Study notes:** Shows address-size computation and simple request/reply datagram pattern.

## `sources/base-system/glibc/manual/examples/filesrv.c`
- **Purpose:** UNIX-domain datagram echo server.
- **Important symbols/configuration:** `SERVER`, `MAXMSG`, looped `recvfrom`/`sendto`, `unlink(SERVER)`, external `make_named_socket`.
- **Dependencies:** `<sys/socket.h>`, `<sys/un.h>`, `<unistd.h>`, stdio/stdlib.
- **Integration role:** Server counterpart to `filecli.c`; depends on `mkfsock.c` helper.
- **Risks:** Infinite loop with fatal exits on transient errors; no cleanup or signal handling.
- **Study notes:** Useful for local IPC semantics without TCP connection management.

## `sources/base-system/glibc/manual/examples/fmtmsgexpl.c`
- **Purpose:** Demonstrates `addseverity` and `fmtmsg`.
- **Important symbols/configuration:** custom severity `5 -> "NOTE2"`, multiple `fmtmsg` invocations with different severities/labels.
- **Dependencies:** `<fmtmsg.h>`.
- **Integration role:** Example for SYSV-style formatted diagnostic messaging.
- **Risks:** `fmtmsg` support/behavior can vary by platform/libc; not portable beyond compatible environments.
- **Study notes:** Includes an out-of-range severity use (`6`) to show behavior.

## `sources/base-system/glibc/manual/examples/inetcli.c`
- **Purpose:** TCP client sending a single message.
- **Important symbols/configuration:** `PORT 5555`, `SERVERHOST "www.gnu.org"`, `write_to_server`, external `init_sockaddr`.
- **Dependencies:** socket/network headers (`<sys/socket.h>`, `<netinet/in.h>`, `<netdb.h>`, etc.).
- **Integration role:** Client side paired conceptually with `inetsrv.c`; address helper from `isockad.c`.
- **Risks:** Hardcoded host/port; may connect to unrelated real service and fail/behave unexpectedly.
- **Study notes:** Good for connect/write/close flow, not for robust protocol handling.

## `sources/base-system/glibc/manual/examples/inetsrv.c`
- **Purpose:** Multi-client TCP server using `select`.
- **Important symbols/configuration:** `make_socket` (external), `listen`, `select`, `FD_SET` loop, `accept`, `read_from_client`.
- **Dependencies:** network/socket headers, `<arpa/inet.h>`, stdio/stdlib/unistd.
- **Integration role:** Server counterpart for stream socket examples; depends on `mkisock.c`.
- **Risks:** Uses `FD_SETSIZE` scan (scalability limit), no nonblocking mode, no per-client protocol framing.
- **Study notes:** Clear demonstration of classic synchronous multiplexing model.

## `sources/base-system/glibc/manual/examples/isockad.c`
- **Purpose:** Initializes `sockaddr_in` from hostname+port.
- **Important symbols/configuration:** `init_sockaddr`, `gethostbyname`, `htons`, assigns `sin_addr`.
- **Dependencies:** `<netdb.h>`, `<netinet/in.h>`, `<sys/socket.h>`.
- **Integration role:** Helper utility for `inetcli.c`.
- **Risks:** `gethostbyname` is legacy and non-thread-safe; no IPv6 support.
- **Study notes:** Useful historical example; modern equivalent is `getaddrinfo`.

## `sources/base-system/glibc/manual/examples/longopt.c`
- **Purpose:** Demonstrates `getopt_long` parsing for long/short options.
- **Important symbols/configuration:** `struct option long_options[]`, `verbose_flag`, `optarg`, `optind`, switch on returned option code.
- **Dependencies:** `<getopt.h>`, stdio/stdlib.
- **Integration role:** Reference for mixed option styles and flag-setting options.
- **Risks:** Uses `abort()` in default branch (fine for sample, harsh for production CLI).
- **Study notes:** Shows distinction between “flag options” and options returning key chars.

## `sources/base-system/glibc/manual/examples/mbstouwcs.c`
- **Purpose:** Converts multibyte string to uppercase wide string with incremental decoding.
- **Important symbols/configuration:** `mbstouwcs`, `mbrtowc`, `mbstate_t`, `towupper`, `reallocarray`, error handling via `errno`.
- **Dependencies:** `<wchar.h>`, `<wctype.h>`, `<string.h>`, `<errno.h>`, `<stdbool.h>`, `<stdlib.h>`.
- **Integration role:** Safer conversion logic sample for stateful encodings and explicit error paths.
- **Risks:** Allocates worst-case `strlen+1` wchar slots; may overallocate significantly.
- **Study notes:** Good model for handling `(size_t)-1` and `(size_t)-2` from `mbrtowc`.

## `sources/base-system/glibc/manual/examples/memopen.c`
- **Purpose:** Reads from a memory buffer via `FILE*` stream API.
- **Important symbols/configuration:** `fmemopen(buffer, strlen(buffer), "r")`, loop with `fgetc`.
- **Dependencies:** `<stdio.h>`, `<string.h>`.
- **Integration role:** Demonstrates bridging string buffers with stdio abstractions.
- **Risks:** No error check for `fmemopen` failure.
- **Study notes:** Useful when code expects stream interfaces but source is in-memory bytes.

## `sources/base-system/glibc/manual/examples/memstrm.c`
- **Purpose:** Demonstrates dynamic output accumulation with `open_memstream`.
- **Important symbols/configuration:** `open_memstream(&bp, &size)`, `fflush` vs `fclose` effects on `bp/size`.
- **Dependencies:** `<stdio.h>`, `<stdlib.h>`.
- **Integration role:** Pattern for formatted writes to auto-growing heap buffer.
- **Risks:** Must `free(bp)` and ensure stream is flushed/closed before final buffer use.
- **Study notes:** Good for replacing manual `snprintf` growth loops.

## `sources/base-system/glibc/manual/examples/mkdirent.c`
- **Purpose:** Constructs heap `struct dirent` with variable-length `d_name`.
- **Important symbols/configuration:** `offsetof(struct dirent, d_name)`, overflow check, sets `d_type`, `d_ino`.
- **Dependencies:** `<dirent.h>`, `<stddef.h>`, `<string.h>`, `<stdlib.h>`, `<errno.h>`.
- **Integration role:** Helper for APIs expecting `struct dirent` objects (e.g., glob internals/tests).
- **Risks:** Assumes writable/populatable `d_type` and `d_ino` members on target libc layout.
- **Study notes:** Good example of safe size arithmetic before allocation.

## `sources/base-system/glibc/manual/examples/mkfsock.c`
- **Purpose:** Creates and binds UNIX-domain datagram socket by pathname.
- **Important symbols/configuration:** `make_named_socket`, `socket(PF_LOCAL, SOCK_DGRAM, 0)`, `sockaddr_un`, length via `offsetof + strlen`.
- **Dependencies:** `<sys/socket.h>`, `<sys/un.h>`, `<string.h>`, `<stddef.h>`, stdio/stdlib.
- **Integration role:** Shared helper for `filecli.c` and `filesrv.c`.
- **Risks:** Exits process on error (library-unfriendly); path truncation possible if too long.
- **Study notes:** Explains address length calculation and mentions `SUN_LEN`.

## `sources/base-system/glibc/manual/examples/mkisock.c`
- **Purpose:** Creates and binds IPv4 TCP socket to given port.
- **Important symbols/configuration:** `make_socket(uint16_t port)`, `socket(PF_INET, SOCK_STREAM, 0)`, bind to `INADDR_ANY`.
- **Dependencies:** `<sys/socket.h>`, `<netinet/in.h>`, stdio/stdlib.
- **Integration role:** Shared helper for `inetsrv.c`.
- **Risks:** Missing `SO_REUSEADDR`; immediate restart may fail with “address in use”.
- **Study notes:** Core bind step distilled; useful pre-listen scaffold.

## `sources/base-system/glibc/manual/examples/mygetpass.c`
- **Purpose:** Reads a passphrase from terminal with echo disabled.
- **Important symbols/configuration:** `my_getpass`, `tcgetattr`, `tcsetattr`, `ECHO` flag clear, `getline`.
- **Dependencies:** `<termios.h>`, `<stdio.h>`.
- **Integration role:** Manual alternative to deprecated/limited password helpers.
- **Risks:** On interruption/crash between mode changes, terminal echo may remain off.
- **Study notes:** Restoring termios in all exit/error paths is critical in production.

## `sources/base-system/glibc/manual/examples/ofdlocks.c`
- **Purpose:** Demonstrates open-file-description locks (`F_OFD_SETLK/W`) across threads.
- **Important symbols/configuration:** `_GNU_SOURCE`, `struct flock`, `F_OFD_SETLKW`, `FILENAME`, `NUM_THREADS`, `ITERATIONS`.
- **Dependencies:** `<fcntl.h>`, `<pthread.h>`, `<unistd.h>`, stdio/sys types.
- **Integration role:** Shows GNU/Linux-specific locking behavior distinct from POSIX record locks.
- **Risks:** Sparse error checking (`open`, `fcntl`, `write` unchecked), threads not joined explicitly.
- **Study notes:** OFD locks are tied to file description, avoiding some classic `fcntl` lock surprises.

## `sources/base-system/glibc/manual/examples/pipe.c`
- **Purpose:** Parent/child communication through anonymous pipe.
- **Important symbols/configuration:** `pipe`, `fork`, `fdopen`, read/write helper functions, close opposite ends.
- **Dependencies:** `<unistd.h>`, `<sys/types.h>`, stdio/stdlib.
- **Integration role:** Fundamental IPC example with process split.
- **Risks:** No `waitpid`; parent may exit before child in real-world flow.
- **Study notes:** Correct endpoint-closing order is the key behavior to internalize.

## `sources/base-system/glibc/manual/examples/popen.c`
- **Purpose:** Writes data to a subprocess stdin via `popen`.
- **Important symbols/configuration:** `popen("more","w")`, `write_data`, `pclose`.
- **Dependencies:** `<stdio.h>`, `<stdlib.h>`.
- **Integration role:** Demonstrates process pipeline via stdio abstraction.
- **Risks:** Command execution uses shell parsing; avoid unsanitized user input.
- **Study notes:** `pclose` status check is essential for subprocess success/failure reporting.

## `sources/base-system/glibc/manual/examples/rprintf.c`
- **Purpose:** Shows custom `printf` conversion registration (`%W` for `Widget`).
- **Important symbols/configuration:** `register_printf_function`, `print_widget`, `print_widget_arginfo`, `PA_POINTER`.
- **Dependencies:** `<printf.h>`, stdio/stdlib.
- **Integration role:** Extensibility example for glibc `printf` internals.
- **Risks:** GNU extension; non-portable to non-glibc libcs.
- **Study notes:** Demonstrates formatting callback contract and width/alignment via `printf_info`.

## `sources/base-system/glibc/manual/examples/search.c`
- **Purpose:** Demonstrates `qsort` + `bsearch` with custom comparator.
- **Important symbols/configuration:** `struct critter`, `muppets[]`, `critter_cmp`, `find_critter`.
- **Dependencies:** `<stdlib.h>`, `<string.h>`, `<stdio.h>`.
- **Integration role:** Classic searchable-sorted-array pattern in C stdlib.
- **Risks:** `bsearch` correctness depends on array sorted with same comparator.
- **Study notes:** Good teaching sample for comparator signatures and const-void pointer casting.

## `sources/base-system/glibc/manual/examples/select.c`
- **Purpose:** Waits for input readiness with timeout using `select`.
- **Important symbols/configuration:** `_GNU_SOURCE`, `input_timeout`, `fd_set`, `struct timeval`, `TEMP_FAILURE_RETRY`.
- **Dependencies:** `<sys/select.h>`, `<unistd.h>`, `<errno.h>`, `<sys/types.h>`, stdio.
- **Integration role:** Minimal readiness polling utility example.
- **Risks:** Uses `FD_SETSIZE` as nfds instead of `filedes+1`, less efficient.
- **Study notes:** Clear return semantics: `0` timeout, `>0` ready, `-1` error.

## `sources/base-system/glibc/manual/examples/setjmp.c`
- **Purpose:** Introduces non-local jumps with `setjmp`/`longjmp`.
- **Important symbols/configuration:** global `jmp_buf main_loop`, `abort_to_main_loop`, `do_command`.
- **Dependencies:** `<setjmp.h>`, stdio/stdlib.
- **Integration role:** Control-flow recovery pattern example.
- **Risks:** Bypasses normal stack unwinding/resource cleanup; dangerous in complex code.
- **Study notes:** Useful for understanding legacy error handling patterns before structured alternatives.

## `sources/base-system/glibc/manual/examples/sigh1.c`
- **Purpose:** Basic returning signal handler example with `SIGALRM`.
- **Important symbols/configuration:** `volatile sig_atomic_t keep_going`, `catch_alarm`, `alarm(2)`.
- **Dependencies:** `<signal.h>`, `<unistd.h>`, stdio/stdlib.
- **Integration role:** Demonstrates minimal async signal communication via atomic flag.
- **Risks:** Reinstalling handler inside handler (`signal`) is old-style and platform-sensitive.
- **Study notes:** Prefer `sigaction` in production for reliable semantics.

## `sources/base-system/glibc/manual/examples/sigusr.c`
- **Purpose:** Parent/child synchronization via `SIGUSR1` and `kill`.
- **Important symbols/configuration:** `usr_interrupt` flag, `sigaction`, `fork`, child `kill(getppid(), SIGUSR1)`.
- **Dependencies:** `<signal.h>`, `<unistd.h>`, `<sys/types.h>`, stdio/stdlib.
- **Integration role:** Illustrates signal-based one-bit IPC.
- **Risks:** Busy-wait loop wastes CPU; no `waitpid` for child reaping.
- **Study notes:** Useful for signal-handler setup with masks and shared flag.

## `sources/base-system/glibc/manual/examples/stpcpy.c`
- **Purpose:** Demonstrates chaining with `stpcpy` return pointer.
- **Important symbols/configuration:** `to = stpcpy(to, ...)` twice into fixed `buffer[10]`.
- **Dependencies:** `<string.h>`, `<stdio.h>`.
- **Integration role:** Shows efficient append-by-copy idiom.
- **Risks:** Buffer overflow if concatenated data exceeds allocation.
- **Study notes:** `stpcpy` is convenient for manual string building when sizes are controlled.

## `sources/base-system/glibc/manual/examples/strdupa.c`
- **Purpose:** Demonstrates stack-allocated string duplication + tokenization.
- **Important symbols/configuration:** `_GNU_SOURCE`, `_PATH_STDPATH`, `strdupa`, `strtok`.
- **Dependencies:** `<paths.h>`, `<string.h>`, `<stdio.h>`.
- **Integration role:** GNU extension example for temporary writable string copies.
- **Risks:** `strdupa` uses stack; unsafe with large input/lifetime escape.
- **Study notes:** Good small example of splitting colon-delimited PATH-like strings.

## `sources/base-system/glibc/manual/examples/strftim.c`
- **Purpose:** Formats current local time with `strftime`.
- **Important symbols/configuration:** `time`, `localtime`, multiple format strings (`%Y-%m-%d %H:%M:%S`, `%A`, `%B`, `%I:%M %p`).
- **Dependencies:** `<time.h>`, `<stdio.h>`.
- **Integration role:** Intro sample for locale-dependent and locale-independent formatting.
- **Risks:** Does not check `strftime` return values for truncation (buffer is large, but still).
- **Study notes:** Clear demonstration of converting `time_t` to `struct tm` before formatting.

## `sources/base-system/glibc/manual/examples/subopt.c`
- **Purpose:** Parses `-o` suboptions using `getsubopt`.
- **Important symbols/configuration:** `mount_opts[]`, enum option indexes, globals (`read_only`, `read_size`, etc.), `getopt("at:o:")`.
- **Dependencies:** `<unistd.h>`, stdio/stdlib.
- **Integration role:** Example for comma-separated option bundles common in mount-like CLIs.
- **Risks:** Uses `atoi` without validation; `abort()` on missing value in expected paths.
- **Study notes:** Shows pointer-advancing parse loop `while (*subopts != '\0')`.

## `sources/base-system/glibc/manual/examples/swapcontext.c`
- **Purpose:** Demonstrates manual context switching with `ucontext` + interval timer.
- **Important symbols/configuration:** `ucontext_t uc[3]`, `makecontext`, `swapcontext`, `SIGPROF`, `setitimer`.
- **Dependencies:** `<ucontext.h>`, `<signal.h>`, `<sys/time.h>`, stdio/stdlib.
- **Integration role:** Educational coroutine/scheduler skeleton.
- **Risks:** `ucontext` APIs are obsolete/non-portable on some modern systems.
- **Study notes:** Useful conceptual model for cooperative switching triggered by async timer flag.

## `sources/base-system/glibc/manual/examples/termios.c`
- **Purpose:** Switches terminal to noncanonical, no-echo mode and echoes typed chars until `Ctrl-D`.
- **Important symbols/configuration:** global `saved_attributes`, `set_input_mode`, `reset_input_mode`, `ICANON|ECHO` clearing, `atexit`.
- **Dependencies:** `<termios.h>`, `<unistd.h>`, stdio/stdlib.
- **Integration role:** Canonical terminal mode control example.
- **Risks:** Minimal syscall error checking; abrupt termination can still leave terminal state inconsistent.
- **Study notes:** Demonstrates `VMIN/VTIME` interaction in noncanonical reads.

## `sources/base-system/glibc/manual/examples/testopt.c`
- **Purpose:** Basic short-option parsing with `getopt`.
- **Important symbols/configuration:** option string `"abc:"`, `opterr = 0`, `optopt` diagnostics, `optind` remaining args.
- **Dependencies:** `<unistd.h>`, `<ctype.h>`, stdio/stdlib.
- **Integration role:** Intro pattern for hand-rolled CLI parsing/error messages.
- **Risks:** `abort()` default branch is sample-only behavior.
- **Study notes:** Good reference for handling unknown options vs missing option arguments.

## `sources/base-system/glibc/manual/examples/timespec_subtract.c`
- **Purpose:** Safe `struct timespec` subtraction with overflow detection.
- **Important symbols/configuration:** `timespec_subtract`, nanosecond borrow logic, `ckd_sub` from `<stdckdint.h>`.
- **Dependencies:** `<time.h>`, `<stdckdint.h>` (checked integer arithmetic).
- **Integration role:** Arithmetic utility pattern for time interval calculations.
- **Risks:** Relies on C checked-integer support (`stdckdint.h`), which may limit compiler/libc portability.
- **Study notes:** Nice pattern for splitting nsec/sec math and preserving overflow signal.

## `sources/base-system/glibc/manual/examples/twalk.c`
- **Purpose:** Implements `twalk` behavior using `twalk_r` and closure state.
- **Important symbols/configuration:** `_GNU_SOURCE`, `struct twalk_with_twalk_r_closure`, depth tracking in `twalk_with_twalk_r_action`, wrapper `twalk`.
- **Dependencies:** `<search.h>`.
- **Integration role:** Adapter example bridging legacy callback shape to reentrant traversal API.
- **Risks:** Depends on GNU extension `twalk_r`.
- **Study notes:** Depth bookkeeping differs by `VISIT` phase (`preorder`, `postorder`, `endorder`, `leaf`), which is the core subtlety.

