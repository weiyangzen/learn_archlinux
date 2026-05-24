# Research: sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/data/passwd

Source group: `group-007421-79212a172d67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/28_usermod-c_locked_group/data/passwd`

**Purpose**
- Static fixture for a Shadow `usermod` test case (`28_usermod-c_locked_group`), providing baseline `/etc/passwd` state.
- Lets the test run user/group mutation logic against predictable account records.

**Important symbols / configuration**
- Standard passwd schema per line: `name:passwd_placeholder:uid:gid:gecos:home:shell`.
- System accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) model a realistic distro-like user database.
- Test target likely includes `foo:x:1000:1000:new comment:/home/foo:/bin/false`:
  - Non-system UID/GID (`1000`) indicates a regular user.
  - GECOS/comment is explicitly set (`new comment`), useful for `usermod -c` assertions.
- Password field is `x` for most entries, meaning shadow-password style split (`/etc/shadow` expected elsewhere in test data).

**Dependencies**
- Consumed by test harness/scripts in the same test directory.
- Semantically paired with other NSS/account fixtures (typically `group`, maybe `shadow`) not shown here.
- Behavior depends on Shadow utilities parsing passwd semantics correctly.

**Integration role**
- Serves as input state before executing `usermod` command(s).
- Enables deterministic verification of account edits while preserving unrelated system entries.

**Risks / edge considerations**
- Fixture is distro-flavored (Debian-like account set); assumptions may be less portable if tests implicitly depend on these exact names/UIDs.
- If companion `group`/`shadow` fixtures drift out of sync with `foo` UID/GID, tests may fail for reasons unrelated to target logic.
- Using `/bin/false` for `foo` is valid for non-login tests but may break scenarios expecting interactive shells.

**Study notes**
- Focus review on how this file is diffed before/after `usermod` execution.
- Check whether the test asserts only `foo` changes or also validates no collateral modifications to system accounts.
- Verify fixture consistency across related files (`group`, `shadow`) when diagnosing locked-group behavior.

