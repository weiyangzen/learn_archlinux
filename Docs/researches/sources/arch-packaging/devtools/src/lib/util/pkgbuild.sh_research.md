# Research: sources/arch-packaging/devtools/src/lib/util/pkgbuild.sh

## Purpose
Implements mutation helpers for PKGBUILD version fields and integrity checksum blocks, using makepkg schema/hash knowledge where needed.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_PKGBUILD_SH`: include guard.
- `pkgbuild_set_pkgver(new_pkgver)`: validates exact `pkgver=<current>` line, warns if `pkgver()` function exists, replaces with `sed`.
- `pkgbuild_set_pkgrel(new_pkgrel)`: validates exact `pkgrel=<current>` line then replaces.
- `pkgbuild_update_checksums(status_file)`: generates new checksums via `makepkg_generate_integrity`, rewrites checksum arrays with `awk`, preserves file permissions by redirect-overwrite.
- Imported hash schema symbol: `known_hash_algos` from makepkg `schema.sh`.

## Dependencies
- Internal: `lib/common.sh`, `lib/util/makepkg.sh`.
- External files: `/usr/share/makepkg/util/message.sh`, `/usr/share/makepkg/util/schema.sh`.
- External binaries: `grep`, `sed`, `awk`, `mktemp`, `cat`.

## Integration Role
Serves as the write-path utility for automated release/version bump tooling and checksum refresh flows that need predictable PKGBUILD edits with guard rails.

## Risks
- Strict "non-standard declaration" checks reject PKGBUILDs with spacing/comments/alternative formatting.
- Requires caller to have sourced PKGBUILD so `pkgver/pkgrel` variables reflect target file state.
- Checksum rewrite logic is pattern-based; unusual formatting could evade replacement.
- Temporary-file workflow relies on writable `WORKDIR` and may leak intermediates on abrupt interruption.

## Study Notes
- Uses `set -eo pipefail` to surface pipeline errors.
- Inserts checksum block at EOF if none matched, giving fallback behavior for incomplete PKGBUILDs.
