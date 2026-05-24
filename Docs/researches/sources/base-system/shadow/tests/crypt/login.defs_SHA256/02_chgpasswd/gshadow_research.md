# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256/02_chgpasswd/gshadow

Source group: `group-005159-5591dacb1f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256/02_chgpasswd/gshadow`

**Purpose**
- Test fixture for `gshadow` in a `shadow` test case focused on `chgpasswd` under `login.defs_SHA256`.
- Provides group-security state for many system groups plus a special `nogroup` entry used by the crypt/SHA256 scenario.

**Important symbols / configuration cues**
- `gshadow` record format here is `group:password:admins:members`.
- Most entries use `*` in password field (`root:*::`, etc.), indicating locked/non-usable group passwords.
- `crontab:x::` and `Debian-exim:x::` are notable non-`*` password markers.
- `nogroup:@PASS_SHA256 test@::` appears to be a test-token placeholder tied to SHA256 password handling (not a normal production hash string).

**Dependencies**
- Depends on shadow test harness semantics for tokenized fields like `@PASS_SHA256 ...@`.
- Coupled to `chgpasswd` behavior and `login.defs` crypto settings (specifically SHA256 in this test path).
- Implicitly depends on parser compatibility with colon-delimited `gshadow` entries and unusual password-field content.

**Integration role**
- Acts as controlled input and/or expected-state data for test `02_chgpasswd` in the SHA256 crypt test suite.
- Ensures group-password handling is validated without changing unrelated system-group entries.

**Risks / edge concerns**
- If token substitution/validation is not applied, `@PASS_SHA256 test@` could be interpreted literally and invalidate test intent.
- The `x` password markers may behave differently across tooling if assumptions differ from test harness expectations.
- Large static fixture can hide accidental drift if not compared carefully in test assertions.

**Study notes**
- Correlate this file with sibling fixtures (`group`, `shadow`, `passwd`, `login.defs`) in the same test directory to confirm whether it is pre-state or expected post-state.
- Trace where `@PASS_SHA256 ...@` is resolved in test scripts/macros to understand exact hash/salt matching rules.

