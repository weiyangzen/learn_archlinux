# Research: `sources/arch-packaging/pacman/doc/repo-add.8.asciidoc`

## Purpose
Manual for `repo-add`/`repo-remove`, scripts maintaining repository database tarballs used by pacman sync operations.

## Important Symbols / Config
- DB filename format: `.db` + tar/compression suffix
- Maintains both package DB and companion `.files` DB
- Signature integration: auto-embed package `.sig` when present; optional DB signing/verification
- Common options: `--sign`, `--key`, `--verify`, `--remove`, `--wait-for-lock`, `--quiet`
- Add-specific behavior: `--new`, `--prevent-downgrade`, `--include-sigs`

## Dependencies
- Input packages produced by `makepkg`; consumed by `pacman` repositories.
- Requires GnuPG for signing features.

## Integration Role
Repository publisher-side tooling that materializes metadata pacman clients synchronize.

## Risks
- Wrong DB path or stale lock handling can corrupt or block repo maintenance.
- Downgrade prevention depends on accurate version comparison and package naming.

## Study Notes
- Doc clarifies compression flexibility while keeping strict DB naming convention.
