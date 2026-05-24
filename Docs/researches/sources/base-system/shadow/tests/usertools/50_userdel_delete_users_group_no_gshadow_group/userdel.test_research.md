# Research: sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/userdel.test

Source group: `group-007506-99cc1c8a00ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config.txt`

**Purpose**
- Declares the fixture scenario for this test case: user `foo` is in `users` via `/etc/group`, and there is no corresponding membership state in `/etc/gshadow`.

**Important symbols/configuration**
- `user foo`
- `group users`
- Condition is explicitly “according to `/etc/group` only,” which encodes the missing-`gshadow` edge case.

**Dependencies**
- Consumed by the surrounding shadow test harness (exact parser not shown in provided snippet).
- Relies on test setup tooling to materialize account/group state from this declaration.

**Integration role**
- Provides the precondition that drives the `userdel` behavior check in the paired `userdel.test`.

**Risks**
- Semantics are terse; if fixture parser expectations change, this text could be misread or ignored.
- Test correctness depends on ensuring `/etc/gshadow` truly lacks the related group entry before execution.

**Study notes**
- This file is scenario metadata, not executable logic.
- The key research point is the intentional desynchronization between `/etc/group` and `/etc/gshadow`.

---

## FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/userdel.test`

**Purpose**
- Verifies `userdel foo` removes the user and user group state correctly even when the group is absent from `gshadow`.

**Important symbols/configuration**
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: structured test lifecycle logging.
- `save_config`, `change_config`, `restore_config`: fixture state management.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup + failure logging on exit unless cleared.
- Assertions via `../../common/compare_file.pl` against:
  - `data/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared shell libs: `../../common/config.sh`, `../../common/log.sh`.
- Perl comparator: `../../common/compare_file.pl`.
- External system tool: `userdel`.
- Expected-state fixtures under local `data/` and `config/etc/`.

**Integration role**
- Part of shadow’s usertools regression suite, targeting an edge condition around group cleanup when `gshadow` lacks matching data.
- Ensures consistent account database mutations across passwd/group/shadow/gshadow after deletion.

**Risks**
- Executes `userdel` against `/etc/*` paths, so safe operation depends entirely on isolated test environment/chroot/container.
- Strict file equality checks can fail on benign formatting/order differences if comparator is not normalization-aware.
- `trap ... 0` (EXIT) is portable but can obscure whether failure came from setup, command execution, or comparison unless logs are detailed.

**Study notes**
- Test pattern is “arrange via config scripts, act with one command, assert full-file snapshots.”
- Notable expectation: `gshadow` should remain aligned with `config/etc/gshadow` baseline, confirming no erroneous mutation when group entry is absent there.

