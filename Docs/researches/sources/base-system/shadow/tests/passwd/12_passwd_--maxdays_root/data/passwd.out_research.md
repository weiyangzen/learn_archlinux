# Research: sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/data/passwd.out

Source group: `group-006870-f229fe3d9e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/data/passwd.out`
- **Purpose**: Golden expected stdout for the `passwd --maxdays` root test case.
- **Important symbols/config**: Single exact line: `passwd: password expiry information changed.` This encodes the success-path user-visible message.
- **Dependencies**: Depends on `passwd` CLI message text stability and the test harness doing exact output comparison.
- **Integration role**: Acts as assertion data to confirm command behavior and messaging for root password-aging updates.
- **Risks**: Highly brittle to wording, punctuation, capitalization, or localization changes; i18n-enabled runs could fail if locale is not pinned.
- **Study notes**: Treat as a strict snapshot artifact, not semantic parsing input.

### `sources/base-system/shadow/tests/passwd/12_passwd_--maxdays_root/data/shadow`
- **Purpose**: Fixture/expected `shadow` database content used by the same test scenario.
- **Important symbols/config**: Colon-delimited shadow fields (`login:hash:lastchg:min:max:warn:inactive:expire:reserved`).  
  Key lines:
  - `root:...:12991:0:99999:7:::` shows root aging with `max=99999`.
  - `foo:...:12977:0:10:7:::` provides contrast with a non-root account capped at `max=10`.
  - Service/system accounts mostly use locked passwords (`*`/`!`) and default aging (`0:99999:7`).
- **Dependencies**: Interacts with `passwd` aging logic, shadow file parser/writer, and test harness file-diff checks.
- **Integration role**: Verifies persisted account-aging state after test action, not just command output.
- **Risks**: Sensitive to field order and exact numeric values; date fields are epoch-day based and can be misread during maintenance; fixture can become confusing if command intent changes but data is not updated.
- **Study notes**: For this test family, focus on `min/max/warn` columns and root-vs-user policy differences; ignore hash contents except lock-state markers (`*`, `!`) unless auth behavior is under test.

