# Research: sources/base-system/coreutils/tests/test/test-file.sh

Source group: `group-001229-ed877f365989`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/test/test-N.sh`

- **Purpose**: Validates `test -N file` behavior (true when file modified since last read, false otherwise) using controlled atime/mtime transitions.
- **Important symbols/configuration**:
  - `stat_test_N()`: helper deriving `mtime`/`atime` via `stat -c '%.Y'` and `stat -c '%.X'`, then infers whether mtime is newest.
  - `path_prepend_ ./src`: forces testing the just-built `test` binary.
  - `print_ver_ test stat`: records tool versions for reproducibility.
  - `returns_ 1 ...` and `fail`: expected-exit assertions and aggregate failure flag.
- **Dependencies**:
  - Test harness from `tests/init.sh` (`framework_failure_`, `returns_`, `Exit`).
  - External tools: `stat`, `touch`, `sort`, `tail`, shell builtins.
- **Integration role**: Regression coverage for timestamp semantics and filesystem-time interactions in coreutils `test`.
- **Risks**:
  - atime behavior varies by mount options (`noatime`/`relatime`), so runtime guards (`if stat_test_N ...`) are critical.
  - Timestamp resolution differences can cause edge instability on coarse filesystems.
- **Study notes**:
  - The script conditionally checks assertions only when observed atime/mtime transitions are meaningful on current FS.
  - Sequence intentionally tests fresh file, old atime, older mtime, then content rewrite.

---

## `sources/base-system/coreutils/tests/test/test-diag.pl`

- **Purpose**: Confirms diagnostic text and exit code for a specific parse error case in `test`.
- **Important symbols/configuration**:
  - `@ENV{LANGUAGE, LANG, LC_ALL} = 'C'`: pins English diagnostics.
  - `@Tests`: single case for `-o arg` expecting `ERR` and `EXIT => 2`.
  - `ERR_SUBST`: normalizes leading path/prefix before matching error text.
- **Dependencies**:
  - Perl test infrastructure function `run_tests(...)` (defined elsewhere in harness).
  - Environment flags: `DEBUG`, `VERBOSE`.
- **Integration role**: Guards CLI UX and parser error formatting (newline-presence regression noted in comment).
- **Risks**:
  - Message-string assertions are brittle if wording changes intentionally.
  - Depends on harness substitution correctness for portability of prefix stripping.
- **Study notes**:
  - Focus is narrow and intentional: one historically regressed diagnostic contract.

---

## `sources/base-system/coreutils/tests/test/test-file.sh`

- **Purpose**: Exercises file-related predicates/operators of `test`: type/access checks, `-nt`, `-ot`, and `-ef` across missing paths, regular files, symlinks, and hardlinks.
- **Important symbols/configuration**:
  - Permission gate: `chmod 0 file` then `cat file && skip_ ...` to skip platforms where mode bits do not restrict access as expected.
  - Time setup: fixed datetimes (`t1`, `t2`) for deterministic `-nt`/`-ot`.
  - `returns_ 1 ...`: explicit false-case assertions.
- **Dependencies**:
  - Harness in `tests/init.sh`.
  - External tools: `touch`, `chmod`, `cat`, `ln`.
- **Integration role**: Broad filesystem predicate conformance test for `test` utility behavior and corner cases.
- **Risks**:
  - Platform/filesystem differences in permission and link semantics may alter expectations; skip/conditional hardlink block mitigates this.
  - Date parsing for `touch -d` assumes compatible GNU semantics.
- **Study notes**:
  - Includes nuanced POSIX-ish behavior for missing files with `-nt`/`-ot` (one side missing can still yield true depending on operator side).
  - `-ef` checks inode identity semantics across link types.

---

## `sources/base-system/coreutils/tests/test/test.pl`

- **Purpose**: Main behavioral test matrix for `test`, covering string tests, logical operators, integer comparisons, terminal tests, parentheses parsing, and collation operators.
- **Important symbols/configuration**:
  - `getlimits()`: supplies overflow/underflow boundary strings used in numeric tests.
  - `digest_test($t)`: normalizes per-test structure into flags, expected exit, metadata.
  - `add_inverse_op_tests($tests)`: auto-generates inverse comparison cases (`eq↔ne`, `lt↔ge`, `gt↔le`) and flips expected result.
  - `add_pn_tests($tests)`: auto-generates negated/parenthesized variants (`N-`, `P-`, `NP-`, `NNP-`) with exceptions via `%not_N`, `%not_P`.
  - Locale pinned to `C` for deterministic messages/collation.
- **Dependencies**:
  - Harness functions: `run_tests`, `getlimits` (external to this file).
  - Perl runtime with strict mode.
- **Integration role**: Central combinatorial regression suite for parser + evaluator logic of `test`; provides high coverage via generated variants rather than only hand-authored cases.
- **Risks**:
  - Generator logic can mask mistakes if transformation assumptions are wrong (e.g., name/op pattern matching via regex).
  - Exit-code-sensitive tests (`2` for syntax/invalid integer) rely on stable error-classification semantics.
  - Collation tests may still vary if locale pinning is bypassed externally.
- **Study notes**:
  - Data-driven style makes extension straightforward: add base cases and let generators expand coverage.
  - Special-case exclusions (`%not_N`, `%not_P`) document known parser edge interactions where automatic transforms are invalid.

