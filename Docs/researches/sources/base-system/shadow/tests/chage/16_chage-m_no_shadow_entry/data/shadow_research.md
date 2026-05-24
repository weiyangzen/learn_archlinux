# Research: sources/base-system/shadow/tests/chage/16_chage-m_no_shadow_entry/data/shadow

Source group: `group-004595-4ef161a897f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/16_chage-m_no_shadow_entry/data/passwd`

- **Purpose**: Expected `/etc/passwd` after running `chage -m 12 bin` in this test case.
- **Important symbols/config**:
  - `bin` entry is `bin:x:2:2:...` (not `bin:*`), signaling passwd-side placeholder change once a shadow entry exists.
  - `foo:abc:1000:1000:...` remains unchanged here; this file is not validating password migration for `foo`.
  - System account set is Debian-like baseline fixture content.
- **Dependencies**:
  - Must align with paired expected `data/shadow`.
  - Consumed by `../../common/compare_file.pl` in `chage.test` for exact file comparison.
- **Integration role**:
  - Verifies `chage` updates account-aging metadata for `bin` without unintended edits to other passwd rows.
  - Together with `data/shadow`, validates split-account-database behavior (`passwd` marker + `shadow` aging fields).
- **Risks**:
  - Very brittle to formatting/order changes because comparison is file-level exact match.
  - Distribution-specific account list can cause portability issues if baseline fixtures differ.
- **Study notes**:
  - Key delta from initial config is `bin:*` -> `bin:x`; this is the main assertion point in this file.
  - Treat this as an output snapshot, not a generic passwd template.

## `sources/base-system/shadow/tests/chage/16_chage-m_no_shadow_entry/data/shadow`

- **Purpose**: Expected `/etc/shadow` after `chage -m 12 bin`, specifically when `bin` initially had no shadow entry.
- **Important symbols/config**:
  - New row appears: `bin:*::12:::::`
  - Shadow field layout used here: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - For `bin`, `min=12` is the tested result; `lastchg` is empty in this fixture for newly created entry.
- **Dependencies**:
  - Coupled with `data/passwd` expectation (`bin` passwd marker set to `x`).
  - Validated by `compare_file.pl` in test harness.
- **Integration role**:
  - Primary assertion artifact for test case “chage creates a shadow entry if there were none”.
  - Confirms `chage -m` can create missing shadow records, not only modify existing ones.
- **Risks**:
  - Uses hardcoded historical numeric values (`12977`, `12991`) for other accounts; harmless here but increases fragility if fixtures are regenerated inconsistently.
  - Empty `lastchg` for `bin` reflects expected implementation behavior in this test; behavior changes in upstream `chage` could break this snapshot.
- **Study notes**:
  - The significant change versus input config is the addition of `bin` line only.
  - Keep focus on `min`-days propagation (`-m 12`) and creation-path semantics (missing shadow entry).

