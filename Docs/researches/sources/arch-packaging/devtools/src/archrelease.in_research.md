# Research: sources/arch-packaging/devtools/src/archrelease.in

## Purpose
Legacy release helper (deprecated) for tagging and pushing package releases from canonical packaging repos.

## Important Symbols / Config
- Deprecation warning unless `_DEVTOOLS_COMMAND` is set.
- `-f` bypasses strict tag validation (`DEVTOOLS_VALID_TAGS`).
- Loads `PKGBUILD`, derives `pkgbase`, `pkgver`, and signed git tag via `get_tag_from_pkgver`.
- Enforces release from local `main` branch with valid `origin` (`GIT_PACKAGING_URL_SSH`).
- Existing-tag path: verifies signed tag and PKGBUILD checksum equality.

## Dependencies
`lib/common.sh`, `lib/valid-tags.sh`, git, `sha256sum`.

## Integration Role
Tag/push stage used by legacy release flow and still called from `commitpkg` for arch-specific release tags.

## Risks
- Strict branch/remote assumptions can block nonstandard repo layouts.
- If `-f` is used, incorrect target tags can be forced.

## Study Notes
Release safety is checksum- and signature-centric: it refuses to push mismatched PKGBUILD content under an existing tag.
