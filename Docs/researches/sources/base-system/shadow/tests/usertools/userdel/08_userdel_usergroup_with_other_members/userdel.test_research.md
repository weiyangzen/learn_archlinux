# Research: sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/userdel.test

Source group: `group-008005-1492b3420754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config.txt`

- **Purpose**: Describes the fixture scenario for the test case: user `foo` exists, and group membership in `users` is represented via `/etc/group` only.
- **Important symbols/config**:
  - `user foo`
  - `group users`
  - Constraint: membership source is `/etc/group` (not implied via other NSS backends in this fixture text).
- **Dependencies**: Consumed indirectly by test harness setup (`change_config` from shared scripts likely reads this config and prepares `/etc/{passwd,group,shadow,gshadow}` test state).
- **Integration role**: Defines initial state for validating `userdel` behavior when the user’s primary/usergroup has additional members.
- **Risks/edge cases**:
  - Very terse config can hide assumptions (UID/GID mapping, primary group, supplementary groups).
  - If NSS differs from pure file-based lookup, test intent may not fully hold.
- **Study notes**: Treat this file as declarative fixture metadata; pair it with expected `data/*` files and `change_config` implementation to understand exact account/group topology.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/userdel.test`

- **Purpose**: End-to-end regression test ensuring `userdel foo` removes user entries but **does not remove the user’s group** when that group still has other members.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared test harness utilities.
  - `save_config` / `restore_config` / `change_config`: snapshot, mutate, and restore system account DB files.
  - `trap '... restore_config' 0`: cleanup and failure logging on exit.
  - `userdel foo 2>tmp/userdel.out`: captures stderr for deterministic comparison.
  - `diff -au data/userdel.out tmp/userdel.out`: validates expected stderr output.
  - `compare_file.pl data/{passwd,group,shadow,gshadow} /etc/{...}`: validates final system files exactly match expected golden outputs.
- **Dependencies**:
  - Runtime tools: `sh`, `userdel`, `diff`, `cat`, `rm`.
  - Test infra: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
  - Fixture artifacts: `data/userdel.out`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
- **Integration role**: Part of `shadow` usertools test matrix for `userdel`; checks account and group database consistency across all four core auth files after deletion.
- **Risks/edge cases**:
  - Log text says “Check the usage message...” though it compares `userdel` stderr; wording may be misleading if output is not usage text.
  - Strict file equality can be brittle if tool output formatting/order changes across versions.
  - Relies on file-backed local account DB; non-standard NSS/PAM environments may not reflect behavior.
- **Study notes**:
  - Key assertion is in expected `data/group`: group should persist with remaining members.
  - To deepen analysis, inspect `data/*` snapshots and `change_config` to confirm whether `foo` is primary group owner vs supplementary member and how “other members” are encoded.

