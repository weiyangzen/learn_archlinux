# Research: sources/arch-packaging/pacman/proto/PKGBUILD-vcs.proto

## Purpose
Template PKGBUILD for version-control-source packages (`-git`, `-hg`, `-svn`, `-bzr`) where source is fetched from VCS and version is computed dynamically.

## Important Symbols and Configuration
- Naming convention: `pkgname=NAME-VCS` with comments indicating suffix substitutions.
- VCS dependency declaration in `makedepends=('VCS_PACKAGE')`.
- Relationship fields: `provides` and `conflicts` strip VCS suffix via `${pkgname%-VCS}`.
- `source=('FOLDER::VCS+URL#FRAGMENT')` documents VCS source syntax.
- `sha256sums=('SKIP')` reflects non-static source snapshots.
- Custom `pkgver()` includes examples for Bazaar/Git/Mercurial/Subversion to emit pacman-sortable versions.
- Standard lifecycle functions remain: `prepare()`, `build()`, `check()`, `package()`.

## Dependencies
- Required VCS client (`git`, `mercurial`, `subversion`, or `bzr`) plus standard autotools/make chain in template body.
- Pacman version comparison semantics are assumed when constructing `pkgver()` output.
- Optional patch workflow in `prepare()` assumes `${pkgname%-VCS}.patch` exists.

## Integration Role
Provides canonical guidance for Arch VCS package authors so development snapshots can coexist with stable packages while preserving upgrade ordering and dependency compatibility.

## Risks and Footguns
- `pkgver()` examples are mutually exclusive; keeping multiple `printf` lines would emit invalid multi-line versions.
- `sha256sums=('SKIP')` reduces integrity guarantees; acceptable for VCS packages but increases trust in transport/upstream.
- Incorrect `pkgver()` format can cause downgrade/upgrade ordering bugs.
- Template defaults (`./autogen.sh`, `./configure`) may not match actual project build system.

## Study Notes
- Most critical learning is version monotonicity: each new commit should produce a higher pacman version.
- `${pkgname%-VCS}` pattern is central to compatibility metadata for virtual provision and conflicts.
- Useful comparison point: static-source `PKGBUILD.proto` for checksum/signature differences.
