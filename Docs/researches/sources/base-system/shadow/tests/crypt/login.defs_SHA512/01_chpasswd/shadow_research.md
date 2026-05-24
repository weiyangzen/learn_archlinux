# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA512/01_chpasswd/shadow

Source group: `group-005162-25f2620df4c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/01_chpasswd/shadow`

**Purpose**
- Test fixture for Shadow’s `chpasswd` crypto behavior under a `login.defs_SHA512` scenario.
- Represents a `/etc/shadow`-style dataset with mostly locked system accounts plus test-target entries.

**Important symbols / configuration**
- `root:$1$...` uses `$1$` (MD5-crypt format), likely as a pre-existing baseline hash.
- `nobody:@PASS_SHA512 test@:@TODAY@:0:99999:7:::` contains template markers:
  - `@PASS_SHA512 test@` suggests expected SHA-512-derived password field substitution.
  - `@TODAY@` suggests dynamic replacement of “last password change day”.
- `*` and `!` markers on many accounts indicate disabled/locked passwords, common in shadow fixtures.
- Aging fields (`0:99999:7`) are consistently set and likely part of expected-output stability.

**Dependencies**
- Depends on test harness token substitution for placeholders (`@...@`).
- Depends on Shadow password parsing/serialization semantics (`name:passwd:lastchg:min:max:warn:inactive:expire:flag`).
- Indirectly tied to `login.defs` crypt settings (SHA512 expectation in this test path).

**Integration role**
- Serves as deterministic input/expected data for `tests/crypt/.../01_chpasswd`.
- Validates that password update logic respects configured hash method and date handling without disturbing unrelated account entries.

**Risks / edge cases**
- Placeholder substitution failures could produce false negatives/positives.
- Mixed hash schemes (`$1$` present while SHA512 is tested) may confuse readers but likely intentional for regression coverage.
- Hard-coded aging values can make tests brittle if policy defaults change.

**Study notes**
- Compare this file with sibling fixture files in the same test case to determine whether it is input, expected output, or both at different stages.
- Trace where `@PASS_SHA512 ...@` and `@TODAY@` are expanded in the test scripts to confirm exact assertion logic.

