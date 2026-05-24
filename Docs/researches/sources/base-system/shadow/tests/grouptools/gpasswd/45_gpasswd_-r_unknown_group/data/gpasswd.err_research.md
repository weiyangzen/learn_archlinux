# Research: sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/data/gpasswd.err

Source group: `group-005917-85550a323948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/45_gpasswd_-r_unknown_group/data/gpasswd.err`

- **Purpose**
  - Golden stderr fixture for a `gpasswd -r` negative test case where the target group is missing.
  - Verifies that `gpasswd` reports a clear lookup failure against `/etc/group`.

- **Important symbols / configuration**
  - Literal expected message: `gpasswd: group 'usersss' does not exist in /etc/group`.
  - Test input group name is `usersss` (intentionally unknown).
  - Path reference `/etc/group` indicates the group database source expected by this test scenario.

- **Dependencies**
  - Depends on `gpasswd` emitting this exact or near-exact diagnostic text.
  - Depends on test harness diff/match behavior (exact string comparison is likely).

- **Integration role**
  - Part of Shadow’s grouptools test suite, specifically the `45_gpasswd_-r_unknown_group` case.
  - Works as an assertion artifact consumed by the test runner to validate stderr behavior for invalid group removal/reset attempts.

- **Risks**
  - Fragile to wording/punctuation/localization changes in `gpasswd` diagnostics.
  - Hardcoded `/etc/group` path may break if behavior changes to NSS/alternate backend messaging.
  - Typo-like unknown group token (`usersss`) is intentional; changing it can invalidate paired test setup.

- **Study notes**
  - Treat this file as expected-output data, not executable logic.
  - When updating diagnostics in code, review all `*.err` fixtures for synchronized message updates.
  - If tests become locale-aware, this fixture likely needs normalization or regex-based matching.

