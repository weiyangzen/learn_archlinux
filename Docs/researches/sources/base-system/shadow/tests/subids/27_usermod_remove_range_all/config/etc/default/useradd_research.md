# Research: sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/default/useradd

Source group: `group-007084-05b4bf3d506c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/27_usermod_remove_range_all/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `subids` test case (`27_usermod_remove_range_all`), providing a deterministic `/etc/default/useradd` configuration.
- Forces non-default account creation behavior so the test can verify `usermod`/subid logic under customized baseline settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell to detect whether defaults are being read/applied.
- `GROUP=10`: sets default primary group when `useradd -n` is used.
- `HOME=/tmp`: changes default home base directory.
- `INACTIVE=12`: default days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date (historical date, likely intentionally explicit for predictable behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references; they document available knobs but are inactive here.

**Dependencies**
- Consumed by Shadow tools/tests that read `/etc/default/useradd` semantics (`useradd`, possibly `usermod` interactions via created users).
- Relies on test harness mounting/copying this file into the test rootfs/config path.

**Integration role**
- Part of per-test config isolation: this file shapes how test users are created before `usermod_remove_range_all` assertions run.
- Helps ensure behavior under nonstandard defaults is covered, not just distro defaults.

**Risks**
- `EXPIRE` in the distant past can cause immediate-expiry behavior; if test assumptions differ, it may create brittle failures.
- `SHELL=/bin/foobar` may fail account setup if the binary/path validation changes.
- `GROUP=10` assumes group ID mapping exists in test environment; missing group could cause setup errors.
- Fixture may diverge from real-world distro defaults, so it validates robustness more than typical deployment behavior.

**Study notes**
- When reading related test scripts, check whether they invoke `useradd` with flags overriding these defaults (`-D`, `-g`, `-s`, `-e`, `-f`, `-m/-M`).
- Verify whether the test expects these defaults directly or only uses them to ensure unrelated code paths are unaffected.
- Cross-check accompanying passwd/group fixture files for presence of GID `10` and shell policy handling.

