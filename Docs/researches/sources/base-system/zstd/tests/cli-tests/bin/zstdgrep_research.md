# Research: sources/base-system/zstd/tests/cli-tests/bin/zstdgrep

Source group: `group-009611-6fb44747e4f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/bin/cmp_size`
- **Purpose**: Test helper to compare two file sizes using a selected numeric operator (`-eq/-ne/-lt/-le/-gt/-ge`) without printing raw sizes.
- **Important symbols/config**: `usage()`, `help()`, positional args `$1` (operator), `$2/$3` (files), `size1/size2` from `wc -c`.
- **Dependencies**: POSIX `sh`, `test`, `wc`, `printf`.
- **Integration role**: Used by CLI tests as a quiet assertion primitive for output-size expectations.
- **Risks**: Unquoted `$2/$3` and `$@`-style patterns are avoided here but file args are still unquoted in `test -f` and redirections; paths with spaces/globs can misbehave. No explicit default case if operator is invalid (falls through with shell `case` exit status behavior).
- **Study notes**: `set -e` means any failed comparison intentionally fails the script/test step.

### `sources/base-system/zstd/tests/cli-tests/bin/datagen`
- **Purpose**: Thin wrapper to execute the configured data generator binary.
- **Important symbols/config**: `DATAGEN_BIN` environment variable; forwards CLI args as `$@`.
- **Dependencies**: External executable pointed to by `DATAGEN_BIN`.
- **Integration role**: Decouples tests from hardcoded datagen path, enabling injected tool location.
- **Risks**: No validation that `DATAGEN_BIN` is set/executable; unquoted `$@` may split args unexpectedly.
- **Study notes**: Very minimal by design; all behavior delegated upstream.

### `sources/base-system/zstd/tests/cli-tests/bin/die`
- **Purpose**: Standard test helper to print an error message to stderr and exit non-zero.
- **Important symbols/config**: Calls `println "${*}" 1>&2`; exits `1`.
- **Dependencies**: `println` helper must be resolvable on `PATH`.
- **Integration role**: Common failure path for test scripts to produce consistent diagnostics.
- **Risks**: Relies on external `println`; if missing/overridden, error formatting breaks.
- **Study notes**: Uses `"${*}"` to merge args into one message string.

### `sources/base-system/zstd/tests/cli-tests/bin/println`
- **Purpose**: Small printf-based line printer with `%b` escape interpretation.
- **Important symbols/config**: `printf '%b\n' "${*}"`.
- **Dependencies**: POSIX `printf`.
- **Integration role**: Shared output utility for test scripts (`die` and likely others).
- **Risks**: `%b` interprets backslash escapes, so message content may be transformed.
- **Study notes**: `"${*}"` joins arguments into one space-separated string.

### `sources/base-system/zstd/tests/cli-tests/bin/unzstd`
- **Purpose**: Wrapper that dispatches to a symlinked zstd-family binary based on script basename.
- **Important symbols/config**: `zstdname=$(basename $0)`, `ZSTD_SYMLINK_DIR`, optional `EXEC_PREFIX`.
- **Dependencies**: `basename`, executable at `"$ZSTD_SYMLINK_DIR/$zstdname"`, optional prefix command/tooling.
- **Integration role**: Lets tests invoke `unzstd` command name while controlling actual binary location and execution wrapper.
- **Risks**: Unquoted `$0`/`$@`/`$EXEC_PREFIX` can break with whitespace/special chars; no existence checks for target binary.
- **Study notes**: Same dispatch pattern appears across multiple wrapper commands.

### `sources/base-system/zstd/tests/cli-tests/bin/zstd`
- **Purpose**: Same dispatch wrapper pattern for `zstd` command.
- **Important symbols/config**: `basename $0`, `ZSTD_SYMLINK_DIR`, `EXEC_PREFIX`.
- **Dependencies**: Same as `unzstd`.
- **Integration role**: Central indirection layer so tests can bind `zstd` invocation to test-built binaries or prefixed runners.
- **Risks**: Same quoting/validation gaps as sibling wrappers.
- **Study notes**: Behavior parity with `unzstd`/`zstdcat` is intentional for consistent test command routing.

### `sources/base-system/zstd/tests/cli-tests/bin/zstdcat`
- **Purpose**: Same wrapper pattern for `zstdcat`.
- **Important symbols/config**: `zstdname`, `ZSTD_SYMLINK_DIR`, optional `EXEC_PREFIX`.
- **Dependencies**: Same wrapper runtime dependencies.
- **Integration role**: Ensures `zstdcat` name resolves to test-controlled binary path.
- **Risks**: Same unquoted argument/prefix handling and missing target checks.
- **Study notes**: Likely supports testing command-name-specific behavior via one underlying binary/symlink set.

### `sources/base-system/zstd/tests/cli-tests/bin/zstdgrep`
- **Purpose**: Thin wrapper for configured `zstdgrep` binary.
- **Important symbols/config**: `ZSTDGREP_BIN`; forwards args.
- **Dependencies**: External executable in `ZSTDGREP_BIN`.
- **Integration role**: Allows test harness to swap/point `zstdgrep` implementation.
- **Risks**: No guard for unset/non-executable variable; unquoted `$@`.
- **Study notes**: Simpler than basename-dispatch wrappers because target is explicit env var.

### `sources/base-system/zstd/tests/cli-tests/bin/zstdless`
- **Purpose**: Thin wrapper for configured `zstdless` binary.
- **Important symbols/config**: `ZSTDLESS_BIN`; forwards args.
- **Dependencies**: External executable in `ZSTDLESS_BIN`.
- **Integration role**: Same as `zstdgrep`, but for pager-related CLI tests.
- **Risks**: Same missing validation and unquoted arg forwarding.
- **Study notes**: Keeps tests environment-driven rather than path-hardcoded.

