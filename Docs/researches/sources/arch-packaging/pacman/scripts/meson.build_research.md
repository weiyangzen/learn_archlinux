# Research: sources/arch-packaging/pacman/scripts/meson.build

## Purpose
Meson build specification for generating and installing pacman script executables, wrappers/symlinks, completion files, and pkg-config metadata.

## Important symbols/config
- `wrapped_scripts`: generated internal scripts (`makepkg.sh.in`, `pacman-db-upgrade.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`) installed to internal `BINDIR`.
- `scripts`: direct public script generation (`makepkg-template.pl.in`) installed to option `bindir`.
- `SCRIPT_EDITOR`: helper script generated from `build-aux/edit-script.sh.in`, then used to rewrite templates with substitutions and permissions.
- `script_wrappers` array tracks shortname, built target, and build dir for wrapper generation usage.
- Special handling:
  - Captures built `repo-add` target and creates both install-time and build-time symlink targets for `repo-remove` and `repo-elephant`.
- Installs:
  - `libmakepkg.pc` via `configure_file(...)` into `DATAROOTDIR/pkgconfig`.
  - Bash completion (`pacman`) and symlinks (`pacman-key`, `makepkg`).
  - Zsh completion (`_pacman`).

## Dependencies
- Depends on project-level Meson variables (`substs`, `BINDIR`, `LIBMAKEPKGDIR`, `PACKAGE_VERSION`, `MESON_MAKE_SYMLINK`, etc.).
- Includes `subdir('libmakepkg')` to build/install shell library stack.

## Integration role
- Build-time source of truth for transforming `.in` templates into runnable scripts.
- Encodes command-name compatibility (`repo-add`/`repo-remove` alias behavior) expected by runtime scripts.

## Risks
- Misconfigured install directories can split wrappers/internal scripts in incompatible paths.
- Symlink creation is duplicated for build tree and install tree; mismatches can cause test/runtime divergence.

## Study notes
- Distinguishes between directly installed scripts and wrapped/internal script strategy, mirroring pacman’s in-tree wrapper model.
