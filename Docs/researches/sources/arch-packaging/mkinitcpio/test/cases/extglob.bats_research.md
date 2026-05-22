# Research: sources/arch-packaging/mkinitcpio/test/cases/extglob.bats

## Purpose
This file performs syntax-level validation that key executable scripts parse cleanly when bash `extglob` is enabled.

## Important symbols and config
- Test case: `@test "check for syntax errors"`.
- Local target list: `bash_scripts=(mkinitcpio lsinitcpio)`.
- Validation command: `bash -O extglob -n "${s}"`.
  - `-O extglob` forces parser mode matching runtime assumptions.
  - `-n` performs parse check without execution.

## Dependencies
- Bats with `bats-support`.
- Bash interpreter with extglob option support.
- Repository scripts: `mkinitcpio`, `lsinitcpio` in current test working context.

## Integration role
- Early guardrail for parser regressions in top-level shell entrypoints.
- Complements behavior-heavy tests by isolating shell grammar failures before runtime.

## Risks and edge observations
- Only syntax is tested, not semantic correctness.
- Scope is limited to two scripts; helper/install fragments are out of scope.
- No explicit assertion wrappers; failure relies on command exit status inside loop.

## Study notes
- This is a fast, low-noise CI gate useful for catching broken quoting, extglob misuse, or accidental bash-incompatible edits.
