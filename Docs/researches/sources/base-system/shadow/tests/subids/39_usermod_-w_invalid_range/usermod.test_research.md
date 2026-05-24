# Research: sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/usermod.test

Source group: `group-007130-ad4cf19550aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/config.txt`

**Purpose**
- Test fixture describing initial account/group topology for user `foo` across `/etc/group` and `/etc/gshadow`, including intentionally inconsistent membership/admin states.
- Supports a `usermod -w` negative test by ensuring realistic preconditions and edge-case group metadata exist before mutation is attempted.

**Important symbols / configuration**
- `user foo, in group users (only in /etc/group)`
- `user foo, in group tty (only in /etc/gshadow)`
- `user foo, in group floppy`
- `user foo, admin of group disk`
- `user foo, admin and member of group fax`
- `user foo, admin and member of group cdrom (only in /etc/gshadow)`
- Key characteristic: mixed presence between group databases (`/etc/group` vs `/etc/gshadow`), likely to validate no unintended reconciliation happens on failure paths.

**Dependencies**
- Consumed indirectly by test harness helpers (`change_config` from `../../common/config.sh`) that materialize these declarations into real `/etc/*` test files.
- Depends on parser semantics in the common test framework for these natural-language-like directives.

**Integration role**
- Baseline state input for the `39_usermod_-w_invalid_range` scenario.
- Enables post-failure invariance checks by giving a nontrivial initial system state to compare against.

**Risks**
- If directive grammar changes in common tooling, this fixture may silently misapply.
- Split-brain entries (“only in …”) can make failures harder to diagnose if other tests assume synchronized group/gshadow state.

**Study notes**
- Verify how `change_config` maps each directive into `/etc/group` and `/etc/gshadow`.
- Confirm whether this fixture also seeds `/etc/subuid` and `/etc/subgid`, or if those come from defaults elsewhere.

---

## FILE: `sources/base-system/shadow/tests/subids/39_usermod_-w_invalid_range/usermod.test`

**Purpose**
- Regression/negative test ensuring `usermod -w` rejects an invalid subordinate-ID range (`100000a-110000`) and exits with expected status without modifying account databases.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failure.
- `log_start`, `log_status`: structured test logging.
- `save_config` / `restore_config`: snapshot + rollback of system files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup and failure logging on exit.
- Command under test: `usermod -w 100000a-110000 foo`.
- Expected exit code: `3` (`test "$status" = "3"`).
- Error output oracle: `diff -au data/usermod.err tmp/usermod.err`.
- Invariance checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

**Dependencies**
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Utilities/binaries: `usermod`, `diff`, `cat`, `rm`, Perl script `../../common/compare_file.pl`.
- Fixture files: `config/etc/*` baselines and `data/usermod.err` expected stderr.

**Integration role**
- Part of `shadow` subids test suite, specifically case `39` for invalid `-w` range parsing.
- Validates both API behavior (return code + message) and transactional safety (no file mutations on parse failure).

**Risks**
- Exit code/message coupling is brittle across upstream localization or wording changes.
- Assumes exact stderr text and formatting; minor upstream changes can cause false negatives.
- Uses real `/etc/*` paths in test environment; relies heavily on harness isolation to avoid host contamination.

**Study notes**
- Confirm semantic meaning of exit code `3` in `usermod` for parse/usage errors.
- Check whether stderr matching should tolerate localization (current test appears strict).
- Review neighboring subids tests to map full `-w` validation matrix (invalid chars, bounds, overlaps, etc.).

