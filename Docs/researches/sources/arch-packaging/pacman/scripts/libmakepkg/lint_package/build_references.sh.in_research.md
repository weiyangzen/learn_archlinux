# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/build_references.sh.in

## Purpose
Implements a package lint hook (`warn_build_references`) for `makepkg` that scans installed package files for leaked absolute build paths (`$srcdir` and `$pkgdir`) and emits warnings when found.

## Important symbols and config
- `LIBMAKEPKG_LINT_PACKAGE_BUILD_REFERENCES_SH`: include guard to prevent double sourcing.
- `MAKEPKG_LIBRARY=${MAKEPKG_LIBRARY:-'@libmakepkgdir@'}`: resolves runtime library root (templated at install time).
- `source "$MAKEPKG_LIBRARY/util/message.sh"`: imports `warning` and gettext-aware messaging helpers.
- `lint_package_functions+=('warn_build_references')`: registers this check in lint execution pipeline.
- `warn_build_references()`: iterates `srcdir`/`pkgdir`, collects matching files via `find ... grep -l`, prints relative paths by stripping `$pkgdir/` prefix.

## Dependencies
- Runtime shell utilities: `find`, `grep`, `mapfile`, `printf`.
- Shared makepkg messaging stack from `util/message.sh`.
- Expects `pkgdir` and `srcdir` variables to be defined by caller environment.

## Integration role
This is one module in `libmakepkg/lint_package`; it contributes non-fatal diagnostics (warnings) used to catch reproducibility/privacy issues where build-system paths were embedded into shipped artifacts.

## Risks and edge cases
- `grep` scans all regular files; binary matches can still trigger warnings and may be noisy.
- Performance cost scales with file count/size due to full-tree content search.
- Uses literal path matching; if tooling rewrites or truncates paths, leaks may be missed.

## Study notes
- Return code is always `0`, so this check cannot fail package creation.
- Relative path output (`${refs[@]#"$pkgdir/"}`) improves readability for packagers reviewing lint output.
