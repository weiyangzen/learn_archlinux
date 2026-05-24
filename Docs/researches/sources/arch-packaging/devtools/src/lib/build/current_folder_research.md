# Folder Research: sources/arch-packaging/devtools/src/lib/build

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/build/build.sh`

- Status: `OK`
- This library script implements `pkgctl build` orchestration for Arch packaging workflows in clean chroots. It parses build/release/install/versioning options, resolves repository/architecture targets, optionally edits...
- - Include guard: `DEVTOOLS_INCLUDE_BUILD_SH`.

### `sources/arch-packaging/devtools/src/lib/build/offload.sh`

- Status: `OK`
- This library script provides the offload subsystem used by `pkgctl build --offload`: client-side packaging/transfer/download orchestration and server-side helper subcommands (`create-builddir`, `build`, `collect-files...
- - Include guard: `DEVTOOLS_INCLUDE_BUILD_OFFLOAD_SH`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
