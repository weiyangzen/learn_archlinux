# Research: sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/default/useradd

Source group: `group-007364-ab28a84cd49e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools tests, providing a controlled `/etc/default/useradd` baseline.
- Located under `14_usermod_move_homedir_other_device`, so it likely shapes account defaults used before `usermod -m` home-move behavior is exercised.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path, useful to verify config is consumed exactly (and to expose validation/assumption bugs).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default parent home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` via Shadow config handling for `/etc/default/useradd`.
- Behavior depends on test harness injecting this file into test runtime config root.
- Interacts indirectly with `usermod` tests through how initial user state/home gets created.

**Integration role**
- Provides deterministic, non-default values so tests can detect whether defaults are honored vs overridden.
- `HOME=/tmp` may help set up source home placement for cross-device move scenarios (inference from directory/test name).

**Risks / fragility**
- Hardcoded legacy date (`2007-12-02`) can trigger immediate-expiry semantics; tests must expect that.
- `GROUP=10` assumes known group mapping in test environment.
- Nonexistent shell (`/bin/foobar`) could fail if newer logic validates shell existence more strictly.
- Behavior may differ if test rootfs lacks expected `/tmp`, group entries, or account policy files.

**Study notes**
- Verify precedence rules in Shadow: CLI options vs `/etc/default/useradd` vs built-in defaults.
- Check where test harness mounts/configures filesystems to confirm how “other device” is guaranteed.
- Compare with neighboring test fixtures to see which values are intentionally varied for assertion coverage.

