# Research: sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/pwunconv.test

Source group: `group-005084-b70ffd29e6b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/config.txt`

**Purpose**
- Test fixture description for account/group topology used by this `pwunconv` test case.
- Documents intended initial state, including passwords and asymmetric group membership/admin entries across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- Comments define expected credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Declarative user/group lines for `foo`:
  - Member only in `/etc/group`: `users`
  - Member only in `/etc/gshadow`: `tty`
  - Regular member: `floppy`
  - Group admin only: `disk`
  - Admin + member: `fax`
  - Admin + member only in `/etc/gshadow`: `cdrom`

**Dependencies**
- Consumed indirectly by test harness helper(s) (likely via `change_config`) that materialize `config/etc/*` files.
- Depends on shared test framework conventions for parsing this text format.

**Integration role**
- Provides non-trivial group/shadow edge cases so the test can verify `pwunconv` usage-path behavior does not mutate account/group databases even with complex data present.

**Risks**
- Format is free-text and parser-sensitive; wording/order changes could break fixture generation.
- Asymmetric membership definitions may be misunderstood by future maintainers without parser documentation.

**Study notes**
- This file is metadata, not executable logic.
- The “only in …” annotations indicate deliberate divergence between group databases to stress conversion-tool safety.

---

## `sources/base-system/shadow/tests/convtools/20_pwunconv_usage_option/pwunconv.test`

**Purpose**
- Negative-path test: verifies `pwunconv` with invalid option (`-Z`) prints usage, exits with status `2`, and leaves system account files unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config` and `trap ... 0`: snapshot + guaranteed cleanup on exit/failure.
- `change_config`: applies fixture state before execution.
- Captures stderr to `tmp/usage.out`.
- Asserts:
  - exit status is `2`
  - usage output exactly matches `data/usage.out` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` match fixture copies using `../../common/compare_file.pl`.

**Dependencies**
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- External command under test: `pwunconv`.
- Expected output file: `data/usage.out`.
- Writable `tmp/` directory.

**Integration role**
- Part of shadow “convtools” regression coverage, specifically guarding CLI contract and non-destructive behavior on argument errors.

**Risks**
- Exact output diff is brittle across locale/version/formatting changes.
- Hard-coded expected status (`2`) assumes stable error-code semantics.
- Test touches real `/etc/*` within harness context; correctness relies on robust save/restore isolation.

**Study notes**
- `pwunconv -Z 2>tmp/usage.out && exit 1 || { status=$?; }` is intentional:
  - if command unexpectedly succeeds, test fails immediately;
  - otherwise captures failing exit code for assertion.
- Final explicit `trap '' 0` avoids duplicate cleanup after successful manual restore.

