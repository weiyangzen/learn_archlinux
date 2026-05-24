# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/data/chpasswd.err

Source group: `group-007669-8f8d20e04a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/31_chpasswd_locked_shadow/data/chpasswd.err`

**Purpose**
- Golden stderr fixture for a `chpasswd` PAM test case where `/etc/shadow.lock` already exists but does not contain a PID.
- Verifies that `chpasswd` fails safely and emits the expected lock-related diagnostics.

**Important Symbols / Configuration**
- `/etc/shadow.lock`: lock file checked before modifying shadow passwords.
- Error strings under test:
  - `existing lock file /etc/shadow.lock without a PID`
  - `cannot lock /etc/shadow; try again later.`
- Implies test expectation around stale/invalid lock detection and refusal to proceed.

**Dependencies**
- Bound to `chpasswd` stderr wording from the `shadow` toolchain build under test.
- Indirectly depends on lock-handling logic in shadow utilities and filesystem state prepared by the test harness.

**Integration Role**
- Consumed by test assertions as expected stderr output for scenario `31_chpasswd_locked_shadow`.
- Helps guard regression in lock contention behavior and user-visible error reporting.

**Risks**
- Brittle to upstream message-text changes (punctuation/wording/localization), even if behavior remains correct.
- Environment variance (locale, patched downstream shadow package) can cause false negatives.

**Study Notes**
- This file documents behavior, not implementation; lock acquisition logic lives elsewhere.
- When failures occur, compare actual stderr and check whether change is semantic (behavioral) or cosmetic (message text).

