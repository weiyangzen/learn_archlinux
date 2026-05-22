# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball-as-platform/PKGBUILD

## Purpose
This `PKGBUILD` is a test fixture for devtools version-detection workflows. It models a package (`git-smash`) where the primary source tarball comes from a GitHub archive URL path (`/archive/${pkgver}/...`) while signature material is fetched from GitHub releases. The mixed source style is useful for validating tooling behavior around GitHub tarball URL parsing.

## Important symbols and config
- `pkgname=git-smash`, `pkgver=0.1.0`, `pkgrel=1`: core package identity and version under test.
- `url='https://github.com/anthraxx/git-smash'`: canonical upstream reference used to build `source` URLs.
- `arch=('x86_64')`: architecture scope for fixture realism.
- `depends=('glibc' 'gcc-libs' 'git')`, `makedepends=('cargo' 'scdoc')`, `optdepends=(...)`: representative runtime/build metadata.
- `source=( ${url}/archive/${pkgver}/${pkgname}-${pkgver}.tar.gz ... )`: key fixture behavior; not using `v` prefix in archive path.
- `source+=( ${url}/releases/download/${pkgver}/...sig )`: release signature companion artifact.
- `sha512sums` and `b2sums`: first item pinned, second `SKIP` for `.sig` file.
- `validpgpkeys=('E240B57E2C4630BA768E2F26FC1B547C8D8172C8')`: expected signer identity.
- `package() { : }`: intentionally no-op packaging function, emphasizing fixture use over build output.

## Dependencies
- Functional packaging metadata ties to Arch build tooling semantics (`makepkg` fields).
- External dependency on upstream GitHub repository/tag layout for archive and release URLs.
- Cryptographic trust dependency via provided PGP key and detached signature path.

## Integration role
- Lives under `devtools/test/fixture/version/setup/...`, so it is designed for automated tests, not distribution packaging.
- Pairs with `nvchecker.assert.toml` in the same fixture directory to cross-check expected version source interpretation between PKGBUILD and nvchecker assertion data.

## Risks
- Archive URL pattern may drift if GitHub changes archive naming conventions, breaking fixture assumptions.
- `pkgver` path without `v` prefix may diverge from tag conventions, causing source mismatch if test logic assumes one form.
- Checksums and signature references can go stale if upstream artifacts are replaced or removed.

## Study notes
- This fixture specifically exercises “GitHub tarball as platform” logic: source inference comes from GitHub archive URLs, not only release assets.
- The no-op `package()` confirms the test concern is version/source parsing fidelity rather than build/install behavior.
