# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/18_chgpasswd_password_DES/data/gshadow

Source group: `group-005706-4c53b0955315`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/18_chgpasswd_password_DES/data/gshadow`

**Purpose**
- Test fixture for `gshadow` state in the `chgpasswd` DES-password scenario.
- Provides initial group-security entries used by the test harness before/while validating password update behavior.

**Important symbols / configuration**
- `gshadow` record shape is `group:passwd:admins:members`.
- Most groups use `*` in `passwd` (locked/unusable group password in fixture context).
- Two key test targets:
  - `lp:@PASS_DES test2@::`
  - `nogroup:@PASS_DES test@::`
- `@PASS_DES ...@` looks like a test placeholder token for DES-hash materialization (rather than a literal production hash).
- A few entries use `x` (`crontab`, `Debian-exim`), giving mixed password-field states in the same fixture.

**Dependencies**
- Consumed by Shadow test tooling around `grouptools/chgpasswd`.
- Relies on whatever test preprocessor/substitution step resolves `@PASS_DES ...@`.
- Coupled to `chgpasswd` parsing/serialization rules for `gshadow` format.

**Integration role**
- Acts as baseline input data for case `18_chgpasswd_password_DES`.
- Lets the suite verify DES-specific handling on selected groups while keeping a realistic full-group file backdrop.

**Risks**
- If placeholder substitution fails, test may read invalid password fields and fail for non-feature reasons.
- DES support/policy differences in `crypt`/system config can make this test brittle across environments.
- `gshadow` colon-field structure is strict; minor formatting drift can break parsing.

**Study notes**
- Treat this as fixture data, not runtime config guidance.
- For full behavior understanding, cross-read this file with the same test case’s input/expected-output files and harness script (especially where `@PASS_DES` is resolved).

