# Research: `sources/arch-packaging/pacman/doc/PKGBUILD.5.asciidoc`

## Purpose
Authoritative PKGBUILD specification for package metadata, dependency modeling, build phases, split packages, install scripts, and VCS sources.

## Important Symbols / Config
- Mandatory baseline: `pkgname`, `pkgver`, `pkgrel`, `arch`
- Rich metadata/directives: `epoch`, `source`, `validpgpkeys`, checksums arrays, `depends`/`makedepends`/`checkdepends`, `provides`, `conflicts`, `replaces`, `options`, `xdata`
- Lifecycle functions: `verify()`, `prepare()`, `build()`, `check()`, `package()`
- Split-package control: `pkgbase`, `package_<split>()`, per-split overrides
- Install script hooks: `pre_install`, `post_install`, `pre_upgrade`, `post_upgrade`, `pre_remove`, `post_remove`
- VCS source grammar: `directory::url#fragment?query` with VCS-specific fragment keys

## Dependencies
- Referenced by `makepkg(8)` and `makepkg.conf(5)` semantics.
- Includes sample via `include::PKGBUILD-example.txt[]`.
- Cross-links `pacman(8)` for version and config behavior.

## Integration Role
Defines the central contract between packager-authored Bash build scripts and makepkg/pacman tooling.

## Risks
- High complexity and many optional arrays increase risk of subtle metadata errors.
- Arch-specific array variants must match corresponding integrity arrays.
- `startdir` is explicitly deprecated; legacy PKGBUILDs may still rely on it.

## Study Notes
- Documentation clarifies that split package `depends` are not used for pre-build dependency checks; global dependency arrays remain critical.
