# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/fakeroot.sh.in

## Purpose
Ensures `fakeroot` is available during build/package flows that need root-like filesystem metadata handling.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_FAKEROOT_SH`: include guard.
- `executable_functions+=('executable_fakeroot')`.
- `executable_fakeroot()`: executes when `SOURCEONLY` or `BUILDPKG` is true, then checks `type -p fakeroot`.

## Dependencies
- Source: `util/message.sh`.
- External binary: `fakeroot`.

## Integration role
Critical precondition for packaging steps that rely on fakeroot semantics.

## Risks
- No fallback path in this module; missing `fakeroot` is a hard error.
- Checks presence only, not whether fakeroot works in the current environment.

## Study notes
Compared to many siblings, this module does not source `util/option.sh` because gating is mode-based, not option-based.
