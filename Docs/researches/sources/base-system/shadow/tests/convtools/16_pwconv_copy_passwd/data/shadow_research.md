# Research: sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/data/shadow

Source group: `group-005075-965433a07fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/data/passwd`

**Purpose**
- Test fixture for `pwconv` behavior in case `16_pwconv_copy_passwd`.
- Models a typical `/etc/passwd` with system users plus one regular user (`foo`).

**Important symbols / configuration**
- Standard 7-field passwd records: `name:passwd:uid:gid:gecos:home:shell`.
- All entries use `x` in password field, meaning password data is expected in shadow.
- `foo:x:1000:1000:::/bin/false` is the likely focal test account (non-login shell, empty gecos/home).
- Mix of shells (`/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`) helps ensure non-password fields are preserved.

**Dependencies**
- Consumed by shadow test tooling under `convtools` (likely alongside expected outputs and command harness).
- Semantically paired with sibling `data/shadow`.

**Integration role**
- Input identity database for conversion/copy logic.
- Provides account ordering and metadata that should remain stable after `pwconv` operations.

**Risks / edge cases**
- Empty home/gecos for `foo` may expose parser/serializer assumptions.
- Presence of many system users checks broad coverage but can hide account-specific regressions if assertions are coarse.
- Non-login shells (`/bin/false`) may be mishandled by naive “interactive user” logic.

**Study notes**
- Compare this file against post-run passwd output to verify field-for-field preservation.
- Confirm user set/order matches shadow expectations, especially `foo` and service accounts.

---

### FILE: `sources/base-system/shadow/tests/convtools/16_pwconv_copy_passwd/data/shadow`

**Purpose**
- Companion shadow fixture for the same `pwconv` copy test.
- Validates how existing shadow password hashes/markers are retained or updated.

**Important symbols / configuration**
- Standard 9-field shadow records: `name:hash:lastchg:min:max:warn:inactive:expire:flag`.
- Password markers used:
  - `*` for locked/non-auth accounts (many system users).
  - `!` for disabled password (`Debian-exim`).
  - Real hash for `root` (`$1$...`, MD5-crypt format).
  - `foo:$1$foogroupPassword:@TODAY@:0:99999:7:::` includes `@TODAY@` placeholder token (test-time substitution expected).
- Aging policy mostly uniform: `min=0`, `max=99999`, `warn=7`.

**Dependencies**
- Used with `data/passwd` by convtools test harness.
- Depends on harness support for token replacement (at least `@TODAY@`) before assertion.

**Integration role**
- Acts as baseline/expected shadow-state input for copy/merge logic.
- Ensures account password state semantics (`*`, `!`, hash) survive conversion.

**Risks / edge cases**
- If `@TODAY@` substitution fails, deterministic comparison breaks.
- Legacy MD5-crypt hash format may differ from modern defaults; tests must avoid algorithm-policy coupling.
- Username alignment with passwd is critical; mismatches could cause account drops or unintended additions.

**Study notes**
- Verify one-to-one username mapping with passwd fixture.
- Check whether test asserts literal or normalized `lastchg` values.
- Inspect whether the case specifically targets preserving preexisting shadow entries vs generating from passwd.

