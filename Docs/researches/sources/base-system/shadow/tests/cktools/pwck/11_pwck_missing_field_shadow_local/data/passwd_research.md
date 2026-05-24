# Research: sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/data/passwd

Source group: `group-004969-fa4538d50d47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/data/passwd`
- **Purpose**: Local `passwd` fixture used as `pwck` input (`pwck tmp/passwd tmp/shadow`) in an interactive corruption-repair test.
- **Important symbols/configuration**:
  - Standard system users plus a test user: `foo:x:1000:1000::/home:/bin/sh`.
  - `foo` exists in `passwd` with minimal fields (empty GECOS), so shadow consistency checks are forced to consider this account.
- **Dependencies**:
  - Consumed by [`pwck.exp`](../pwck.exp) and validated by [`pwck.test`](../pwck.test).
  - Compared via `compare_file.pl` against `config/etc/passwd` (expected unchanged), and against `tmp/passwd` backup (original preserved).
- **Integration role**:
  - Provides the canonical account list that drives shadow reconciliation behavior for `foo`.
  - Acts as the “source of truth” when `pwck` decides whether a shadow entry is missing.
- **Risks / edge behavior**:
  - If `foo` is removed/renamed here, the scripted prompts in `pwck.exp` will no longer match.
  - Field-count/format changes can alter `pwck` diagnostics and break expect assertions.
- **Study notes**:
  - This fixture is intentionally stable and mostly valid; the test stress is on cross-file consistency with `shadow`, not on `passwd` corruption itself.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/11_pwck_missing_field_shadow_local/data/shadow`
- **Purpose**: Shadow fixture paired with the above `passwd`, crafted to trigger `pwck` interactive repair flow for user `foo`.
- **Important symbols/configuration**:
  - `foo:x:@TODAY@:0:99999:7:::` is the key test line.
  - `@TODAY@` is a template token expanded by `tests/common/compare_file.pl` to current epoch day.
  - Password field `x` is deliberately problematic for shadow semantics in this scenario, driving `invalid shadow password file entry`.
- **Dependencies**:
  - Parsed by `pwck` in `pwck.exp`.
  - `@TODAY@` requires `compare_file.pl` substitution during assertions.
  - Expected post-repair system shadow is `config/etc/shadow` (with normalized `foo` entry), while `tmp/shadow` must still match this original fixture.
- **Integration role**:
  - Supplies the malformed/local-shadow condition that the test name refers to (“missing field shadow local” behavior path).
  - Enables verification that `pwck` both reports and mutates files as expected (exit code `2`, “files have been updated” path).
- **Risks / edge behavior**:
  - Small textual edits (colon count, `foo` password token, prompt wording side effects) can change parser classification and break expect-script matching.
  - Time-token handling is fragile if comparison tooling changes; without `@TODAY@` expansion, assertions fail nondeterministically by date.
- **Study notes**:
  - This fixture is not standalone; its meaning is defined by scripted interaction order in `pwck.exp` and by dual comparison strategy in `pwck.test` (live files vs `tmp/` backups).

