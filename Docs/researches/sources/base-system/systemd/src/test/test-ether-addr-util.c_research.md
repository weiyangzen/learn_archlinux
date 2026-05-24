# Research: sources/base-system/systemd/src/test/test-ether-addr-util.c

Source group: `group-008852-a43d28d45b6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/test-ether-addr-util.c`
- Purpose: validates low-level Ethernet/hardware address helpers, formatter macro behavior, and multi-format parser behavior.
- Important symbols/config: `ETHER_ADDR_NULL`, `ether_addr_is_*()` helpers, `HW_ADDR_TO_STR`, `parse_hw_addr_full()`, `SIZE_MAX` as “accept variable length”.
- Dependencies: `ether-addr-util.h`, `string-util.h`, `tests.h`, logging/assert test framework.
- Integration role: regression coverage for address parsing/formatting used by networking and config parsing paths.
- Risks: ambiguous inputs (`12.34.56.78`, colon-vs-IPv6 forms) depend on expected length; small parser changes can silently flip interpretation.
- Study notes: tests intentionally exercise repeated `HW_ADDR_TO_STR()` calls in one expression to catch lifetime/reentrancy issues of temporary string buffers.

### `sources/base-system/systemd/src/test/test-exec-util.c`
- Purpose: tests directory-based script execution helper behavior (`execute_directories`) including override/mask rules, ordering, output/env gathering, and error propagation.
- Important symbols/config: `EXEC_DIR_PARALLEL`, `EXEC_DIR_IGNORE_ERRORS`, callback arrays (`ignore_stdout`, `gather_stdouts`), `gather_environment`, `exec_command_flags_{from,to}_strv`.
- Dependencies: `exec-util.h`, many fs/env helpers, temp dirs/files, `/bin/sh`.
- Integration role: validates generator/drop-in execution pipeline semantics used by systemd components that execute scripts from multiple directories.
- Risks: behavior is environment-sensitive (permissions, shell/path availability); parallel execution and ordering expectations are easy to regress.
- Study notes: includes strong checks for masking by `/dev/null` symlink and non-executable placeholders, plus explicit PATH-handling edge cases.

### `sources/base-system/systemd/src/test/test-execute.c`
- Purpose: large end-to-end execution sandbox suite for service units, validating many `Exec*` and sandbox/security directives under system/user managers.
- Important symbols/config: `test()`/`test_service()` wrappers, `run_tests()` dispatch table, `prepare_ns()`, `can_unshare`, `have_userns_privileges()`, intro/outro setup.
- Dependencies: core manager/service/unit internals, mount/ns/seccomp/capability helpers, external binaries (`ip`, `capsh`, `python3`, `ldd`), root/cgroup/netns support.
- Integration role: central integration regression test for service execution semantics across namespaces, creds, env, capabilities, filters, and filesystem isolation.
- Risks: high flake potential from host/kernel/container differences, privilege requirements, timing (`2m`/`4m` timeout), and external tool availability.
- Study notes: skip logic is extensive and meaningful; expected statuses often differ by runtime scope (`MANAGER_IS_SYSTEM` vs user) and `can_unshare`.

### `sources/base-system/systemd/src/test/test-execve.c`
- Purpose: tiny harness to exercise `fexecve_or_execve()` path selection and fallback behavior.
- Important symbols/config: `fexecve_or_execve(fd, path, argv, NULL)`, default argv fallback to `/bin/true`.
- Dependencies: `exec-util.h`, fd helpers, test logging.
- Integration role: confirms descriptor-based exec path works in minimal reproducible form for kernel/userspace combinations.
- Risks: depends on target executable openability and kernel support for `execveat(..., AT_EMPTY_PATH)` style behavior.
- Study notes: comment explains build-time toggle (`-Dfexecve=true/false`) for validating both fast path and fallback paths.

### `sources/base-system/systemd/src/test/test-exit-status.c`
- Purpose: verifies exit-status string/int mapping and class lookup behavior.
- Important symbols/config: `exit_status_to_string()`, `exit_status_from_string()`, `exit_status_class()`, `EXIT_STATUS_*` modes.
- Dependencies: `exit-status.h`, test framework.
- Integration role: protects human-readable/status-code translation used in logs and unit status reporting.
- Risks: enum-table drift can break roundtrips or class mapping silently.
- Study notes: explicit special-case check for `EXIT_NUMA_POLICY` availability across output modes.

### `sources/base-system/systemd/src/test/test-extract-word.c`
- Purpose: exhaustive parser testbed for token extraction with quoting/escaping/separator modes.
- Important symbols/config: `extract_first_word*`, `extract_many_words`, flags like `EXTRACT_UNQUOTE`, `EXTRACT_CUNESCAPE`, `EXTRACT_RELAX`, `EXTRACT_*SEPARATORS`.
- Dependencies: `extract-word.h`, parser flags/constants, tests.
- Integration role: foundational coverage for config/token parsing logic reused across many systemd directives.
- Risks: very high behavioral surface; small parser tweaks can break edge cases (invalid escapes, separator retention, UTF-8, relaxed parsing).
- Study notes: includes regression-oriented cases (e.g., escaped unit-instance strings) and distinguishes strict vs relaxed/error-tolerant parsing.

### `sources/base-system/systemd/src/test/test-fd-util.c`
- Purpose: comprehensive tests for fd lifecycle/manipulation helpers and path/root detection utilities.
- Important symbols/config: `same_fd`, `close_all_fds*`, `rearrange_stdio`, `fd_reopen`, `fd_get_path`, `path_is_root_at`, `fd_vet_accmode`, `fd_is_writable`.
- Dependencies: fd/fs/mount/namespace/process helpers, memfd, random, rlimit.
- Integration role: validates low-level fd correctness assumptions relied on by process spawning, sandboxing, serialization, and IO redirection code.
- Risks: namespace/chroot/mount tests are kernel-behavior-sensitive; logging fds must be handled carefully to avoid self-interference.
- Study notes: includes stress-style randomized keep/close fd tests and nuanced `O_PATH`/`O_NOFOLLOW` reopen semantics.

