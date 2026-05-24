# Research: sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/config/etc/default/useradd

Source group: `group-005622-2c05a8358682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure test case `usermod/10_usermod_-p_time_0`.
- Provides a controlled `/etc/default/useradd` so test behavior is deterministic and isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for detecting whether defaults are read/applied vs ignored.
- `GROUP=10`: fixed default primary group when `-n` semantics are involved.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: default inactivity period after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiry date.
- Commented options document optional defaults (`SKEL`, `CREATE_MAIL_SPOOL`) but do not activate them.

**Dependencies**
- Consumed by Shadow tools/tests that read `/etc/default/useradd` (primarily `useradd` defaults logic; may indirectly affect related account-management test flows).
- Depends on parser support for key-value lines and comments in standard `useradd` default config format.

**Integration role**
- Part of the test sandbox under a specific failure scenario directory.
- Acts as baseline account-default policy input during the test, ensuring reproducible expectations regardless of system-wide `/etc/default/useradd`.

**Risks / edge considerations**
- Legacy `EXPIRE` date (2007) guarantees “expired by default” semantics; if test assumptions change, this can cause broad failure modes.
- Fake shell path can trigger failures unrelated to the intended assertion if code paths validate shells.
- `HOME=/tmp` may interact with filesystem permissions/cleanup behavior in test environments.

**Study notes**
- Correlate this fixture with the test driver/assertions for `10_usermod_-p_time_0` to confirm which fields are actually exercised.
- Verify whether `usermod` path under test reads these defaults directly or only via shared account defaults code.
- Check neighboring failure cases for variations to infer which config keys are signal vs noise in this scenario.

