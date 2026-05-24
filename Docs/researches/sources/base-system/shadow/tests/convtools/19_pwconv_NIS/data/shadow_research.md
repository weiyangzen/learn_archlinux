# Research: sources/base-system/shadow/tests/convtools/19_pwconv_NIS/data/shadow

Source group: `group-005083-e2c22698c718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/data/passwd`

- **Purpose**: Fixture `/etc/passwd` input for `pwconv`-related NIS test case (`19_pwconv_NIS`), mixing normal local accounts with NIS control entries.
- **Important symbols/configuration**:
  - `x` in password field indicates shadow-backed passwords.
  - `+:::::::` and `-bar::::::::` are NIS-style inclusion/exclusion markers; this is the key NIS behavior under test.
  - Service/system accounts use low UIDs and mostly `/bin/sh`; `Debian-exim` and `foo` use `/bin/false`.
  - `foo` has UID/GID `1000`, empty GECOS and home (`:::`), useful for edge parsing.
- **Dependencies**:
  - `pwconv` parser behavior for classic passwd format plus NIS `+/-` entries.
  - Test harness must supply this file as conversion input (likely via temp root or fixture copy).
- **Integration role**:
  - Baseline account DB that should be reconciled with companion `shadow` fixture during conversion.
  - Validates that NIS tokens do not break account/shadow synchronization.
- **Risks**:
  - NIS `+/-` syntax is legacy; parser behavior can vary across libc/tools.
  - Empty fields (`foo`) may trigger implementation-specific defaults or failures.
  - Hard-coded account list may become brittle if test expectations assume exact ordering/content.
- **Study notes**:
  - Compare with expected post-`pwconv` outputs in this test directory to confirm intended treatment of `+/-` lines.
  - Check whether `pwconv` should ignore, preserve, or transform NIS marker entries.

### `sources/base-system/shadow/tests/convtools/19_pwconv_NIS/data/shadow`

- **Purpose**: Companion `/etc/shadow` fixture for the same NIS-focused `pwconv` test, providing existing shadow state.
- **Important symbols/configuration**:
  - `@TODAY@` placeholder in last-change field suggests runtime token substitution by the test harness.
  - Most accounts use `x` as placeholder hash value; `Debian-exim` uses `!` (locked account).
  - `foo` has explicit hash `$1$foogroupPassword` (MD5-crypt style), testing preservation/handling of real hashes.
  - Aging fields are uniform: `0:99999:7` with empty inactive/expire/reserved fields.
- **Dependencies**:
  - Harness preprocessing step replacing `@TODAY@`.
  - `pwconv`/shadow utilities must parse standard 9-field shadow format.
- **Integration role**:
  - Acts as pre-existing shadow DB paired with the passwd fixture to verify merge/update behavior (especially with NIS-related passwd content).
- **Risks**:
  - If `@TODAY@` replacement fails, parser will reject non-numeric date field.
  - MD5-crypt hash may be unsupported/disabled in hardened environments, affecting reproducibility.
  - Uniform aging defaults can hide edge cases (no per-user aging variation tested here).
- **Study notes**:
  - Confirm how expected outputs treat `x` entries versus concrete hash/lock markers.
  - Review test driver for token replacement timing and date computation assumptions.

