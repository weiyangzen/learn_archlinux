# Research: sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/data/passwd

Source group: `group-005089-c0c05fe05ee1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/data/passwd`

**Purpose**
- Test fixture for a `shadow` convtools scenario (`21_pwunconv_keep_passwd_password`).
- Represents a sample `/etc/passwd` input used to validate behavior of `pwunconv`-related conversion logic, especially handling of existing password-field content in `passwd`.

**Important symbols / configuration**
- Standard 7-field passwd format: `name:passwd:uid:gid:gecos:home:shell`.
- Password-field variants present:
  - `root:$1$...` (hash directly in passwd field, MD5-crypt style marker `$1$`).
  - Many service accounts as `*` (non-login/disabled password token).
  - `Debian-exim:!` (locked marker).
  - `foo:foopass` (literal plaintext password token in passwd field; likely intentional for this test case).
- Account mix includes typical low-UID system users plus one regular user (`foo`, UID/GID 1000).

**Dependencies**
- Consumed by shadow test tooling under `tests/convtools/...`; likely paired with other fixture files in the same case (for example a shadow input/expected output), but those are not shown here.
- Semantics depend on `pwunconv`/passwd-shadow conversion rules implemented in the `shadow` utilities.

**Integration role**
- Provides deterministic account/password-state inputs so the test can assert whether conversion preserves or rewrites passwd password entries correctly.
- The `foo:foopass` and `root` hash entries are the most likely anchors for “keep passwd password” assertions.

**Risks / edge cases**
- Plaintext password token (`foopass`) is insecure in real systems; safe only as controlled test data.
- Hash algorithm marker `$1$` is legacy; if tooling has algorithm-specific behavior, expectations may vary across environments.
- Special tokens (`*`, `!`) can be interpreted differently by downstream auth components, so tests must pin expected behavior tightly.

**Study notes**
- When studying this case, focus on how `pwunconv` treats non-`x` passwd fields and whether existing values are preserved.
- Compare this fixture with sibling expected-output fixtures to understand exact invariants for “keep passwd password.”

