# Research: sources/base-system/shadow/tests/grouptools/groupmod/30_groupmod_-g_same_gid_same_name/config/etc/default/useradd

Source group: `group-006273-80d215598e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupmod/30_groupmod_-g_same_gid_same_name/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a `shadow` grouptools `groupmod` test case.
- Provides deterministic `useradd` defaults so account/group setup behavior is controlled during the scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path, useful to verify config ingestion rather than real login usability.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd(8)` semantics from the `shadow` suite.
- Depends on test harness mounting/using this file as `/etc/default/useradd` in the test environment.
- Behavioral expectations may depend on group id `10` existing in fixture passwd/group data elsewhere in the same test tree.

**Integration role**
- Supports a `groupmod` test indirectly by stabilizing user/group creation defaults likely used in setup/arrange steps.
- Helps isolate the `groupmod -g ...` behavior from host-system defaults.

**Risks / gotchas**
- `EXPIRE=2007-12-02` is always in the past; if code paths validate against current date, this can force expired-account behavior.
- `/bin/foobar` may not exist; any step requiring executable shell could fail outside pure config-parse assertions.
- `GROUP=10` is distro/environment-sensitive unless fixture group database is also controlled.
- `HOME=/tmp` can cause collisions or cleanup issues if tests are not isolated.

**Study notes**
- Cross-check the corresponding test driver/setup script in this case directory to confirm which `useradd` options are exercised (`-n`, `-g`, default path usage).
- Compare with neighboring `groupmod` test fixtures to identify which defaults are intentionally varied per scenario.
- If debugging failures, verify effective `/etc/default/useradd` inside the test sandbox/container, not host `/etc/default/useradd`.

