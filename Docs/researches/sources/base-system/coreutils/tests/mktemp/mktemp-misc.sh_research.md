# Research: sources/base-system/coreutils/tests/mktemp/mktemp-misc.sh

Source group: `group-001202-16d31e027f33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/mktemp/bad-unicode.sh`

**Purpose**
Validates `mktemp` behavior when paths/templates include invalid or non-decodable Unicode bytes across multiple locales (`C`, French, French UTF-8).

**Important symbols / configuration**
- `bad_unicode`: helper (from test framework) supplying problematic byte sequences.
- Locale loop: `LC_ALL` set per locale to exercise locale-sensitive handling.
- Cases covered:
  - bad bytes in `--suffix`
  - bad bytes in `--tmpdir` argument
  - bad bytes in `TMPDIR`
  - bad bytes in `-t` template prefix
- Uses `mktemp` for both file and directory creation (`-d` variants).

**Dependencies**
- `tests/init.sh` framework (`path_prepend_`, `print_ver_`, `skip_`, `Exit`).
- Shell/filesystem support for creating names with bad bytes (otherwise test is skipped).

**Integration role**
Acts as encoding/locale robustness coverage for `mktemp` path handling, complementing functional template tests.

**Risks**
- Environment-dependent skipping if shell/FS can’t represent bad bytes.
- Locale variables (`$LOCALE_FR`, `$LOCALE_FR_UTF8`) may be unset; coverage can narrow silently.

**Study notes**
Track this with locale and filename-encoding related regressions; it probes acceptance/creation paths more than diagnostic text quality.

---

### `sources/base-system/coreutils/tests/mktemp/mktemp-misc.sh`

**Purpose**
Covers specialized runtime behavior:
1. randomness should not rely only on ASLR
2. `mktemp` should tolerate `getrandom` unavailability.

**Important symbols / configuration**
- `uses_strace_` indicates dependency-gated use of `strace`.
- `mktemp_rand() { setarch -R mktemp -u X...; }` disables ASLR (`setarch -R`) and compares two outputs.
- `strace -e inject=getrandom:error=ENOSYS` simulates `getrandom` failure; `mktemp -u` should still succeed.

**Dependencies**
- `setarch`
- `strace` with syscall injection support
- test harness from `tests/init.sh`

**Integration role**
Exercises entropy/fallback paths that normal functional tests may miss; useful for portability and hardened environments.

**Risks**
- Probabilistic check may be flaky (acknowledged by long template).
- Tooling-dependent: behavior differs if `strace` injection unsupported; branch is conditional.

**Study notes**
Good reference for RNG-source assumptions and fallback design expectations in `mktemp`.

---

### `sources/base-system/coreutils/tests/mktemp/mktemp.pl`

**Purpose**
Main comprehensive behavioral test matrix for `mktemp` CLI semantics, template parsing, suffix rules, permission/mode guarantees, and error handling.

**Important symbols / configuration**
- `check_tmp($file, $file_or_dir)`: enforces type (`F`/`D`), owner perms (`0600` file, `0700` dir), readability/writability, then cleanup.
- Locale normalization: `LANGUAGE`, `LANG`, `LC_ALL` forced to `C` for stable expected messages.
- `@Tests`: declarative test table with fields like:
  - command/options
  - expected `OUT`/`ERR`/`EXIT`
  - `OUT_SUBST`/`ERR_SUBST` regex normalization for random suffixes
  - `PRE`/`POST` hooks for setup/validation/cleanup
  - `ENV` for per-test environment toggles (e.g., `TMPDIR`, `POSIXLY_CORRECT`)
- `run_tests(...)` executes the table via shared test framework.

**Dependencies**
- Perl runtime
- `run_tests` harness function (external framework)
- `mktemp` executable in path
- filesystem operations (`stat`, `mkdir`, `rmdir`, `unlink`)

**Integration role**
Primary regression suite for option interactions and edge cases:
- `-d`, `-u`/`--dry-run`, `-t`, `-p/--tmpdir`, `--suffix`
- invalid templates/suffixes
- POSIX mode behavior differences
- subdirectory and hidden-name templates
- bad `TMPDIR` and fallback/precedence behavior

**Risks**
- Heavy reliance on exact diagnostic strings in `C` locale; message wording changes can break tests.
- Some cases depend on option precedence semantics that are easy to regress during refactors.
- Broad cleanup logic must remain correct to avoid residue affecting neighboring tests.

**Study notes**
This file is the canonical spec-like map for `mktemp` user-visible behavior in coreutils tests.

---

### `sources/base-system/coreutils/tests/mktemp/write-error.sh`

**Purpose**
Ensures `mktemp` handles stdout write failures correctly and does not leave created artifacts behind.

**Important symbols / configuration**
- Preconditions: `/dev/full` must exist, be writable, and be a character device; otherwise skip.
- Executes:
  - `mktemp -p a/b > /dev/full`
  - `mktemp -p a/b -d > /dev/full`
  both expected to return exit code `1`.
- Post-check scans `a/b/*` to confirm no files/directories remain.

**Dependencies**
- `tests/init.sh` helpers (`returns_`, `skip_`, `framework_failure_`, `Exit`)
- `/dev/full` behavior from kernel/device layer
- filesystem globbing semantics in shell

**Integration role**
Covers failure-atomicity around output reporting: creation should be rolled back when printing generated name fails.

**Risks**
- Platform-specific availability/semantics of `/dev/full`; may skip on nonstandard systems.
- Relies on glob loop idiom; correctness depends on `test -e` guard (present).

**Study notes**
Useful when auditing error-path cleanup and “reporting failure after success” rollback logic in `mktemp`.

