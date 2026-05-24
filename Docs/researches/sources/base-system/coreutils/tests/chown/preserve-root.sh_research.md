# Research: sources/base-system/coreutils/tests/chown/preserve-root.sh

Source group: `group-001175-ce13a45339c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/chown/basic.sh`
- **Purpose**: Validates core `chown` behaviors around `--from`, verbose diagnostics, numeric owner/group parsing (including octal-like `010`), missing-file errors, and symlink handling with `--no-dereference`.
- **Important symbols/config**: `require_root_` (must run as root), `path_prepend_ ./src` (test built `chown`), `returns_`, `compare`, `framework_failure_`, `fail`.
- **Dependencies**: Shell utilities `touch`, `ls -n`, `id`, `ln`, plus test harness from `tests/init.sh`.
- **Integration role**: Regression coverage for ownership-change logic and emitted messages; protects CLI contract for both success/no-op verbose output and failure output.
- **Risks/fragility**: 
  - Relies on `ls` field positions (`$3:$4`) and stable numeric display.
  - Diagnostic expectations are string-exact and can break with message wording changes.
  - Root-only execution limits coverage in unprivileged CI.
- **Study notes**: Captures subtle behavior that `--from` no-op still prints “retained as <name>”, and that symlink-owner changes are isolated from referent with `--no-dereference`.

## `sources/base-system/coreutils/tests/chown/deref.sh`
- **Purpose**: Regression test for historical bug where `chown --dereference` incorrectly succeeded on dangling symlinks.
- **Important symbols/config**: Creates dangling link `dangle`; derives current file owner (`ls -ldo`); expects failure and specific stderr prefix after stripping trailing system error text.
- **Dependencies**: `ln`, `ls`, `sed`, harness helpers `compare`, `framework_failure_`.
- **Integration role**: Ensures dereference semantics reject non-resolvable symlinks and report deterministic top-level error text.
- **Risks/fragility**:
  - Depends on `ls -ldo` output shape and owner field position.
  - Error normalization via `sed 's/: [^:]*$//'` assumes one trailing `: reason` segment.
- **Study notes**: Useful example of making stderr checks portable by trimming OS-specific strerror suffixes.

## `sources/base-system/coreutils/tests/chown/preserve-root.sh`
- **Purpose**: Verifies recursive `--preserve-root` failsafe for `chown`, `chgrp`, `chmod`, including traversal cases through symlink-to-root and option combinations (`-RHh` vs `-RLh`).
- **Important symbols/config**: `skip_if_root_` (runs non-root), conditional `id_g` handling for macOS `nogroup`, expected transcript assembled with optional `chgrp` block.
- **Dependencies**: `id`, `mkdir`, `ln`, `chown/chgrp/chmod`, harness `compare`.
- **Integration role**: Cross-command safety regression for root-protection logic shared by recursive file tree operations.
- **Risks/fragility**:
  - String-exact diagnostics; wording/quoting changes will fail test.
  - Platform-specific group behavior handled, but still sensitive to OS differences in identity/group tools.
  - Executes commands against `/` (intentionally blocked), so correctness depends on failsafe triggering early.
- **Study notes**: Demonstrates nuanced link traversal policy: symlink encountered during recursion (`-RHh`) is allowed, command-line symlink resolution path (`-RLh`) must trigger preserve-root protection if equivalent to `/`.

## `sources/base-system/coreutils/tests/chown/separator.sh`
- **Purpose**: Validates owner/group spec parsing with separators (`:`, `.`), numeric and name forms, and empty owner/group components.
- **Important symbols/config**: Captures `id -u/-un/-g/-gn`; uniqueness gate using `getent group`; FreeBSD 6 name-character skip logic; looped matrix of `u/g/sep` combinations.
- **Dependencies**: `id`, `getent`, `grep`, `wc`, `tr`, host OS variable (`$host_os`) from harness.
- **Integration role**: Parser compatibility/regression coverage for historical `chown USER:GROUP FILE` syntax variants across platforms.
- **Risks/fragility**:
  - Assumes `getent group` availability and expected format.
  - Behavior for `.` separator is compatibility-sensitive and may vary across libc/platform policy.
  - Locale/NSS configuration can affect group uniqueness checks and cause skips.
- **Study notes**: Includes targeted skip strategy for known environment pathologies (duplicate group names, FreeBSD `getgrnam` limitation), making this test partly an environment-sanity filter plus parser test.

