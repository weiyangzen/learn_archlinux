# Research: sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/data/gshadow

Source group: `group-005823-9b1e4380b13c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/20_gpasswd_change_passwd-root-no_shadow_group/data/gshadow`

**Purpose**
- Seed `gshadow` fixture for a `gpasswd` test case (`change_passwd-root-no_shadow_group`), likely validating root-driven group password changes when `SHADOW_GROUP` handling is constrained/disabled.

**Important symbols / configuration**
- `gshadow` record format used: `group:passwd:admins:members`.
- Most system groups are `*` in passwd field (locked/no group password).
- `crontab` and `Debian-exim` use `x` in passwd field (non-`*` marker in this fixture).
- Key test target line:
  - `users:@PASS_DES usersPAS@::foo`
  - Indicates templated password material (`@PASS_DES ...@`) and member `foo`; admin list is empty.

**Dependencies**
- Consumed by Shadow suite grouptools tests (`gpasswd`).
- Depends on test harness token substitution for placeholders like `@PASS_DES ...@`.
- Behavior depends on `gpasswd` parsing of `/etc/gshadow` semantics.

**Integration role**
- Works as static input state before test execution.
- Lets the test assert how `gpasswd` rewrites passwd/admin/member fields for `users` under root execution path.

**Risks / fragility**
- Placeholder token syntax is brittle; failed expansion can turn fixture into invalid/ambiguous passwd content.
- `x` usage in `gshadow` may be implementation-sensitive across environments.
- Any parser strictness around spacing/special chars in passwd field could break this test unexpectedly.

**Study notes**
- Verify in surrounding test scripts how `@PASS_DES usersPAS@` is expanded.
- Confirm expected post-test mutation of `users` entry (passwd field change vs unchanged admin/member fields).
- Compare with adjacent fixtures that differ by `SHADOW_GROUP` settings to isolate this case’s intent.

