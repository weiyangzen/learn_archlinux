# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/data/gshadow

Source group: `group-005703-dec75186072e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/17_chgpasswd_password_MD5/data/gshadow`

**Purpose**
- Test fixture for `chgpasswd` MD5 behavior in Shadow’s group-tools tests.
- Represents an `/etc/gshadow`-style database snapshot used as input (or expected baseline) for this scenario.

**Important symbols / configuration**
- `gshadow` format is `group:password:admins:members`.
- Most groups use `*` in password field (locked/no group password).
- Two notable templated password entries:
  - `lp:@PASS_MD5 test2@::`
  - `nogroup:@PASS_MD5 test@::`
- `@PASS_MD5 ...@` appears to be a test-template token (likely replaced by harness with MD5-hashed value), not a literal production value.
- `crontab:x::` and `Debian-exim:x::` preserve special fixture states with `x` in password field.

**Dependencies**
- Depends on Shadow test harness/template expansion logic that understands `@PASS_MD5 ...@`.
- Likely paired with companion fixture files in the same test case (for example `group`, input commands, expected output files), though they are not shown here.
- Consumed by `chgpasswd`/group database parsing code under test.

**Integration role**
- Provides controlled group password state so the test can validate MD5 password handling and persistence in `gshadow`.
- System-group breadth (many default Debian-like groups) helps ensure update logic does not disturb unrelated entries.

**Risks / edge cases**
- If template expansion is skipped, parser may see invalid raw tokens (`@PASS_MD5 ...@`).
- MD5 is cryptographically weak; here it is appropriate only for legacy-compat regression testing.
- Mixed password markers (`*`, `x`, templated hash) can expose parser/normalization inconsistencies.
- Large static fixture may hide accidental ordering/canonicalization regressions if test checks exact text output.

**Study notes**
- Verify where `@PASS_MD5` is expanded and what plaintext/hash mapping is expected.
- Confirm whether test asserts full-file equality or targeted field updates.
- Cross-check with the corresponding test input to identify which groups should be modified vs. untouched.

