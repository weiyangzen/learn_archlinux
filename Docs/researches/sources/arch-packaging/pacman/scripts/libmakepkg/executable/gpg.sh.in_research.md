# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/gpg.sh.in

## Purpose
Validates `gpg` availability for package signing and/or source signature verification.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_GPG_SH`: include guard.
- `executable_functions+=('executable_gpg')`.
- `executable_gpg()`: accumulates failures in `ret` instead of immediate return.
- Signing condition: explicit `SIGNPKG=y` or implicit buildenv sign (`check_buildenv "sign" "y"`).
- Verification condition: `! SKIPPGPCHECK` and `source_has_signatures`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `gpg`.
- Runtime helper: `source_has_signatures`.

## Integration role
Central cryptographic tool preflight check covering both outbound package signing and inbound trust verification.

## Risks
- Same binary is checked in two branches; code tolerates duplicate error paths via shared `ret`, but output may repeat in some scenarios.
- Presence check cannot catch keyring or trust configuration errors.

## Study notes
This is one of the few executable modules with multi-branch logic and a nontrivial return accumulator.
