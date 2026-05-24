# Research: sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/data/usermod.err

Source group: `group-007361-d225dfa90ada`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/data/passwd`

**Purpose**
- Test fixture `passwd` database used by a `usermod` test case around moving a home directory.

**Important symbols / configuration**
- Colon-delimited passwd entries: `name:passwd:uid:gid:gecos:home:shell`.
- Target test user appears to be `foo`:
  - `uid/gid`: `1000:1000`
  - `home`: `/home/foo2`
  - `shell`: `/bin/false`
- Includes many standard system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) to resemble a realistic passwd file.

**Dependencies**
- Consumed by shadow test tooling (likely via temporary NSS/passwd lookup context in the test harness).
- Semantically paired with filesystem fixtures and `usermod` invocation options in the same test directory.

**Integration role**
- Provides account state before/after move-home behavior validation.
- `foo`’s home path (`/home/foo2`) is key for asserting behavior when an expected previous path (`/home/foo`) is problematic.

**Risks / edge cases**
- If test harness resolves system `/etc/passwd` instead of this fixture, results become nondeterministic.
- Minor edits to `foo` entry can invalidate expected stderr/output assertions.
- Presence of distro-specific service users may drift if tests assume exact full-file equality.

**Study notes**
- Focus on how test scripts bind this file (env vars, chroot, or custom NSS hooks).
- Verify whether assertions check only `foo` or full passwd content.

---

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/data/usermod.err`

**Purpose**
- Golden stderr output fixture for failure-path behavior of `usermod` home-directory move logic.

**Important symbols / configuration**
- Expected message:
  - Previous home `/home/foo` “was not a directory”
  - It is “not removed”
  - “no home directories are created”

**Dependencies**
- Compared against actual `usermod` stderr by the test harness.
- Coupled to filesystem setup where `/home/foo` exists but is not a directory (or otherwise resolves as non-directory).

**Integration role**
- Encodes the precise user-facing diagnostic contract for this error scenario.
- Confirms safe behavior: no destructive removal and no unintended home creation.

**Risks / edge cases**
- Fragile to wording/punctuation/localization changes in `usermod`.
- Even behavior-preserving message refactors can break this fixture-based assertion.

**Study notes**
- Prefer checking whether harness normalizes whitespace/newlines.
- If upstream message churn is frequent, consider pattern-based matching for stable semantics.

