# Research: sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/config.txt

Source group: `group-005022-168255f117f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/config.txt`

**Purpose**
- Human-readable scenario description for a `pwck` regression test: users have shadow entries, but `/etc/passwd` password field is not `x` for at least one account condition being tested.

**Important symbols / configuration**
- Comments define expected credentials context:
  - “root password: `rootF00barbaz`”
  - “myuser password: `myuserF00barbaz`”
- Group membership/admin notes for user `foo` include asymmetric definitions across `/etc/group` and `/etc/gshadow` (e.g., only in one file for some groups), indicating intentionally irregular but controlled fixture data.

**Dependencies**
- Indirect dependency on fixture files under `config/etc/*` used by the test script; this text documents those fixtures rather than enforcing behavior itself.

**Integration role**
- Acts as test metadata for maintainers to understand why the fixture is shaped this way and what edge relationships (group vs gshadow presence) are expected during `pwck` validation runs.

**Risks**
- Descriptive only; can drift from actual fixture content without failing CI.
- Password comments may be misread as active credentials if copied outside test context.

**Study notes**
- Treat this as intent documentation for fixture semantics, not executable config.
- Cross-file group asymmetry is likely deliberate to exercise checker robustness alongside the passwd/shadow mismatch case.

---

## `sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/pwck.test`

**Purpose**
- End-to-end test ensuring `pwck -r` detects accounts where `/etc/passwd` password field should be `x` because a shadow entry exists.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` to guarantee cleanup.
- Core assertions:
  - `pwck -r >tmp/pwck.out && exit 1 || { status=$?; }` expects non-zero exit.
  - `test "$status" = "2"` asserts exact return code.
  - `diff -au data/pwck.out tmp/pwck.out` asserts exact diagnostic output.
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged vs fixture copies.

**Dependencies**
- Runtime tools: `pwck`, `diff`, shell utilities.
- Project helpers: `config.sh`, `log.sh`, `compare_file.pl`.
- Expected-output fixture: `data/pwck.out`.
- Test fixture tree: `config/etc/*`.

**Integration role**
- Part of Shadow’s `cktools/pwck` suite; validates both detection behavior and non-modifying read-only check semantics (`-r` should report, not rewrite files).

**Risks**
- Exact-output diff is brittle across localization/version output wording changes.
- Assumes `pwck` exit code `2` is stable; upstream behavior changes can break test despite equivalent semantics.
- Uses real `/etc/*` paths after `change_config`; correctness relies on harness isolation/redirect logic in shared scripts.

**Study notes**
- The script intentionally treats successful `pwck -r` exit as test failure.
- Strong emphasis on invariants: report correctness plus no file mutation.
- To debug failures, first inspect `tmp/pwck.out` and helper behavior in `common/config.sh` for environment setup.

