# Research: sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/usermod.test

Source group: `group-007382-6716eb88c370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/config.txt`

**Purpose**
- Defines the test account/group topology used by the `usermod` scenario, including intentionally inconsistent membership across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- `user foo` memberships:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal member
  - `disk` admin only
  - `fax` admin + member
  - `cdrom` admin + member, only in `/etc/gshadow`
- This matrix exercises both member/admin fields and split-brain group DB states.

**Dependencies**
- Consumed by `change_config` flow from shared test harness (`../../common/config.sh`), which materializes `/etc/{passwd,group,shadow,gshadow}` fixtures.

**Integration role**
- Provides preconditions so `usermod -G ... foo` runs against a realistic mixed state, verifying failure behavior does not corrupt any auth DB file.

**Risks**
- Heavy reliance on cross-file inconsistency as a fixture; fragile if harness normalization changes.
- Ambiguity in exact parser behavior for “only in group/gshadow” depends on underlying tool semantics.

**Study notes**
- Good fixture for validating transactional safety under malformed/partial group metadata.
- Useful to compare with sibling tests for unknown *named* groups vs unknown *numeric* groups.

---

## FILE: `sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/usermod.test`

**Purpose**
- Verifies `usermod` fails when supplementary groups include an unknown numeric GID (`4242`) and leaves account databases unchanged.

**Important symbols / configuration**
- Command under test: `usermod -G bin,4242,daemon foo`.
- Expected exit status: `6` (`test "$status" = "6"`).
- Expected stderr compared with golden file: `diff -au data/usermod.err tmp/usermod.err`.
- Integrity checks after failure:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - same for `group`, `shadow`, `gshadow`.

**Dependencies**
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Harness functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Perl comparator: `../../common/compare_file.pl`.
- Golden stderr fixture: `data/usermod.err`.

**Integration role**
- Part of `shadow` usertools regression suite ensuring `usermod` error handling is strict for unknown numeric groups and is non-destructive (transaction/rollback property).

**Risks**
- Exit code `6` is hard-coded; will fail if upstream code-to-error mapping changes.
- String-level stderr diff is locale/message-text sensitive.
- Uses `/etc/*` paths directly in test environment; requires strong harness isolation.

**Study notes**
- `trap ... restore_config` on exit ensures cleanup even on failure; success path disables trap with `trap '' 0`.
- Pattern `cmd && exit 1 || status=$?` explicitly asserts failure path and captures status.
- Test validates both behavior (error) and side-effect safety (no file mutation), which is the key invariant.

