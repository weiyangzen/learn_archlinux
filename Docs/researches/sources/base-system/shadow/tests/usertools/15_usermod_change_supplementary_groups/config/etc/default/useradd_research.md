# Research: sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/default/useradd

Source group: `group-007368-f3f4697511cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/15_usermod_change_supplementary_groups/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools suite, specifically under `15_usermod_change_supplementary_groups`.
- Provides a custom `etc/default/useradd` so tests can run with deterministic `useradd` defaults instead of host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for created users (likely intentionally unusual to prove config is being read).
- `GROUP=10`: default primary group when `-n` behavior applies (test-sensitive numeric GID).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

**Dependencies**
- Parsed by `useradd(8)` behavior from the Shadow suite.
- Effective only when test harness points tools to this fixture tree (`config/etc/default/useradd`) rather than real `/etc/default/useradd`.
- Semantics depend on Shadow’s config parser and CLI option precedence rules (`-g`, `-n`, etc.).

**Integration role**
- Establishes baseline account-creation defaults that can influence downstream `usermod` tests (especially group-related expectations).
- Acts as controlled environment input for regression testing around supplementary/primary group handling.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail on systems/tools that validate shell existence; could be intentional but brittle if validation rules change.
- `GROUP=10` assumes meaningful GID mapping in test environment; may conflict if fixture DBs diverge.
- `EXPIRE=2007-12-02` is long-expired, so account state may be immediately “expired” unless tests explicitly account for it.
- Date parsing can be locale/format-sensitive if parser behavior changes.

**Study notes**
- Verify where this fixture is mounted/activated in the test driver for case `15_usermod_change_supplementary_groups`.
- Check companion fixture files (`passwd`, `group`, etc.) to confirm GID `10` and expiry expectations are coherent.
- Review test assertions to see which defaults are intentionally exercised vs merely inherited noise.

