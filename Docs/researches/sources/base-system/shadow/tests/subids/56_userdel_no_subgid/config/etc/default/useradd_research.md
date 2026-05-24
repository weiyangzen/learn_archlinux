# Research: sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/default/useradd

Source group: `group-007200-80085ca25a96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s subids test case `56_userdel_no_subgid`.
- Supplies a controlled `useradd` defaults file so test behavior is deterministic and isolated from host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default group ID when relevant flags are used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable grace period after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but are inactive.

**Dependencies**
- Parsed by `useradd(8)` logic in Shadow.
- Consumed indirectly by the test harness that stages this file under fixture `config/etc/default/useradd`.
- Relates to the surrounding `subids`/`userdel` test flow by fixing account-creation defaults.

**Integration role**
- Acts as environment input, not executable logic.
- Ensures test outcomes do not depend on distro-specific defaults on the runner machine.

**Risks / gotchas**
- Values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date); reusing this outside tests could break account creation or create confusing failures.
- Because some options are commented out, behavior may differ from systems where those defaults are active.

**Study notes**
- In this test area, treat `/etc/default/useradd` as mutable fixture data, not production guidance.
- When debugging related failures, verify which defaults are actually read (explicit options vs commented lines).
- Cross-check whether the test path focuses on `userdel` side effects while `useradd` config is only setup context.

