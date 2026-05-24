# Research: sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/data/gshadow

Source group: `group-005937-8e1e018b7f8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/50_gpasswd_change_admin_list/data/gshadow`

**Purpose**
- Test fixture for `gpasswd` behavior when changing a group’s admin list.
- Represents a synthetic `/etc/gshadow` input state used by the `50_gpasswd_change_admin_list` test case.

**Important symbols / configuration**
- Format is `group:password:admins:members`.
- Most groups use `*` in password field with empty admin/member lists (baseline unchanged entries).
- `users:*:foo:foo` is the key precondition: group `users` has admin `foo` and member `foo`.
- `foo:*::` likely supports operations involving user/group name `foo`.
- `crontab:x::` and `Debian-exim:x::` provide variant password-field values (`x` vs `*`) to ensure parser/tool compatibility across entries.

**Dependencies**
- Consumed by shadow test tooling around `gpasswd`; implicitly depends on `gshadow` parsing logic in grouptools.
- Likely paired with a corresponding `group` fixture in the same test dataset (not shown here), since many tools validate `group`/`gshadow` consistency.

**Integration role**
- Acts as deterministic input so the test can compare post-command output against expected admin-list mutations while verifying unrelated groups remain untouched.

**Risks / edge cases**
- Hardcoded distro-like group inventory can make tests brittle if expectations assume exact ordering/content.
- Empty admin/member fields (`::`) and mixed password markers (`*`, `x`) are parser-sensitive; any format drift can cause false failures.
- If paired `group` fixture diverges from this file, tests may fail for consistency reasons unrelated to admin-list logic.

**Study notes**
- Focus review on how the target command should transform field 3 (admins) for the intended group.
- Check whether test assertions verify both direct change and non-regression on untouched lines.
- Confirm whether tooling treats `x` specially in `gshadow` or just as opaque password token.

