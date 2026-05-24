# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/02_chgpasswd/gshadow

Source group: `group-005156-bed1ffaf941a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/02_chgpasswd/gshadow`

- **Purpose**
  - Test fixture for `gshadow` in a Shadow test case (`login.defs_SHA256-round-min/02_chgpasswd`).
  - Provides controlled group-shadow state for validating `chgpasswd` behavior under SHA256-related config conditions.

- **Important symbols / configuration**
  - File uses canonical `gshadow` record shape: `group:password:admins:members`.
  - Most system groups are set to `*` in the password field (`root`, `daemon`, `sudo`, etc.), representing non-usable/locked group passwords.
  - `nogroup` is the notable custom line: `nogroup:@PASS_SHA256 test@::`
    - This appears to be a test tokenized password field tied to the SHA256 scenario.
  - `crontab:x::` and `Debian-exim:x::` differ from `*`, likely intentional fixture variation for parser/behavior coverage.

- **Dependencies**
  - Consumed by Shadow test harness and `chgpasswd` test logic in this directory.
  - Semantically paired with related fixture files in the same test case (likely `group`, `login.defs`, and expected outputs), but only this file is provided here.

- **Integration role**
  - Acts as baseline input state for a crypt-policy test case.
  - Enables deterministic verification that group password updates/hashing rules are applied as expected when running `chgpasswd`.

- **Risks / edge cases**
  - Placeholder-like token `@PASS_SHA256 test@` is nonstandard; if test tooling/token substitution changes, this fixture can silently break expectations.
  - Mixed password markers (`*` vs `x`) can cause behavior differences if code under test treats them differently.
  - Heavy reliance on distro-style system groups means portability assumptions should be checked if tests run in non-Debian-like contexts.

- **Study notes**
  - Treat this as a **data fixture**, not production `gshadow`.
  - When analyzing test outcomes, prioritize how `nogroup` is transformed/validated after `chgpasswd` execution.
  - Compare this file with sibling fixture/expected-result files to confirm whether `@PASS_SHA256 test@` is a literal, marker, or substitution target.

