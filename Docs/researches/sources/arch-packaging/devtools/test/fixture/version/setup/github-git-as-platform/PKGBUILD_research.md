# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-git-as-platform/PKGBUILD

## Purpose
This `PKGBUILD` is a version/setup test fixture for `devtools`, focused on a GitHub VCS source expressed with `git+...#tag=$_commit`. It represents the “GitHub as platform” mapping case where release tracking may be interpreted via GitHub metadata rather than raw git URL semantics.

## Important symbols and configuration
- `pkgname=minisign`
- `pkgver=0.11`, `pkgrel=1`
- `_commit=feefda7af87f64342bd07bf446ceb0467cbd0fb4` (commented as derived from `git rev-parse $pkgver`)
- `source=("git+https://github.com/jedisct1/minisign.git?signed#tag=$_commit")`
- `sha512sums=('SKIP')` (typical for VCS fixtures)
- `validpgpkeys=(54A2B8892CC3D6A597B92B6C210627AABA709FE1)`
- `package()` is a no-op (`:`), confirming fixture-only intent.

## Dependencies
Declared package metadata:
- Runtime: `depends=('libsodium')`
- Build-time: `makedepends=('cmake' 'git')`

Fixture behavior additionally depends on:
- GitHub repository `jedisct1/minisign`
- Parser logic that can map git+GitHub URLs into expected nvchecker source style.

## Integration role
Located under `sources/arch-packaging/devtools/test/fixture/version/setup/...`, this file provides input for tests that extract or normalize version-check configuration from PKGBUILD source arrays.

## Risks and edge cases
- Tag selector mismatch risk: `#tag=$_commit` uses a commit hash variable in a tag position; if tooling strictly treats this as tag-only, behavior may diverge.
- Fixture realism risk: metadata fields are valid but synthetic; should not be treated as production packaging guidance.
- `sha512sums=('SKIP')` is acceptable for test fixtures but insecure for release artifacts.

## Study notes
- Core signal is the GitHub-hosted git source syntax and how test logic classifies it.
- The companion `nvchecker.assert.toml` indicates expected normalization outcome (`source = "github"`).
