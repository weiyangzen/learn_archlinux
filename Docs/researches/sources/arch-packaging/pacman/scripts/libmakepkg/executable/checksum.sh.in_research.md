# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/checksum.sh.in

## Purpose
Ensures checksum tool binaries (for active algorithms) are present when generating or verifying integrity data.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_CHECKSUM_SH`: include guard.
- `executable_functions+=('executable_checksum')`: callback registration.
- `executable_checksum()`: runs when `GENINTEG` or checksum verification is active (`! SKIPCHECKSUMS`).
- `mapfile -t integlist < <(get_integlist)`: obtains enabled hash algorithms.
- For each algorithm `integ`, checks `${integ}sum` existence.

## Dependencies
- Sources: `util/message.sh`.
- Runtime functions from broader makepkg context: `get_integlist`.
- External binaries: hash programs like `sha256sum`, `b2sum`, etc.

## Integration role
Gatekeeper for integrity workflows before source processing; prevents later checksum stage failures.

## Risks
- Assumes algorithm naming maps to `<name>sum` binaries.
- Stops on first missing tool, so users may need multiple iterations to discover all missing commands.

## Study notes
Unlike single-tool modules, this one dynamically derives required executables from active integrity settings.
