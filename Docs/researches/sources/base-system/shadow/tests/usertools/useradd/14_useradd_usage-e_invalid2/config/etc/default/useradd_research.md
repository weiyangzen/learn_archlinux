# Research: sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/default/useradd

Source group: `group-007751-49e31d9d9d31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/default/useradd`

**Purpose**
This is a test fixture for `useradd(8)` default settings, used by a Shadow test case (`14_useradd_usage-e_invalid2`). It provides controlled defaults so test behavior is deterministic.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for testing handling/validation of default shell values.
- `GROUP=10`: default group ID when `-n` is used.
- `HOME=/tmp`: default base home directory path.
- `INACTIVE=12`: days after password expiry before disablement.
- `EXPIRE=2007-12-02`: default account expiry date.
- Commented optional knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

**Dependencies**
- Parsed by Shadow `useradd` logic that reads `/etc/default/useradd`.
- Interacts with command-line options (`-n`, `-g`, `-e`) where CLI args may override defaults.
- Depends on test harness staging this file at the expected config path.

**Integration role**
- Acts as an isolated config input for one useradd test scenario.
- Ensures the test evaluates behavior against known defaults rather than host system defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail on systems enforcing shell existence/valid shells, which is likely intentional but can affect portability.
- `EXPIRE=2007-12-02` is far in the past, potentially causing immediate-expiry behavior if consumed directly.
- Semantics of `GROUP=10` can vary by distro/group database setup.

**Study notes**
- For this test, check whether failure is expected from `-e` parsing vs. side effects from invalid/default shell or past `EXPIRE`.
- Compare with neighboring useradd tests to identify which field is the true variable under test.
- Verify precedence: CLI flags should be contrasted against these defaults to understand expected assertions.

