# Research: sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/gshadow

Source group: `group-006394-583b56e0025f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case around `faillog -r -u` behavior when users in a UID range may be removed.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, etc.) plus test-relevant regular groups/users like `users:x:100:foo` and private group `foo:x:1000:`.
- **Dependencies**: Consumed with `/etc/passwd` for primary/secondary group resolution and with `/etc/gshadow` for secure group metadata.
- **Integration role**: Provides secondary group memberships that the test harness can use to validate account cleanup effects do not corrupt group state.
- **Risks**: Membership mismatches vs `gshadow` can cause parser/tool differences; if the test assumes strict sync, results may look flaky.
- **Study notes**: Track user/group IDs around `1000-1002` (`foo`, `bar`, `baz`) since that range likely maps to the `-u` range scenario.

### `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group` for the same `faillog` test environment.
- **Important symbols/config**: Mostly locked group passwords (`*`), with explicit admin/member fields in selected groups (`adm`, `fax`, `cdrom`, etc.); `crontab` and `Debian-exim` use `x` placeholders.
- **Dependencies**: Must align structurally with `/etc/group`; parsed by shadow-group tooling (`gpasswd`, `grpck`) and NSS/shadow code paths in tests.
- **Integration role**: Lets the fixture model realistic secured group metadata while testing faillog operations in a full account database context.
- **Risks**: Visible inconsistencies with `group` (for example member placement differences) may be intentional but can complicate debugging if a failure is unrelated to faillog.
- **Study notes**: Confirm whether the test asserts only faillog side effects; if so, group/gshadow inconsistencies are probably deliberate noise tolerance checks.

### `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/passwd`
- **Purpose**: Primary account fixture defining users and UIDs for the removed-user/range test case.
- **Important symbols/config**: Key regular users are `foo` (UID 1000), `bar` (1001), `baz` (1002); many standard system accounts retained for realism.
- **Dependencies**: Cross-referenced by `/etc/shadow` (password/aging) and `/etc/group` (GIDs/members); used by `faillog` to map UID/account names.
- **Integration role**: Establishes the UID span likely targeted by `faillog -u <range>`; enables testing behavior when one account in-range is removed or locked.
- **Risks**: If test scripts mutate this file during run, stale assumptions about UID ordering can break assertions.
- **Study notes**: Focus on lifecycle differences between `bar`, `foo`, and `baz` during the test; filename suggests one in-range user may be deleted before/after faillog reset.

### `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/shadow`
- **Purpose**: Password/aging fixture paired to `passwd` for the same faillog test sandbox.
- **Important symbols/config**: `bar` and `Debian-exim` are locked (`!`), most system users disabled (`*`), `foo` and `baz` have simple placeholder values (`a`, `b`), root has a hashed value.
- **Dependencies**: Must remain in account-name sync with `/etc/passwd`; read by shadow-aware account tools even if faillog itself mainly targets failure logs.
- **Integration role**: Provides realistic mixed account states (locked, disabled, active-ish) so faillog range operations are exercised in nontrivial account conditions.
- **Risks**: Nonstandard hash-looking placeholders (`a`, `b`) are fine for fixtures but could confuse assumptions if reused outside test scope.
- **Study notes**: Verify whether failures are keyed by UID only; if yes, shadow password state should be orthogonal and useful mainly as background realism.

