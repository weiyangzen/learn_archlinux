# Research: sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd

Source group: `group-005808-f684cec9e80b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `gpasswd` test case `16_gpasswd_change_member_list-no_gshadow_file`.
- Provides a synthetic `/etc/default/useradd` so test behavior is deterministic even when `gshadow` is absent.
- Not production config; values are intentionally explicit (and partly unusual) to validate parsing/behavior boundaries.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path, likely used to verify that defaults are consumed literally.
- `GROUP=10`: default group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: account default expiry date (historical/fixed for repeatable tests).
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults from tool/runtime should apply.

**Dependencies**
- Consumed by `useradd(8)` behavior in Shadow test environment.
- Relies on test harness mounting this file at expected path (`/etc/default/useradd`) inside test root.
- Interacts indirectly with account/group management tools (`gpasswd`, `useradd`) in the same fixture run.

**Integration role**
- Acts as baseline account-creation policy input while `gpasswd` membership logic is tested.
- Helps isolate effects of missing `gshadow` by controlling unrelated defaults that might otherwise vary by host distro.

**Risks / edge cases**
- Hardcoded old `EXPIRE` date can cause immediate-expiry semantics if account creation paths are exercised.
- Fake shell path (`/bin/foobar`) can break login/shell-related checks if reused outside intended test scope.
- `GROUP=10` assumes fixture-specific group mapping; host-dependent leakage would make tests flaky.

**Study notes**
- Treat this as fixture data, not a reference config template.
- For debugging failures, verify whether test actually invokes `useradd`; if yes, these defaults may be causal.
- Check adjacent fixture files for passwd/group/gshadow setup to understand full no-`gshadow` scenario.

