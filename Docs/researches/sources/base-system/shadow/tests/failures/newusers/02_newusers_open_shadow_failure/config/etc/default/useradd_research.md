# Research: sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/default/useradd

Source group: `group-005377-fd389f7f3e3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `newusers` failure scenario (`open_shadow_failure`), providing a controlled `/etc/default/useradd` config.
- Supplies non-default account-creation parameters so test behavior is deterministic and easy to assert.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify config parsing and propagation.
- `GROUP=10`: default primary group when specific flags are used.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) show optional knobs left inactive for this case.

**Dependencies**
- Consumed by `useradd`/`newusers` logic that reads `/etc/default/useradd`.
- Depends on test harness filesystem layout mapping this file to `config/etc/default/useradd` for the scenario.
- Semantics depend on Shadow’s parser and date handling in account defaults.

**Integration role**
- Part of a negative-test tree under `tests/failures/newusers/...`; this config helps isolate failure-path behavior while keeping user-default inputs explicit.
- Works with other scenario files (not shown here) to reproduce/open-shadow related failure conditions.

**Risks / edge cases**
- `SHELL=/bin/foobar` may trigger extra failures if shell existence is validated, potentially obscuring the intended failure cause.
- Historical `EXPIRE` date can force immediate-expired-account behavior; assertions must account for that.
- `HOME=/tmp` and `GROUP=10` may differ from host defaults, so tests must remain fully sandboxed to avoid host coupling.

**Study notes**
- Treat this as fixture data, not production defaults.
- When debugging this scenario, verify whether failures come from shadow-file open errors vs. side effects of intentionally unusual defaults (`SHELL`, `EXPIRE`).
- Cross-check parser behavior for commented/omitted keys (`SKEL`, mail spool) to ensure they are truly inactive in this test.

