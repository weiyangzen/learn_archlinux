# Research: sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/data/usage.out

Source group: `group-007840-205a6e03e138`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/data/passwd`
- **Purpose**: Test fixture `/etc/passwd` baseline for a `useradd` test where default `GROUP` config is invalid.
- **Important symbols/config**:
  - Standard system accounts plus `foo:x:1000:100::/tmp/foo:/bin/foobar`.
  - `foo` has primary GID `100`, which helps verify fallback behavior when configured default group is unusable.
- **Dependencies**:
  - Parsed by `useradd`/NSS account logic during test execution.
  - Must be consistent with fixture `shadow` entry for `foo`.
- **Integration role**:
  - Provides deterministic identity/group landscape so test can isolate behavior of invalid `GROUP` setting from `/etc/default/useradd`.
- **Risks**:
  - If any group mappings in companion `group` fixture differ, result may reflect fixture mismatch rather than intended invalid-default-group path.
  - Nonstandard shell (`/bin/foobar`) may trigger unrelated failures in stricter environments if accidentally validated.
- **Study notes**:
  - Focus on whether created/modified user keeps expected primary group despite invalid configured default.
  - Check if test expects existing user state vs. creation-from-empty semantics.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/data/shadow`
- **Purpose**: Companion `/etc/shadow` fixture to keep account DB complete and realistic for the same test scenario.
- **Important symbols/config**:
  - `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder, likely substituted at runtime for stable date-dependent assertions.
  - Most system users use locked password markers (`*`/`!`).
- **Dependencies**:
  - Consumed with `passwd` fixture by test harness/user database tooling.
  - Depends on preprocessing that replaces `@TODAY@`.
- **Integration role**:
  - Ensures password-aging fields exist so `useradd` warning-path test runs in a normal account database context, not a degenerate one.
- **Risks**:
  - If placeholder substitution fails, test may fail for parsing reasons unrelated to invalid `GROUP`.
  - Mismatch with `passwd` usernames causes noisy failures that can hide the intended warning check.
- **Study notes**:
  - Confirm whether test asserts on shadow date fields or only on stderr text.
  - Verify no hidden dependency on account lock state for `foo`.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/36_useradd_default_GROUP_invalid_GID/data/usage.out`
- **Purpose**: Expected diagnostic output for invalid `GROUP` configuration path.
- **Important symbols/config**:
  - Exact expected lines:
    - `useradd: group '3000' does not exist`
    - `useradd: the GROUP= configuration in /etc/default/useradd will be ignored`
  - Captures both root cause and fallback policy.
- **Dependencies**:
  - Compared by harness against actual stderr/stdout (usually strict text/ordering match).
  - Depends on locale and message catalog stability.
- **Integration role**:
  - Core oracle for this test case: validates graceful handling (warn + ignore config) rather than hard failure.
- **Risks**:
  - Message wording changes upstream can break test without behavioral regression.
  - If output stream routing changes (stderr vs stdout), comparison may fail.
- **Study notes**:
  - Check harness matching mode (exact/full vs substring); brittle exact matches may need guarding if translations/localization are enabled.
  - This output implies continuation behavior after warning; verify useradd exit status expectations elsewhere in test case.