### `sources/base-system/systemd/src/test/test-fdset.c`
- Purpose: verifies `FDSet` container behavior for ownership, duplication, cloexec control, iteration, and selective close.
- Important symbols/config: `fdset_new_fill(filter_cloexec)`, `fdset_put_dup`, `fdset_close_others`, `FDSET_FOREACH`.
- Dependencies: `fdset.h`, fd utils, temp file helpers, logging.
- Integration role: ensures correctness of fd collection utilities used when passing/preserving descriptors across exec boundaries.
- Risks: implicit ownership transfer semantics can cause leaks or accidental closes if changed.
- Study notes: tests explicitly account for logger fd side effects around “close others”.

### `sources/base-system/systemd/src/test/test-fdstore.c`
- Purpose: standalone helper binary for FD store integration tests (`FDSTORE=1` / `LISTEN_FDS` roundtrip).
- Important symbols/config: `push_one()`, `do_store()`, `do_check()`, `sd_pid_notify_with_fds`, `sd_notify_barrier`, `sd_listen_fds`.
- Dependencies: only libc + `libsystemd` daemon API, `memfd_create`.
- Integration role: minimal-image payload that validates fd preservation and retrieval via supervisor.
- Risks: relies on `NOTIFY_SOCKET` protocol wiring and supervisor behavior; failures can look like environment issues.
- Study notes: successful mode intentionally stays alive and traps SIGTERM/SIGINT to keep container/service state clean.

### `sources/base-system/systemd/src/test/test-fiemap.c`
- Purpose: tests `read_fiemap()` extent-map retrieval for executable and optional input files.
- Important symbols/config: `read_fiemap(fd, &fiemap)`, `TEST_RET(fiemap)` returns first encountered error across args.
- Dependencies: linux fiemap API, `hibernate-util.h` (for `read_fiemap`), fd/log/test helpers.
- Integration role: validates extent discovery utility needed by hibernation/swap-file related logic.
- Risks: kernel/fs support varies (`-EOPNOTSUPP` expected); privilege can affect readability.
- Study notes: logs first extent page-index-like value (`fe_physical / page_size()`) for inspection.

### `sources/base-system/systemd/src/test/test-fileio.c`
- Purpose: broad suite for file IO helpers: line/string reads, atomic writes, socket-backed reads, proc reads, boolean parsing, shebang parsing, XAT_FDROOT behavior.
- Important symbols/config: `read_line`, `read_nul_string`, `read_full_file_full`, `write_string_file`, `write_data_file_atomic_at`, `read_*_at(XAT_FDROOT, ...)`.
- Dependencies: many utility headers (fd/fs/path/socket/process/random/strv/etc.).
- Integration role: core regression coverage for generic IO primitives used widely across systemd.
- Risks: mixes filesystem, `/proc`, unix sockets, and namespace-rooted path semantics; host environment differences can alter expected errors.
- Study notes: contains focused tests for newly introduced XAT_FDROOT path resolution and unix-socket fallback in `read_full_file_full`.

### `sources/base-system/systemd/src/test/test-firewall-util.c`
- Purpose: exercises nftables-based firewall utility functions for IPv4/IPv6 masquerade and local DNAT rule management.
- Important symbols/config: `fw_nftables_add_masquerade`, `fw_nftables_add_local_dnat`, env overrides `SYSTEMD_FIREWALL_UTIL_*`, `sd_nfnl_socket_open`.
- Dependencies: netlink/nftables support (`sd-netlink`, firewall util), address parsing helpers.
- Integration role: validates rule add/remove helpers used by network sandboxing/NAT features.
- Risks: requires kernel nftables support and sufficient privileges; test may skip on unsupported/permission errors.
- Study notes: includes argument validation checks and randomized IPv6 prefix coverage.

### `sources/base-system/systemd/src/test/test-format-table.c`
- Purpose: extensive formatting/JSON tests for table rendering engine, including wrapping, multiline, ANSI handling, sorting, display selection, and typed cells.
- Important symbols/config: `Table`, `table_add_many`, `table_format`, `table_to_json`, `table_set_width`, `table_set_cell_height_max`, `TABLE_*` cell types.
- Dependencies: format-table, json utilities, terminal feature/env handling.
- Integration role: protects user-facing tabular output consistency and machine-readable JSON parity.
- Risks: output-string exactness is sensitive to terminal/color/width settings; unicode and ANSI stripping behavior can regress easily.
- Study notes: verifies both human render and JSON semantics for tristate/integer/vertical/path-basename and custom JSON field names.

### `sources/base-system/systemd/src/test/test-format-util.c`
- Purpose: compile-time and runtime checks for formatting helpers (`STRLEN`, `DECIMAL_STR_MAX`, `format_bytes_full`).
- Important symbols/config: `assert_cc(...)` compile-time constraints, `FORMAT_BYTES_*` flags, `FORMAT_BYTES_MAX`.
- Dependencies: `format-util.h`, tests, uchar types.
- Integration role: guards fundamental formatting contracts used across logging/UI/status output.
- Risks: rounding/unit-suffix behavior changes can alter many downstream outputs; compile-time macro regressions may be subtle.
- Study notes: tests both IEC and SI rendering, with/without decimal point and optional trailing `B`, including `UINT64_MAX` handling.

