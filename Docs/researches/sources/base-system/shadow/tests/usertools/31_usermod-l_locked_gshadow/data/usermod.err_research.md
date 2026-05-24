# Research: sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/data/usermod.err

Source group: `group-007433-f38016ce044f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/31_usermod-l_locked_gshadow/data/usermod.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case (`usermod -l` + locked `gshadow`) validating failure behavior when `/etc/gshadow.lock` exists but is invalid (no PID).

**Important symbols / configuration**
- Error lines expected verbatim:
  - `usermod: existing lock file /etc/gshadow.lock without a PID`
  - `usermod: cannot lock /etc/gshadow; try again later.`
- Implies test setup creates a stale or malformed `/etc/gshadow.lock`.

**Dependencies**
- Depends on `usermod` lock-handling logic in `shadow` usertools.
- Consumed by test harness comparison logic (stderr matching).
- Relies on canonical lock path `/etc/gshadow.lock` and target database `/etc/gshadow`.

**Integration role**
- Acts as an assertion artifact in regression testing for safe lock acquisition failure paths.
- Ensures user-facing diagnostics and ordering of messages remain stable for this scenario.

**Risks**
- Brittle to wording/punctuation/localization changes in `usermod` diagnostics.
- Path hardcoding (`/etc/...`) may break in sandboxed or redirected test environments if not normalized.
- If stderr matching is strict, even minor formatting drift causes false negatives.

**Study notes**
- Check companion test script/input files in the same case directory to confirm exact trigger conditions.
- Verify whether test harness enforces exact match vs pattern/substring match.
- Track upstream message changes carefully before updating this fixture.

