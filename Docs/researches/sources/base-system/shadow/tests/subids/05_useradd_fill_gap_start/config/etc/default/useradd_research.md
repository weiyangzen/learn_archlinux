# Research: sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/default/useradd

Source group: `group-006996-a277d37e610d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow`’s `useradd` behavior in a subids test scenario (`05_useradd_fill_gap_start`).
- Provides deterministic non-default `/etc/default/useradd` values so the test can verify how `useradd(8)` consumes defaults when creating accounts/subid-related state.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: default login shell for new users.
- `GROUP=10`: default group used when `-n` is specified (per comments); otherwise normal behavior is user-private group unless `-g`/`-n` alter it.
- `HOME=/tmp`: base default home directory.
- `INACTIVE=12`: days after password expiry before account disablement.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton directory) left unset in this fixture.
  - `CREATE_MAIL_SPOOL` left unset.

**Dependencies**
- Parsed by `useradd` from the `shadow` suite.
- Semantics depend on command-line options used by the test (`-n`, `-g`, etc.) and on `useradd` default-resolution logic.
- Indirect dependency on system account/group handling and date parsing in `shadow`.

**Integration Role**
- Acts as controlled input data under `tests/.../config/etc/default/useradd`.
- Enables reproducible expectations in the test case by overriding common distro defaults (`/bin/sh`, `/home`, etc.).
- Likely mounted/copied into a test root so `useradd` reads this file during execution.

**Risks / Edge Cases**
- `SHELL=/bin/foobar` may be intentionally non-existent; good for testing propagation of raw config values but can break assumptions if runtime validates shell presence.
- `EXPIRE=2007-12-02` is far in the past, which can force immediate expired-account behavior and affect assertions if not expected.
- `HOME=/tmp` can create collisions or permission side effects in shared test environments.
- `GROUP=10` is environment-sensitive unless test root defines that GID deterministically.

**Study Notes**
- For this work item, key study axis is *precedence*: config defaults vs `useradd` flags.
- Validate which fields are merely recorded vs actively validated at account-creation time.
- Cross-check test expectations around expired/inactive account metadata and whether subid allocation is independent from these defaults.

