# Research: sources/base-system/coreutils/tests/stty/stty-row-col.sh

Source group: `group-001225-cbb5274f84fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/stty/bad-speed.sh`

**Purpose**
- Regression test for `stty ispeed` error handling when low-level `cfsetispeed()` fails.
- Specifically guards behavior fixed after coreutils v9.1.

**Important symbols/configuration**
- Harness setup: `tests/init.sh`, `path_prepend_ ./src`, `print_ver_ stty`.
- Preconditions: `require_controlling_input_terminal_`, `require_gcc_shared_`.
- Injected shim:
  - Builds `k.so` with a replacement `cfsetispeed(...)` that sets `errno=EINVAL` and returns `-1`.
  - Writes marker file `preloaded` to prove interposition executed.
- Test assertion: `returns_ 1 stty ispeed 9600` under `LD_PRELOAD`.

**Dependencies**
- Shared-library toolchain via `gcc_shared_`.
- Dynamic loader honoring `LD_PRELOAD`.
- TTY-dependent `stty`.

**Integration role**
- Fault-injection coverage for libc/termios failure paths that normal environments rarely trigger.
- Complements parser/validation tests by targeting runtime syscall/library failure propagation.

**Risks**
- Can skip on platforms lacking shared preload or suitable compiler support.
- If `LD_PRELOAD` interception is blocked/sanitized, test becomes skipped (`preloaded` missing).

**Study notes**
- Good example of deterministic failure simulation in shell tests.
- Marker-file pattern (`preloaded`) cleanly distinguishes “test path executed” vs “feature unavailable.”

---

### `sources/base-system/coreutils/tests/stty/stty-invalid.sh`

**Purpose**
- Ensures invalid `stty` inputs are rejected with non-zero status instead of being silently accepted or crashing.

**Important symbols/configuration**
- Setup: `require_controlling_input_terminal_`, `require_trap_signame_`, `getlimits_`, `trap '' TTOU`.
- State safety: captures/restores `saved_state=$(stty -g)`.
- Legacy overflow regression checks:
  - Mutates serialized state with oversized hex token `hex_2_64=10000000000000000`.
- Option-order/argument-handling crash regressions (`eol` with `-F /dev/tty` variants).
- Invalid speed corpus:
  - malformed decimals/suffixes/signs/hex/scientific/comma/trailing-space input.
  - uses `WRAP_9600="$(expr $ULONG_OFLOW - 9600)"` for wraparound-style invalid values.

**Dependencies**
- TTY access (`/dev/tty` path checks).
- Limits from harness (`ULONG_OFLOW` via `getlimits_`).
- `sed`, `expr`, shell expansion.

**Integration role**
- Negative-input validation suite covering parsing, numeric conversion boundaries, and CLI argument ordering.

**Risks**
- Platform-dependent speed support changed in newer coreutils/system stacks; test intentionally narrows to clearly invalid numbers.
- Some checks gated by `tty -s </dev/tty`.

**Study notes**
- Strong historical-regression encoding: comments map each block to prior bug windows.
- Useful pattern: always restore terminal state after negative tests.

---

### `sources/base-system/coreutils/tests/stty/stty-pairs.sh`

**Purpose**
- Expensive combinatorial parser test: verifies `stty` accepts option pairs and their reversible negations.

**Important symbols/configuration**
- Marked `expensive_`.
- Initializes reversible-option knowledge via `stty_reversible_init_`.
- Saves baseline with `stty --save`.
- Builds option list from `stty -a`:
  - removes non-boolean entries (`speed`, `rows`, `columns`, assignments),
  - explicitly strips `parenb` and `cread`,
  - normalizes by removing leading `-`.
- Nested loops over `opt1`, `opt2` test:
  - `stty opt1 opt2`
  - conditional `-opt` forms using `stty_reversible_query_`.

**Dependencies**
- Runtime introspection from local `stty -a` output shape.
- Harness reversible metadata functions.
- TTY and signal trap support.

**Integration role**
- Broad compatibility sweep across platform-specific option sets.
- Catches parser/state-transition bugs that only appear in option interactions.

**Risks**
- O(n²) option combinations; potentially slow/flaky on unusual TTY stacks.
- Parsing `stty -a` text can be brittle if output format changes.

**Study notes**
- Dynamic option discovery avoids hardcoding per-OS capability matrices.
- Reversible-query gate prevents false failures on non-toggleable flags.

---

### `sources/base-system/coreutils/tests/stty/stty-row-col.sh`

**Purpose**
- Verifies `stty` row/column size setting behavior, including decimal/octal/hex numeric forms and partial updates.

**Important symbols/configuration**
- Forces deterministic formatting: `COLUMNS=80`, `LC_ALL=C`.
- Preconditions: controlling TTY + signal-name trap.
- Test table (`tests`) drives cases like:
  - `rows_40_columns_80`, `rows_1`, `columns_1`, `rows_0x1E`, `rows_036`.
- Captures `saved_size=$(stty size)`; defines `cleanup_()` to restore on exit.
- Handles resize races with `WINCH` trap:
  - ignore during set,
  - skip if resize signal arrives before verification.
- Preflight skip if terminal cannot increase size (notably Linux virtual consoles).

**Dependencies**
- `stty size` support.
- `expr`, `cut`, `tr`, `sed`.
- Signal behavior (`WINCH`, `TTOU`).

**Integration role**
- Protects terminal-dimension parsing/serialization logic and regression-prone portability edge cases.

**Risks**
- Environment-sensitive: external terminal resize events can force skip.
- Some terminals reject geometry changes; test accounts via skip path.

**Study notes**
- Table-driven shell tests improve readability for many related cases.
- Includes historical SunOS regression context and locale-stability guard.

---

### `sources/base-system/coreutils/tests/stty/stty.sh`

**Purpose**
- Main broad-spectrum `stty` functional test: option parsing, reversible toggles, validation ordering, output wrapping, numeric speed parsing.

**Important symbols/configuration**
- Requires: controlling TTY, trap names, and `strace` ioctl support (`require_strace_ ioctl`).
- Saves/restores full state via `stty --save`.
- Regression checks:
  - `stty erase -` historical segfault.
  - `drain`/`-drain` modes.
  - invalid `-F` usage must fail.
- Dynamic boolean option sweep from `stty -a` with explicit skip list for known kernel/libc/platform failures (`parenb`, `parodd`, `cmspar`, `cstopb`, `crtscts`, `cdtrdsr`, `icanon`, `extproc`, and reversible skip for `cread`).
- Validation-before-device-access check:
  - compares ioctl counts from `stty --version` vs invalid option under `strace`.
- Output-wrap check:
  - for widths 80..90, verifies `stty -a` max line length `<= COLUMNS`.
- Numeric speed acceptance/rounding checks for varied formatting (`+`, decimals, trailing dot, whitespace).

**Dependencies**
- `strace`, `wc`, `seq`, shell text tools.
- Platform-specific TTY option support discovered at runtime.

**Integration role**
- Core regression anchor for `stty`; combines parser correctness, platform robustness, and UX-level output guarantees.

**Risks**
- Heavily environment-dependent; many branches exist to avoid known false positives.
- `strace`-based assertions may vary with tracing behavior differences.

**Study notes**
- Exemplifies defensive portability testing: dynamic discovery + targeted skips + historical bug annotations.
- Good reference for balancing strictness with cross-platform survivability in CLI tests.

