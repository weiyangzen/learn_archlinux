## File
`sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-archlinux-tarball/nvchecker.assert.toml`

## Purpose
This fixture defines nvchecker tracking rules for the `devtools` upstream repository. In test context, it asserts how version discovery should be configured for a Git-tag-based source.

## Important Symbols And Config
- `[devtools]`: named nvchecker section keyed to the package/component under test.
- `source = "git"`: version source backend is Git tags/refs.
- `git = "https://gitlab.archlinux.org/archlinux/devtools.git"`: canonical upstream repository.
- `prefix = "v"`: expected tag format prefix, aligning with tags like `v1.1.1`.

## Dependencies
- Depends on nvchecker semantics for Git source probing and prefix stripping/matching.
- Depends logically on the companion `PKGBUILD` using `pkgver` values that correspond to `v`-prefixed tags.

## Integration Role
This assert file complements the fixture `PKGBUILD` to validate end-to-end version metadata behavior:
- nvchecker discovers candidate versions from Git tags,
- packaging metadata (`pkgver`) is expected to map to those tags via `prefix = "v"`.

## Risks
- If upstream changes tag scheme (drops/changes `v` prefix), this fixture becomes stale and can fail tests that assume the old convention.
- Git URL host or project path changes would silently invalidate tracking until tests are updated.

## Study Notes
- Small but high-signal fixture: only four lines express the core version-source contract.
- The file is not a general nvchecker config; it is tightly scoped to deterministic fixture behavior in tests.

