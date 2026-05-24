# Research: sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/default/useradd

Source group: `group-007967-f183b9b49bb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults, scoped to test case `68_useradd-s_empty`.
- Provides deterministic `/etc/default/useradd` values so the test can verify behavior independent of host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to detect whether `useradd` actually consumes configured default shell.
- `GROUP=10`: default group used when `-n` is involved (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity days after password expiry before disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, leaving those behaviors to built-in defaults.

**Dependencies**
- Consumed by `shadow`’s `useradd(8)` test harness through config redirection/mocked root.
- Semantics depend on `useradd` parsing rules for `/etc/default/useradd` and CLI override precedence (especially `-s` handling in this test family).

**Integration role**
- Part of a repository test scenario for `useradd`; this file injects controlled defaults to validate shell-selection logic when shell input is empty (`-s ""` context implied by directory name).
- Works with other per-test config files/scripts in the same case directory.

**Risks / edge cases**
- `EXPIRE=2007-12-02` is far in the past; if the test path unintentionally exercises expiry effects, account state could be immediately expired.
- `SHELL=/bin/foobar` may not exist; acceptable for parser/selection tests but could break if test later requires executable shell validity.
- Behavior around `GROUP` depends on exact option combination; comments indicate conditional use (`-n`), so mismatched test assumptions could hide regressions.

**Study notes**
- Focus review on precedence: CLI `-s`, empty `-s`, default `SHELL`, and fallback behavior.
- Verify whether test asserts raw field assignment vs runtime shell existence checks.
- Cross-check nearby test artifacts to confirm whether past expiry date is intentional noise or part of assertion logic.

