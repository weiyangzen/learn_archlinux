# Research: sources/base-system/sudo/lib/util/regress/getdelim/getdelim_test.c

Source group: `group-008285-dd416746153d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/getdelim/getdelim_test.c`

**Purpose**
- Regression test binary for `sudo_getdelim()`.
- Verifies delimiter-based reads across normal lines, missing trailing delimiter, alternate delimiter (`'\t'`), long input requiring reallocation, EOF behavior, and I/O error behavior.

**Important symbols / configuration**
- `ssize_t sudo_getdelim(...)`: function under test (declared externally).
- `struct getdelim_test`: table-driven test cases (`input`, expected `output[]`, `delim`).
- `longstr[LINE_MAX * 4]`: synthetic long line to force buffer growth path.
- `runtests(char **buf, size_t *buflen)`: core harness running all cases.
- Globals: `errors`, `ntests` for summary and exit status.
- `main(...)`: parses `-v` (ignored), initializes program name, runs tests, prints success stats, returns error count.

**Dependencies**
- POSIX process/IPC and stdio: `socketpair`, `fork`, `send`, `fdopen`, `waitpid`, `fileno`, `close`, `alarm`.
- Sudo utility/logging APIs: `initprogname`, `getprogname`, `sudo_fatal_nodebug`, `sudo_warn_nodebug`, `sudo_warnx_nodebug`.
- Build-time config and portability headers: `config.h`, optional `stdbool` compatibility.

**Integration role**
- Lives under `lib/util/regress/getdelim`, so it is a low-level utility regression target.
- Exercises runtime behavior that higher-level sudo components depend on for robust line/token input handling.
- Uses child process + socket stream to provide controlled input and simulate real stream semantics.

**Risks / edge observations**
- Uses `alarm(10/30)`: avoids hangs but can create timing-related flakiness on overloaded systems.
- Error-path test closes underlying FD behind `FILE *`; behavior is intentional but depends on libc stream semantics.
- Child `send()` assumes full payload send in one call; for these small local socket test payloads this is usually fine.
- `-v` is accepted but unused, so no verbosity control in practice.
- `XXX` note indicates missing variant: preallocated junk-filled buffer scenario is not covered.

**Study notes**
- Good example of table-driven C regression style with explicit EOF vs error distinction.
- Notable check: after expected `-1`, test uses `feof(fp)` to discriminate EOF from error and preserve out-of-memory detectability comment intent.
- Exit code equals `errors`, making this suitable for CI pass/fail gating.

