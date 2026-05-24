# Research: sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/default/useradd

Source group: `group-007136-da835fbf3457`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/40_usermod_-W_invalid_range/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s subids test case `40_usermod_-W_invalid_range`.
- Provides a controlled `/etc/default/useradd` so the test runs against known defaults, independent of host distro settings.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for detecting whether code preserves/parses unusual values.
- `GROUP=10`: fixed default group ID used when relevant flags are passed.
- `HOME=/tmp`: explicit default home root for created users.
- `INACTIVE=12`: password-expiry inactivity grace period.
- `EXPIRE=2007-12-02`: explicit default account expiration date (old, deterministic value).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but keep them inactive for this scenario.

**Dependencies**
- Consumed by Shadow tooling that reads `/etc/default/useradd` (primarily `useradd` config parsing; possibly touched indirectly by test setup around `usermod` behavior).
- Relies on test harness mounting/copying `config/etc/default/useradd` into the test root environment.

**Integration Role**
- Acts as baseline account-defaults state while the test validates `usermod -W` invalid range handling.
- Helps ensure failures/successes are attributable to `-W` range validation logic, not ambient system config.

**Risks**
- If parser behavior changes (strictness, accepted keys/values), this fixture may cause unrelated failures.
- Old `EXPIRE` value can trigger edge behavior if tests accidentally invoke logic sensitive to current date.
- Nonexistent shell (`/bin/foobar`) may break tests that unexpectedly validate shell existence.

**Study Notes**
- Cross-check sibling cases in `tests/subids/` to see whether this file is reused pattern-wise or case-specific.
- Verify whether `usermod -W` path should read this file at all; if not, this fixture may primarily guard against unintended side effects.
- If debugging failures, inspect test harness file overlay order to confirm this config is the active one at runtime.

