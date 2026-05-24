# Research: sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/data/gshadow

Source group: `group-005829-5c7758d6caf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/22_gpasswd_change_passwd-myuser/data/gshadow`

- **Purpose**
  - Test fixture for `/etc/gshadow` used by `shadow`’s `gpasswd` test case `22_gpasswd_change_passwd-myuser`.
  - Provides initial group-shadow state before the test mutates/validates it.

- **Important symbols / configuration**
  - File format is `group:password:admins:members`.
  - Most groups use locked password marker `*` (e.g., `root:*::`).
  - `crontab` and `Debian-exim` use `x` in password field, which is distinct from `*`.
  - Key test-target line:
    - `users:@PASS_DES usersPAS@:myuser:`
    - `users` group has a special password placeholder token and `myuser` as group admin.
  - `foo:*::` appears as an extra non-system-style group entry, likely for fixture coverage.

- **Dependencies**
  - Consumed by the `gpasswd` test harness and `gpasswd` behavior under test.
  - Depends on companion test files (likely `group`, user/passwd fixtures, and harness substitution logic for placeholders like `@PASS_DES ...@`).

- **Integration role**
  - Acts as baseline input state for group password/admin manipulation.
  - Specifically supports validating password-change flow when `myuser` is involved (from test name).

- **Risks / fragility**
  - Placeholder syntax (`@PASS_DES usersPAS@`) is harness-specific; if substitution/parsing changes, test may fail for non-functional reasons.
  - `*` vs `x` semantics can be misread during maintenance.
  - Fixture realism is distro-specific (contains Debian-style groups), so assumptions may not generalize.

- **Study notes**
  - Cross-check with expected post-test `gshadow` output to confirm exactly what `gpasswd` should rewrite.
  - Verify how placeholder tokens are expanded (or matched) in this test suite before modifying this fixture.

