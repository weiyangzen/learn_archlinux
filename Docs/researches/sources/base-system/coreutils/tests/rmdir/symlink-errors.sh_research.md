# Research: sources/base-system/coreutils/tests/rmdir/symlink-errors.sh

Source group: `group-001217-9f2f649f98e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/rmdir/fail-perm.sh`

**Purpose**
- Regression test for a historical `rmdir -p` exit-status bug: command emitted errors for unwritable parent but still exited `0` (fixed in coreutils 5.1.2).

**Important symbols / configuration**
- `. "${srcdir=.}/tests/init.sh"` loads test harness.
- `path_prepend_ ./src` ensures tested `rmdir` binary is from the build tree.
- `returns_ 1 rmdir -p d d/e/f` is the key assertion: must fail with status `1`.
- `chmod a-w d` creates the permission-denied condition.

**Dependencies**
- Coreutils test framework helpers: `framework_failure_`, `returns_`, `Exit`.
- POSIX shell utilities: `mkdir`, `chmod`.

**Integration role**
- Guards correctness of failure semantics when multiple `-p` operands are processed and one removal path hits EPERM/EACCES-like conditions.
- Prevents silent-success regressions in scripts that rely on exit status rather than stderr text.

**Risks**
- Permission behavior differs for privileged users or unusual filesystems; this test assumes non-privileged semantics.
- Diagnostics are discarded (`2>/dev/null`), so only exit code is validated.

**Study notes**
- This test is primarily about **status propagation**, not message quality.
- Multi-operand form (`d` and `d/e/f`) is deliberate to exercise aggregate operation logic.

---

## `sources/base-system/coreutils/tests/rmdir/ignore.sh`

**Purpose**
- Validates `--ignore-fail-on-non-empty` behavior: ignore non-empty-directory failures, but still fail for real errors (e.g., EPERM), with regressions documented for versions 6.11–8.31.

**Important symbols / configuration**
- `rmdir -p --ignore-fail-on-non-empty "$cwd/a/b/c"` checks parent-pruning while preserving non-empty sibling (`a/x`).
- `uid_is_privileged_` gates EPERM checks since root may bypass them.
- `returns_ 1 rmdir --ignore-fail-on-non-empty x/y` under unwritable parent verifies non-empty-ignore does not mask permission errors.
- `touch x/y/z` then `rmdir --ignore-fail-on-non-empty x/y` expects success-with-directory-retained semantics for non-empty case.
- Final unreadable-entry case (`chmod a-r x/y`) checks handling of unreadable contents.

**Dependencies**
- Test harness helpers: `framework_failure_`, `uid_is_privileged_`, `returns_`, `Exit`.
- Shell utilities: `mkdir`, `chmod`, `touch`, `rm`, `test`.

**Integration role**
- Encodes nuanced contract of `--ignore-fail-on-non-empty`: selective suppression only for ENOTEMPTY-like situations, not blanket success.
- Protects both exit code behavior and filesystem post-conditions.

**Risks**
- Permission/readability semantics vary by platform/ACL model; root behavior is explicitly excluded in sensitive checks.
- Test validates state via `test -d`; race-free in harness but still assumes local filesystem consistency.

**Study notes**
- Useful for understanding distinction between “ignored failure class” vs “hard failure class”.
- Historical comments identify two opposite regressions: false success and false failure.

---

## `sources/base-system/coreutils/tests/rmdir/symlink-errors.sh`

**Purpose**
- Ensures `rmdir` reports clear, consistent errors with symlink operands and path traversal through symlinks, including platform differences in `rmdir(2)` symlink-follow behavior.

**Important symbols / configuration**
- Test fixtures: directory symlink (`sl`), dangling symlink (`dl`), symlink to file (`fl`).
- `returns_ 1 rmdir fl/` expects `Not a directory`, preserving ENOTDIR semantics.
- `returns_ 1 rmdir -p sl/dir2` verifies `-p` error points at `sl` with accurate type diagnosis.
- Conditional block `if ! rmdir sl/ ...` activates checks for systems that do **not** follow symlink-with-slash.
- `new_error="... Symbolic link not followed"` standardizes expected messaging for `sl/` and `dl/`.

**Dependencies**
- Harness helpers: `framework_failure_`, `returns_`, `compare`, `Exit`.
- Shell utilities: `mkdir`, `ln -s`, `touch`, `printf`.

**Integration role**
- Acts as cross-platform conformance test for user-facing diagnostics, not just exit code.
- Prevents regressions in error normalization around trailing slash and symlink traversal edge cases.

**Risks**
- Error strings are asserted exactly; localization or wording changes can break test even if behavior is functionally acceptable.
- Branching by host behavior means coverage differs by platform (follow vs not-follow symlink semantics).

**Study notes**
- Demonstrates intentional divergence handling: one script supports both kernel/libc behaviors while enforcing clarity in each.
- Highlights consistency goals between `rmdir` and broader GNU tool error expectations.

---

## `sources/base-system/coreutils/tests/rmdir/t-slash.sh`

**Purpose**
- Regression test confirming `rmdir -p` accepts a trailing slash (`dir/`) and succeeds.

**Important symbols / configuration**
- Minimal setup: `mkdir dir`.
- Core assertion: `rmdir -p dir/` should succeed (`|| fail=1`).
- Historical note references pre-4.5.2 bug (“No such file or directory”).

**Dependencies**
- Harness helpers: `framework_failure_`, `Exit`.
- Shell utility: `mkdir`.

**Integration role**
- Protects path-normalization logic for trailing slash in recursive parent removal mode.

**Risks**
- Very narrow test: validates one simple success path, not mixed-path or symlink-slash edge cases.

**Study notes**
- Complements symlink/trailing-slash error tests by covering the “normal directory + slash” success baseline.

