# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512/data/gshadow

Source group: `group-005718-0ff9036a6736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512/data/gshadow`

- **Purpose**: Test fixture for `shadow`’s `chgpasswd` grouptools test case focused on **group password handling with SHA-512** (`22_chgpasswd_password_SHA512`).
- **What this file is**: A mock `gshadow` database snapshot with many standard system groups and selected groups carrying password-related test markers.
- **Important symbols/config**:
  - `group:password:admins:members` layout matches `gshadow` format.
  - Most groups use `*` (locked/no usable group password).
  - `lp:@PASS_SHA512 test2@::` and `nogroup:@PASS_SHA512 test@::` are key test entries.
  - `@PASS_SHA512 ...@` appears to be a harness placeholder/token for SHA-512 password material (or expected value injection), not a literal production value.
  - `x` in `crontab` / `Debian-exim` is notable as a non-`*` marker and may exercise parser/compat behavior.
- **Dependencies**:
  - Depends on `chgpasswd` test harness logic that likely preprocesses `@...@` tokens.
  - Depends on companion fixture files in the same test case (typically `group`, input vectors, expected outputs).
  - Depends on `shadow` grouptools parsing semantics for `gshadow`.
- **Integration role**:
  - Serves as baseline/input state for an automated test validating that `chgpasswd` applies or verifies SHA-512 group password updates correctly.
  - The two tokenized groups (`lp`, `nogroup`) are likely the assertion focus; other groups provide realistic system noise.
- **Risks / fragility**:
  - Token syntax (`@PASS_SHA512 test2@`) is framework-specific; parser changes can silently break tests.
  - Distribution-specific group inventory can make fixture maintenance brittle if assumptions about default groups change.
  - Nonstandard markers like `x` may be misinterpreted if tool behavior changes across versions.
- **Study notes**:
  - Trace where `@PASS_SHA512 ...@` is expanded in the test framework to confirm exact expected hash/string form.
  - Compare with sibling tests for other hash algorithms to see how token conventions vary.
  - Validate whether assertions check literal file diff, functional auth behavior, or both.

