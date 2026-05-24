# Research: sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/data/groupadd.err

Source group: `group-006045-727c959d5d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/09_groupadd_locked_gshadow/data/groupadd.err`

- **Purpose**
  - Golden stderr fixture for a `groupadd` test case where `gshadow` is locked by a stale lock file (`/etc/gshadow.lock`) that has no PID.
  - Verifies expected user-facing diagnostics and failure path behavior.

- **Important symbols / configuration**
  - Error lines (exact text-sensitive fixture):
    - `groupadd: existing lock file /etc/gshadow.lock without a PID`
    - `groupadd: cannot lock /etc/gshadow; try again later.`
  - Implies test setup creates a lock-file state specifically missing PID metadata.

- **Dependencies**
  - Consumed by the shadow test harness for `groupadd` (likely stderr comparison).
  - Coupled to:
    - lock-file handling implementation in `groupadd`/shared locking code
    - message catalog/string constants (if localization is disabled or forced to C locale in tests).

- **Integration role**
  - Acts as expected-output data for regression coverage of lock contention/stale-lock detection in group database updates.
  - Ensures failures are explicit and ordered (stale-lock warning followed by lock refusal).

- **Risks**
  - Brittle to wording/punctuation/order changes in error messages.
  - Locale differences can break matching if tests are not locale-pinned.
  - Path hardcoding (`/etc/gshadow*`) assumes standard system locations.

- **Study notes**
  - Check corresponding test driver to confirm matching mode (exact/full vs substring).
  - Review adjacent `groupadd_locked_gshadow` fixtures for setup/teardown logic and expected exit code.
  - If refactoring diagnostics, update this fixture and any locale assumptions together.

