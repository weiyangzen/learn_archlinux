# Research: sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/usermod.test

Source group: `group-007350-ba44a91877c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config.txt`

**Purpose**
- Minimal fixture precondition for this test case: declares that user `foo` must already exist.

**Important symbols/configuration**
- `user foo exists`: consumed by the surrounding test framework (from `../../common/config.sh`) to prepare account state.

**Dependencies**
- Indirectly depends on the shadow test harness parser for `config.txt` directives.

**Integration role**
- Acts as environment contract so `usermod -m -d /home/foo2 foo` can run against a real account.

**Risks**
- If harness parsing changes or `foo` is not correctly provisioned, the test fails before validating `usermod` behavior.

**Study notes**
- This file is declarative, not executable; meaning comes entirely from shared test harness logic.

---

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/usermod.test`

**Purpose**
- End-to-end regression test ensuring `usermod -m -d` moves a user’s home directory and updates account databases correctly.

**Important symbols/configuration**
- `set -e`: abort on first command failure.
- `save_config` / `change_config` / `restore_config`: test harness lifecycle around `/etc/{passwd,group,shadow,gshadow}`.
- `trap '... restore_config; rm -rf /home/foo /home/foo2' 0`: cleanup + failure log on exit unless disarmed at success.
- Core action: `usermod -m -d /home/foo2 foo`.
- Validation artifacts:
  - `../../common/compare_file.pl` against expected `data/passwd` and `config/etc/{group,shadow,gshadow}`.
  - Filesystem checks: old home removed, new home exists.
  - Permission/content snapshot via `stat ... | sort` compared to `data/home_ls-a`.

**Dependencies**
- Test harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- System tools: `usermod`, `mkdir`, `chown`, `stat`, `diff`, `rm`, `sort`, `test`.
- Requires privilege and writable `/home`, `/etc` test-controlled state.

**Integration role**
- Covers `usermod` behavior across both identity DB updates and filesystem migration semantics.
- Complements lower-level unit tests by asserting real command behavior under harness-managed system state.

**Risks**
- Environment-coupled: assumes `/home/foo` and `/home/foo2` are safe to create/remove.
- Privilege-sensitive: likely requires root/capabilities.
- Potential brittleness from `stat` output formatting and locale-dependent sorting.
- `2>/dev/null` on dotfile stat can hide unexpected issues.

**Study notes**
- Good pattern for shadow integration tests: perform action, verify all account files, verify filesystem effects, and guarantee rollback via trap.
- Trap reset (`trap '' 0`) at end is key to avoiding false failure logging after successful cleanup.

