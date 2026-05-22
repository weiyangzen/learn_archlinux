# Research: sources/arch-packaging/pacman/scripts/libmakepkg/integrity/generate_checksum.sh.in

## Purpose
Implements checksum generation helpers for `makepkg` source integrity metadata. It emits shell array definitions (`<algo>sums` and `<algo>sums_<arch>`) that are typically pasted back into `PKGBUILD` files.

## Important symbols and config
- `LIBMAKEPKG_INTEGRITY_GENERATE_CHECKSUM_SH`: include guard for idempotent sourcing.
- `MAKEPKG_LIBRARY`: base path to libmakepkg modules (defaults to `@libmakepkgdir@`).
- `generate_one_checksum(integ, arch?)`: builds checksum arrays for generic or per-arch source arrays.
- `generate_checksums([algos...])`: main entry; validates requested algorithms against `known_hash_algos`.
- `SKIP` sentinel: assigned for signature sidecar files and VCS sources without protocol-specific checksum functions.

## Dependencies
- Sourced modules:
- `util/message.sh` (logging/error output)
- `util/pkgbuild.sh` (source array helpers and URI parsing helpers)
- `util/schema.sh` (`known_hash_algos`)
- Runtime commands/utilities:
- `${integ}sum` tools (e.g., `sha256sum`)
- Protocol hooks such as `calc_checksum_git` when available

## Integration role
Part of libmakepkg `integrity` module. Called during checksum generation workflows (`makepkg -g` style behavior) to produce deterministic integrity arrays aligned with `source`/`source_$arch` entries.

## Risks and edge cases
- Hard exits (`exit 1`) on algorithm validation or checksum calculation failure can terminate larger flows immediately.
- Assumes checksum binaries `${integ}sum` exist in PATH for chosen algorithms.
- VCS and signature files are represented as `SKIP`; downstream verification must interpret this consistently.
- Missing source files trigger `missing_source_file`, so generation depends on fully fetched sources.

## Study notes
- Output formatting uses `printf %n` to align multiline checksum arrays cleanly.
- Protocol dispatch is extension-friendly: if `calc_checksum_<proto>` exists, it is used automatically.
- `generate_checksums` handles both global and architecture-specific source arrays in one pass.
