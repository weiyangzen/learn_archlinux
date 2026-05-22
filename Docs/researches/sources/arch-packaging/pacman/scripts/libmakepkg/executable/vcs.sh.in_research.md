# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/vcs.sh.in

## Purpose
Validates VCS client availability for VCS sources and checks whether missing clients are declared in dependency arrays.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_VCS_SH`: include guard.
- `executable_functions+=('executable_vcs')`.
- `get_vcsclient(proto)`: maps protocol handler prefix to client package from `VCSCLIENTS`; exits with `E_CONFIG_ERROR` on unknown protocol.
- `executable_vcs()` key flow:
- early return for `SOURCEONLY=1` (no VCS download expected).
- warns and returns success if `PACMAN_PATH` missing (cannot verify install requirements).
- aggregates `depends`, `makedepends`, plus `_$CARCH` variants via `get_pkgbuild_attribute`.
- iterates all sources from `get_all_sources_for_arch`, inspects protocol using `get_protocol`.
- for `bzr|fossil|git|hg|svn` protocols, checks tool presence; if absent, resolves client package and runs `check_deps`.
- when unresolved and dependency checking is enabled (`! NODEPS` or `VERIFYSOURCE && !DEP_BIN`), enforces client presence in dependency arrays via `in_array`.

## Dependencies
- Sources: `util/error.sh`, `util/message.sh`.
- External helpers/vars from makepkg runtime: `VCSCLIENTS`, `get_pkgbuild_attribute`, `get_all_sources_for_arch`, `get_protocol`, `check_deps`, `in_array`, error constants.
- External binaries: VCS tools (`git`, `svn`, `hg`, etc.) as needed per source protocol.

## Integration role
Most sophisticated executable check in this module set; links source URL protocols, local tool availability, and PKGBUILD dependency declarations.

## Risks
- Uses `exit` in helper/error paths, so misconfiguration can terminate makepkg early.
- Dependency membership check compares raw client string against aggregated dependency tokens; unusual dependency syntax can affect matching.
- If pacman path is unavailable, verification is downgraded to warning and may miss real dependency gaps.

## Study notes
This script acts as a policy bridge between source transport mechanisms and package metadata correctness, not just a binary existence probe.
