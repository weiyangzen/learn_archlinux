# Research: sources/arch-packaging/pacman/src/pacman/upgrade.c

## Purpose
Implements package-file/url upgrade mode (`-U`): fetch remote package URLs, load local/remote package files into a transaction, then delegate prepare/commit flow.

## Important Symbols
- Entry point: `pacman_upgrade`.
- Loader helper: `load_packages` with configurable siglevel handling.
- Splits targets into remote URLs (`://`) and local file paths.
- Delegates final transaction execution to `sync_prepare_execute`.

## Dependencies
- libalpm fetch (`alpm_fetch_pkgurl`), package load, add-to-transaction APIs.
- Siglevel getters from configured handle (`local_file_siglevel`, `remote_file_siglevel`).
- Shared transaction init/release and sync execution pipeline.

## Integration Role
- Bridges file-based installs with same final transaction UX/logic as sync installs.

## Risks
- Partial failures across remote/local load phases require careful cleanup (handled via fail labels).
- URL detection is string-based; nonstandard target formats may misclassify.

## Study Notes
- Uses one transaction for both local file targets and fetched remote files.
