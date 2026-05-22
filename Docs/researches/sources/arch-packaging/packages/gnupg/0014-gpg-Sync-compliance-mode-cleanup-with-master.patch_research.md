# Research: sources/arch-packaging/packages/gnupg/0014-gpg-Sync-compliance-mode-cleanup-with-master.patch

## Purpose
Refactor compliance-mode option handling so each mode cleanly resets/reapplies policy knobs, matching upstream master behavior.

## Important Symbols/Config
- Large rewrite of `g10/gpg.c:set_compliance_option`:
  - canonical `oGnuPG` baseline initialization
  - other modes call baseline then override
- `main()` now initializes compliance by calling `set_compliance_option(oGnuPG)`.
- Docs update in `doc/gpg.texi`: last compliance option wins; ordering warning for `--allow-old-cipher-algos`.

## Dependencies
- All option fields tied to compliance (`dsa2`, digest/cipher defaults, S2K, UID rules, escape behavior).

## Integration Role
Makes compliance switching deterministic and avoids stale option carryover between modes.

## Risks
- High-impact behavior patch: subtle option-reset differences can change interoperability or security defaults.

## Study Notes
- Serves as structural base for later compliance patches (`0015`-`0019`).
