# Research: sources/base-system/btrfs-progs/tests/build-tests.sh

## Purpose
Build-matrix script validating multiple configure options, crypto backends, targets, and sanitizer/debug build modes.

## Important symbols/config
- Optional first arg `--ccache` enables a local `.ccache` path.
- Repeated routines:
- `buildme_common()` runs `make clean-all`, `autogen.sh`, `configure`, `make` target.
- `build_make_targets()` checks default, static, busybox (`btrfs.box*`), and `library-test` targets.
- Covers configure switches like `--disable-convert`, `--disable-zoned`, `--with-crypto=<backend>`.
- Tests debug variants via make targets `D=1`, `D=asan`, `D=tsan`, `D=ubsan`.

## Dependencies
- Autotools flow (`autogen.sh`, `configure`), GNU make, configured toolchains/libraries.
- Root repo context (`configure.ac` check).

## Integration role
Pre-merge/build-health validation script, especially for portability and optional-feature combinations.

## Risks
- Long runtime and high resource usage due to broad matrix.
- Typo: exports `CLFAGS` (not `CFLAGS`) globally; local assignment still drives most calls.

## Study notes
- Emits grouped logs (`::group::`) suitable for CI log folding.
