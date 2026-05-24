# Research: sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/data/shadow

Source group: `group-005449-80993262ffae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/data/passwd`

**Purpose**
- Test fixture input for `pwconv` failure scenario `05_pwconv_time_0`.
- Provides the `/etc/passwd` side of account metadata (login, uid/gid, home, shell), with password field set to `x` for all users (shadow-backed).

**Important symbols / configuration**
- Standard system/service accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) plus one regular-style user: `foo:x:1000:1000::/nonexistent:/bin/sh`.
- Password placeholder is consistently `x`, meaning real password data is expected in shadow.
- `foo` has non-login-like home (`/nonexistent`) but shell `/bin/sh`, useful as an edge fixture.

**Dependencies**
- Parsed by shadow-utils tooling (`pwconv`) and test harness expecting POSIX passwd field semantics (`name:passwd:uid:gid:gecos:home:shell`).
- Must align with companion `shadow` fixture usernames.

**Integration role**
- Baseline identity map that `pwconv` uses to reconcile/convert password data into shadow format.
- Acts as the authoritative user list for the paired `shadow` file in this test case.

**Risks / edge behavior**
- Any mismatch with `shadow` usernames/order can change failure mode.
- Service-account-heavy dataset may mask issues specific to interactive users except for `foo`.
- If parser assumptions differ on empty GECOS/home conventions, behavior can diverge.

**Study notes**
- Check that every passwd username appears in shadow.
- Focus on how `pwconv` treats the `foo` account versus locked `*` accounts.
- Keep in mind this file alone does not encode password aging; that is in `shadow`.

---

### FILE: `sources/base-system/shadow/tests/failures/pwconv/05_pwconv_time_0/data/shadow`

**Purpose**
- Companion `/etc/shadow` fixture for the same failure scenario.
- Encodes password hashes/locks and aging fields used by `pwconv`.

**Important symbols / configuration**
- Most accounts use locked password `*` and have an empty last-change field: `*::0:99999:7:::`.
- `foo` is distinct: `foo:abc::0:99999:7:::` (non-locked password token `abc`, also empty last-change field).
- Aging fields are uniform (`min=0`, `max=99999`, `warn=7`) across entries.

**Dependencies**
- Consumed by shadow-utils parsing/validation logic; field layout is `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- Semantically tied to the paired passwd fixture; username set must match.

**Integration role**
- Primary trigger surface for this failure case: widespread empty `lastchg` (`::`) likely stresses time/aging handling in `pwconv`.
- Provides contrast between locked accounts and one explicit password-bearing account (`foo`).

**Risks / edge behavior**
- `foo:abc` appears unhashed/non-crypt format; parsers may reject, accept verbatim, or transform depending on strictness.
- Empty `lastchg` across all users can expose null/zero-time handling bugs.
- Uniform aging values may hide per-user branching except around password token and `lastchg`.

**Study notes**
- Verify whether failure is tied to empty `lastchg`, epoch conversion, or special treatment when time resolves to zero.
- Compare expected behavior for `*` vs non-`*` password fields under `pwconv`.
- Treat this as a deliberately synthetic fixture, not production-valid shadow data.

