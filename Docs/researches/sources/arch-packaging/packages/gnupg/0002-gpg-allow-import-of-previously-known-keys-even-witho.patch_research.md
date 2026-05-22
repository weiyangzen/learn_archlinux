# Research: sources/arch-packaging/packages/gnupg/0002-gpg-allow-import-of-previously-known-keys-even-witho.patch

## Purpose
Allow importing UID-less certificates when they match an already-known primary key; skip only truly new UID-less keys.

## Important Symbols/Config
- Major edits in `g10/import.c:import_one_real`.
- Removes early hard-fail for missing `uidnode`.
- Defers UID validation until key insertion decision.
- Adds explicit branch: new key + no UID -> `stats->no_user_id++` and skip insert.

## Dependencies
- `delete_inv_parts`, `any_uid_left`, merge/import state handling.

## Integration Role
Makes key refresh/update resilient when incoming key material is partial but maps to existing cert.

## Risks
- More complex flow around filters/import stats; regressions possible if future upstream refactors import conditions.

## Study Notes
- Complements `0001` and test patch `0003` for bug 4393.
