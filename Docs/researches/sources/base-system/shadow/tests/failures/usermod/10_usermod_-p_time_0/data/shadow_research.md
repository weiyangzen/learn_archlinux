# Research: sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/data/shadow

Source group: `group-005623-9bb49d01aa8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/data/passwd`

- **Purpose**
  - Fixture input for a `usermod` failure test case (`-p` + `time_0` scenario), representing `/etc/passwd` state before/after the tested action (exact phase depends on harness logic outside this file).

- **Important symbols / configuration**
  - Standard 7-field `passwd` records: `name:passwd:uid:gid:gecos:home:shell`.
  - Most system users use `x` in field 2 (password expected in `shadow`).
  - Target-like account appears to be `foo`:  
    - `foo:foopass:1000:1000::/home/foo:/bin/false`
    - Notable because password text is directly in `passwd` (non-`x`), unlike other entries.

- **Dependencies**
  - Paired with same-directory `shadow` fixture; username alignment across both files is critical.
  - Consumed by shadow test harness and `usermod` account parsing behavior.

- **Integration role**
  - Provides account identity, UID/GID, and shell/home metadata for the test environment.
  - `foo` likely acts as the mutation target for `usermod -p` behavior checks.

- **Risks / edge cases**
  - Inconsistent password storage model (`x` for most users, literal `foopass` for `foo`) may intentionally stress migration/compat paths.
  - Any parser assumptions that all entries use `x` could break on this fixture.

- **Study notes**
  - Check harness assertions for whether `foo` is expected to remain in mixed mode or be normalized.
  - Confirm whether this file is “input baseline” or “expected final” in the failure test flow.

---

## FILE: `sources/base-system/shadow/tests/failures/usermod/10_usermod_-p_time_0/data/shadow`

- **Purpose**
  - Companion `/etc/shadow` fixture for the same `usermod -p time_0` failure test.

- **Important symbols / configuration**
  - Standard 9-field `shadow` records: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - Most system accounts are locked (`*` or `!`) with typical aging values (`12977:0:99999:7`).
  - `foo` entry is key:
    - `foo:foopass::0:99999:7:::`
    - `lastchg` is **empty** (field 3 blank), while `min=0`, `max=99999`, `warn=7`.

- **Dependencies**
  - Must stay consistent with `passwd` fixture usernames (especially `foo`).
  - Exercised by `usermod` password-update logic and shadow aging-field handling.

- **Integration role**
  - Encodes password hash/text and aging metadata used to validate `usermod -p` behavior around “time 0” handling.

- **Risks / edge cases**
  - Empty `lastchg` is a high-signal edge condition; code that treats `0` and empty as equivalent/non-equivalent may diverge.
  - Plaintext-like `foopass` in `shadow` is intentionally non-production-like and could expose weak assumptions in validation paths.

- **Study notes**
  - Verify expected post-command `lastchg` semantics in this test family (`""` vs `0`), since directory name suggests a boundary at epoch day 0.
  - Cross-check nearby tests for variants (`time_1`, nonzero day, hash format) to map intended regression surface.

