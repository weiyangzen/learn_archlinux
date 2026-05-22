# Research: `sources/arch-packaging/pacman/doc/PKGBUILD-example.txt`

## Purpose
Reference PKGBUILD example (GNU `patch`) embedded by `PKGBUILD.5` documentation.

## Important Symbols / Config
- Core variables: `pkgname`, `pkgver`, `pkgrel`, `pkgdesc`, `arch`, `url`, `license`
- Dependency sets: `depends`, `makedepends`, `optdepends`
- Source integrity: `source=(...{,.sig})`, `sha256sums=(hash 'SKIP')`
- Build lifecycle functions: `build()`, `package()`

## Dependencies
- Uses standard makepkg variables: `$srcdir`, `$pkgdir`, `$pkgname`, `$pkgver`.
- Referenced by `PKGBUILD.5.asciidoc` via `include::PKGBUILD-example.txt[]`.

## Integration Role
Acts as canonical onboarding sample for packagers reading the man page.

## Risks
- Example uses older architecture list (`i686` and `x86_64`), which may age with distro policy changes.

## Study Notes
- Shows idiomatic use of brace expansion in source array and explicit `DESTDIR` install staging.
