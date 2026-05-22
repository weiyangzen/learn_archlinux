# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/distcc.sh.in

## Purpose
Requires `distcc` when distributed compilation is enabled via build options.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_DISTCC_SH`: include guard.
- `executable_functions+=('executable_distcc')`.
- `executable_distcc()`: uses `check_buildoption "distcc" "y"`; then checks `type -p distcc`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `distcc`.

## Integration role
Preflight validator for distributed compile path in makepkg.

## Risks
- Only validates command presence; does not detect unreachable distcc hosts or misconfiguration.

## Study notes
Structure is nearly identical to `ccache.sh.in` and `sccache.sh.in`, differing only in option key, binary name, and error text.
