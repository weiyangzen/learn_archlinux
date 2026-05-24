# Research: sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/data/groupdel.err

Source group: `group-006144-a50392f0f918`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupdel/07_groupdel_delete_group_error_locked_gshadow/data/groupdel.err`

### Purpose
Golden stderr fixture for a `groupdel` negative test case: deleting a group should fail when `/etc/gshadow` is considered locked due to a stale lock file (`/etc/gshadow.lock`) that has no PID.

### Important symbols / configuration
- Error line 1: `existing lock file /etc/gshadow.lock without a PID`
- Error line 2: `cannot lock /etc/gshadow; try again later.`
- Implies test configuration where lock acquisition checks lock-file validity and treats missing PID as lock conflict/error, not auto-recover.

### Dependencies
- Consumed by test harness comparing actual stderr output vs expected file contents.
- Coupled to `groupdel` message text from Shadow’s lock-handling path (likely i18n-sensitive if locale is not forced).

### Integration role
- Verifies correct user-facing diagnostics and failure mode for lock contention/stale lock conditions in `groupdel`.
- Part of regression coverage for safe serialization of writes to `gshadow`.

### Risks
- Brittle exact-string matching: wording changes, punctuation changes, or localization can break test without behavioral regression.
- Path hardcoding (`/etc/gshadow*`) assumes canonical system paths; alternate build/runtime configs may diverge.

### Study notes
- Check the corresponding test driver to confirm locale is pinned (e.g., `LC_ALL=C`) to keep message matching stable.
- Compare with other lock-related fixtures (`groupadd`, `groupmod`, passwd/shadow tools) to ensure consistency of lock error semantics.
- If lock behavior is changed to recover stale locks, this fixture and test expectation will need updates.

