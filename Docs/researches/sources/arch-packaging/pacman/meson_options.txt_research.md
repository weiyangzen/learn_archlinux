# Research: sources/arch-packaging/pacman/meson_options.txt

## Purpose
Declares configurable Meson build options controlling behavior, paths, features, and tooling.

## Important Symbols / Config
- Build behavior:
- `use-git-version`, `buildstatic`.
- Path/file naming:
- `root-dir`, `pkg-ext`, `src-ext`, `scriptlet-shell`, `ldconfig`, `buildscript`, `datarootdir`, `keyringdir`, `makepkg-template-dir`, `debug-suffix`.
- Feature toggles:
- `doc` (feature), `doxygen` (feature), `curl` (feature), `crypto` (`openssl|nettle`), `gpgme` (feature), `i18n` (bool), `file-seccomp` (feature).

## Dependencies
- Meson option parser and corresponding logic in `meson.build`.

## Integration Role
Defines stable external configuration interface used by packagers/CI to tailor pacman builds.

## Risks
- Incorrect option combinations can silently disable expected capabilities.
- Some descriptions are terse (`datarootdir` marked `FIXME`), increasing ambiguity for downstream builders.

## Study Notes
- Most options feed directly into generated config and install paths; changes are packaging-impacting.
