# Research: sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/usermod.test

Source group: `group-007134-e9aa73283a67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config.txt`

**Purpose**  
Defines the baseline account/group topology for this test fixture before `usermod -W` is exercised with invalid input.

**Important symbols / configuration**  
- Declares `foo` with mixed membership/admin states across groups (`users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`).
- Explicitly includes split-brain cases:
  - membership only in `/etc/group` (`users`)
  - membership/admin only in `/etc/gshadow` (`tty`, `cdrom`)
- This setup stresses consistency-sensitive account tooling by using intentionally asymmetric group metadata.

**Dependencies**  
- Consumed indirectly by shared harness helpers (`change_config` from `../../common/config.sh`) that materialize fixture files under `/etc/*`.
- Paired with expected `config/etc/*` snapshots used later by `compare_file.pl`.

**Integration role**  
Acts as fixture input for the test case, ensuring post-failure assertions can detect any unintended mutation to passwd/group/shadow/gshadow/subid state.

**Risks**  
- If parser/fixture loader semantics change, these “only in /etc/group|/etc/gshadow” cases may be normalized, weakening test intent.
- Human-readable fixture format is sensitive to parser expectations (wording/order).

**Study notes**  
- The scenario is less about subid content itself and more about guaranteeing no side effects across identity databases after `-W` parse failure.


### `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/usermod.test`

**Purpose**  
Regression test verifying `usermod -W` rejects an invalid range (`100000-110000a`) and exits with status `3` without changing system account/subid files.

**Important symbols / configuration**  
- `set -e`: fail-fast shell behavior.
- Harness lifecycle:
  - `save_config` → `change_config` → `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on any exit path.
- Core assertion path:
  - `usermod -W ... 2>tmp/usermod.err && exit 1 || status=$?`
  - `test "$status" = "3"` checks canonical parse-error exit code.
  - `diff -au data/usermod.err tmp/usermod.err` checks exact error text.
- Integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.

**Dependencies**  
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- External tools: `usermod`, `diff`, Perl comparator script.
- Expected-output file: `data/usermod.err`.
- Requires writable test environment that can stage/compare `/etc/*` safely (likely namespaced/chrooted by harness).

**Integration role**  
Part of Shadow’s subids test suite for option `-W`; specifically guards input-validation behavior and non-modification guarantees on failure.

**Risks**  
- Exit code `3` and stderr text are strict contracts; upstream behavior/message wording changes can cause brittle failures.
- Reliance on `/etc/*` comparisons assumes deterministic file ordering/formatting.
- `set -e` plus compound command logic is correct here but can be fragile if edited without care.

**Study notes**  
- This is a negative-path, side-effect safety test: parse failure correctness + state immutability are both first-class assertions.
- The fixture validates both authentication files and subordinate ID files, reflecting cross-database safety expectations for `usermod`.

