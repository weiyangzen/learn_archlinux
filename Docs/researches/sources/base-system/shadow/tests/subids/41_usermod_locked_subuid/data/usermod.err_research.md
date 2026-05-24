# Research: sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/data/usermod.err

Source group: `group-007141-6b85744483b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/41_usermod_locked_subuid/data/usermod.err`

**Purpose**
- Captures expected stderr output for a Shadow test case where `usermod` encounters a stale subuid lock file (`/etc/subuid.lock`) that has no PID.
- Serves as a fixture for validating lock-handling behavior in `tests/subids/41_usermod_locked_subuid`.

**Important Symbols / Configuration**
- `usermod`: command under test.
- `/etc/subuid.lock`: lockfile checked by `usermod` before modifying subordinate UID mappings.
- `/etc/subuid`: target database that `usermod` failed to lock.
- Error strings:
  - `existing lock file ... without a PID`
  - `cannot lock ...; try again later.`

**Dependencies**
- Depends on Shadow’s lockfile semantics and exact stderr wording.
- Implicitly depends on test harness assertions that compare emitted stderr with this fixture.

**Integration Role**
- Acts as a golden-output artifact in regression testing.
- Confirms that stale lock detection is surfaced as user-visible failure and that operation aborts safely instead of proceeding with subuid edits.

**Risks**
- Brittle against upstream message text changes (localization, punctuation, wording tweaks).
- Path-specific expectations (`/etc/subuid*`) may fail in environments using redirected config roots unless harness normalizes paths.
- If tests assert full-line equality, minor diagnostic improvements can cause false negatives.

**Study Notes**
- This fixture indicates Shadow treats lockfiles without PID as invalid/stale but still refuses lock acquisition for safety.
- Useful to cross-check with companion test inputs/scripts to see whether cleanup/retry behavior is tested separately.
- No additional runtime context (exit code, command args, locale) is present in this file; avoid inferring beyond stderr content.

