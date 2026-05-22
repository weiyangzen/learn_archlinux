# Research: sources/arch-packaging/pacman/scripts/libmakepkg/buildenv/compiler.sh.in

## Purpose
Configures compiler wrapper tools for build acceleration/distribution: `ccache`, `distcc`, and `sccache`.

## Important Symbols And Config
- `build_options+=('ccache' 'distcc' 'sccache')`: registers supported buildenv toggles.
- `buildenv_functions+=('buildenv_ccache' 'buildenv_distcc' 'buildenv_sccache')`: ordered hook registration.
- `using_ccache=0`: state flag used by `distcc` integration path.
- `buildenv_ccache()`: prepends `/usr/lib/ccache/bin` to `PATH` when enabled.
- `buildenv_distcc()`: either sets `CCACHE_PREFIX` with resolved `distcc` path and `CCACHE_BASEDIR="$srcdir"`, or prepends `/usr/lib/distcc/bin` if ccache is not in use.
- `buildenv_sccache()`: enforces incompatibility with `ccache` and `distcc`; prepends `/usr/lib/sccache/bin` to `PATH`.

## Dependencies
- Sources `util/option.sh` for `check_buildoption`.
- Uses `error`/`gettext` functions expected from globally sourced makepkg utility stack.
- Runtime variables: `PATH`, `CCACHE_PREFIX`, `CCACHE_BASEDIR`, `DISTCC_HOSTS`, `srcdir`.

## Integration Role
Acts as a policy and environment setup layer for compiler caching/distributed builds. It coordinates mutually exclusive features and exports env vars consumed by compiler wrapper binaries.

## Risks
- Hard-coded wrapper directories (`/usr/lib/*/bin`) assume distro layout.
- `sccache` sets `using_sccache=1` without local declaration; relies on external consumers or global permissiveness.
- If `distcc` is enabled with ccache, correctness depends on `type -p distcc` resolving a valid binary.

## Study Notes
- `check_buildoption` checks `BUILDENV` then PKGBUILD `options`, so package-level options can force-enable/disable wrappers.
- Incompatibility checks are explicit only for `sccache`; ccache+distcc is intentionally supported via `CCACHE_PREFIX` composition.
