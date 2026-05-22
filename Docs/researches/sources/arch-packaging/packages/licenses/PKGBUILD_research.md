# Research: `sources/arch-packaging/packages/licenses/PKGBUILD`

## Purpose
Primary Arch package recipe for `licenses`, assembling a curated set of SPDX license and exception texts plus generated identifier indexes.

## Important Symbols / Config
- Upstream pinning:
  - `_upstream_name=license-list-data`
  - `_upstream_version=3.24.0`
- Package identity:
  - `pkgname=licenses`
  - `pkgver=20240728`, `pkgrel=1`, `arch=(any)`
- Build dependency: `makedepends=(jq)`
- Fetch source tarball from SPDX GitHub release tag `v$_upstream_version`.
- `prepare()`:
  - Generates `known_spdx_license_identifiers.txt` from non-deprecated IDs in `json/licenses.json`.
  - Generates `known_spdx_license_exceptions.txt` from `json/exceptions.json`.
- `package()`:
  - Installs explicit allowlisted `standard_licenses` text files to `/usr/share/licenses/spdx/`.
  - Installs explicit allowlisted `standard_exceptions` to `/usr/share/licenses/spdx/exceptions/`.
  - Installs generated known-ID lists into `/usr/share/licenses/`.

## Dependencies
- Runtime output depends on upstream SPDX archive contents under `text/` and `json/`.
- Uses `jq` for deterministic JSON field extraction during build.
- Integrity bound by SHA-512 and BLAKE2 checksums in recipe metadata.

## Integration Role
Supplies canonical license text assets used broadly across Arch packaging and compliance workflows, while also publishing machine-consumable known SPDX identifier/exception lists.

## Risks
- Hardcoded allowlists (`standard_licenses`, `standard_exceptions`) can lag upstream additions/removals.
- Missing files in upstream `text/` for allowlisted entries will fail install step.
- `prepare()` loop style (`for license in $(...)`) assumes whitespace-safe tokens; SPDX IDs are safe today but pattern is generally shell-fragile.
- Dual versioning (`pkgver` date vs `_upstream_version`) requires maintainer discipline to prevent ambiguity.

## Study Notes
- Package intentionally installs a curated subset of text files but complete non-deprecated identifier list metadata.
- `license=(LicenseRef-None)` indicates metadata convention rather than distribution of a single license text.
