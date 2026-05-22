# Research: sources/arch-packaging/pacman/scripts/libmakepkg/integrity/verify_signature.sh.in

## Purpose
Provides PGP signature verification for makepkg source inputs, covering both detached signatures and signed git references.

## Important symbols and config
- `LIBMAKEPKG_INTEGRITY_VERIFY_SIGNATURE_SH`: include guard.
- `check_pgpsigs(mode?)`: orchestrates signature checks and trust/policy evaluation.
- `filter_gnupg_statusfile()`: whitelists GnuPG status tokens to avoid unsafe/binary-bearing records.
- `verify_file_signature(netfile, statusfile)`: verifies detached signature files against matching source payloads.
- `verify_git_signature(netfile, statusfile)`: verifies signed git commit/tag/branch refs when URI query is `signed`.
- `parse_gpg_statusfile(statusfile)`: interprets GOODSIG/EXPSIG/ERRSIG/TRUST_* etc.
- `source_has_signatures()`: detects whether any signature material exists before doing work.
- Control variables:
- `SKIPPGPCHECK` bypasses verification.
- `validpgpkeys` restricts acceptable fingerprint set when defined.

## Dependencies
- Sourced modules:
- `util/message.sh`
- `util/pkgbuild.sh`
- External tools:
- `gpg`, `git`
- Decompression tools based on source extension: `gzip`, `bzip2`, `xz`, `lrzip`, `lzop`, `zstd`, `uncompress`, `cat`.
- URI and source helpers from makepkg runtime (`get_all_sources*`, `get_protocol`, `get_filepath`, `get_uri_*`, etc.).

## Integration role
Acts as the signature-validation gate in the integrity subsystem, ensuring source provenance before build actions proceed.

## Risks and edge cases
- Uses dynamic scoping for `statusfile_raw`/`errors` from `check_pgpsigs`; this hidden coupling can be brittle if function boundaries change.
- Trust model depends on `validpgpkeys` and gpg trust database state; behavior differs across environments.
- Missing decompress utilities for certain formats can break verification of corresponding signed archives.
- Hard exits on verification errors enforce strong integrity policy but can interrupt automation if keyring state is incomplete.

## Study notes
- GnuPG status filtering is a deliberate safety/control measure to avoid parsing unbounded status content.
- Handles subkey signatures by preferring primary fingerprint when `VALIDSIG` provides it.
- Supports both traditional detached sig files and git object signature verification through protocol-specific dispatch.
