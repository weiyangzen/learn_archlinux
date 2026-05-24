# Research: sources/base-system/shadow/tests/grouptools/groupmod/25_groupmod_change_gid_change_primary_group_error_locked_passwd/data/groupmod.err

Source group: `group-006255-9ea4bbf86ef7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/25_groupmod_change_gid_change_primary_group_error_locked_passwd/data/groupmod.err`

- **Purpose**: Golden stderr fixture for a negative `groupmod` test case where changing GID/primary group fails because passwd locking cannot be acquired.
- **Important symbols/configuration**:
  - `existing lock file /etc/passwd.lock without a PID`
  - `cannot lock /etc/passwd; try again later.`
  - Implies lock-file validation logic distinguishes malformed/stale lock state (lock file exists but no PID metadata).
- **Dependencies**:
  - `groupmod` error-reporting path in Shadow’s group tools.
  - Filesystem/state dependency on `/etc/passwd.lock` and `/etc/passwd`.
  - Test harness likely performs exact stderr comparison against this file.
- **Integration role**:
  - Verifies safe-fail behavior: operation aborts before passwd-related mutation when lock state is invalid/unusable.
  - Confirms user-facing diagnostics include both root cause (bad lock file) and actionable retry guidance.
- **Risks**:
  - **Brittleness**: Exact string matching can break with minor wording/punctuation changes.
  - **Locale sensitivity**: Non-C locale output would differ.
  - **Environment coupling**: Test correctness depends on deterministic lock-file setup/cleanup.
- **Study notes**:
  - This fixture captures a two-step diagnostic pattern: detect malformed lock, then report lock acquisition failure.
  - Useful for tracing lock-handling regressions in account database update paths.

