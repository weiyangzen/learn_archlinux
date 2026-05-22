# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/install.sh.in

- Purpose: Checks `install` script references exist for global and split-package scopes.
- Important symbols/config: `lint_install`; builds `install_list` from global `install` plus `package_<pkg>()` overrides.
- Dependencies: `lint_pkgbuild/util.sh` (`check_files_exist`), `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Prevents broken `.install` hooks from shipping in package metadata.
- Risks: `extract_function_variable` result is appended unconditionally; empty values are tolerated and filtered implicitly by `check_files_exist` guard.
- Study notes: Uses same temporary `pkgname` rebinding pattern as changelog lint to mirror actual package() execution context.
