# Research: sources/arch-packaging/devtools/src/commitpkg.in

## Purpose
Legacy end-to-end release automation: validate package metadata/artifacts, commit repo changes, tag release, sign binaries, and upload to staging.

## Important Symbols / Config
- `check_pkgbuild_validity()`: rejects insecure source hash-only PKGBUILDs (`cksums`, `md5sums`, `sha1sums`).
- Enforces canonical repository specs via local git config (`devtools.version`, `devtools.variant`).
- Requires `main` branch and `PKGBUILD` presence.
- Exports `validpgpkeys` into `keys/pgp/` and stages them.
- Enforces license layout (`REUSE.toml`, `LICENSE`, `LICENSES/`) and `pkgctl license check`.
- Generates/stages `.SRCINFO`, auto-stages modified/deleted tracked files, commits with `upgpkg: <version>` template.
- Verifies built packages (`check_package_validity`), signs missing `.sig`, validates signatures.
- Calls `archrelease` for releasable arches, uploads packages/sigs with `rsync` to `$server:staging/$repo/`.

## Dependencies
`lib/common.sh`, `lib/util/srcinfo.sh`, makepkg util library, git, gpg, rsync, `pkgctl`, `export-pkgbuild-keys`, `archrelease`.

## Integration Role
Bridges VCS state, package QA, cryptographic signing, and release artifact transport; predecessor flow to `pkgctl release`.

## Risks
- Broad side effects (commit/tag/push/upload) in one command.
- Requires correctly configured signing environment and repo specs.
- Uses `eval` when parsing selected PKGBUILD file assignments for install/changelog fields.

## Study Notes
This script embodies strict release hygiene rules (licensing, checksums, VCS tracking, signatures) before artifact publication.
