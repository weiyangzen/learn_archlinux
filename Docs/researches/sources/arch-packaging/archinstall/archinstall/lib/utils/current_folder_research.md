# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/utils

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/utils/__init__.py`

- Status: `OK`
- Empty package initializer for `archinstall.lib.utils`. It establishes the directory as an importable Python package namespace.
- - No symbols, constants, or executable statements.

### `sources/arch-packaging/archinstall/archinstall/lib/utils/encoding.py`

- Status: `OK`
- Provides text sanitation and Unicode-aware alignment helpers for terminal output.
- - `_VT100_ESCAPE_REGEX` and `_VT100_ESCAPE_REGEX_BYTES`: pattern for stripping common VT100/ANSI CSI escape codes.

### `sources/arch-packaging/archinstall/archinstall/lib/utils/format.py`

- Status: `OK`
- Implements CLI/TUI-oriented text formatting utilities for key-value blocks, fixed-width columns, and generic object tables.
- - `as_key_value_pair(entries, ignore_empty=True) -> str`

### `sources/arch-packaging/archinstall/archinstall/lib/utils/util.py`

- Status: `OK`
- Provides small, cross-cutting runtime helpers: UTC timestamping, environment mode detection, password generation, and adaptive column formatting.
- - `timestamp() -> str`: current UTC time formatted as `%Y-%m-%d %H:%M:%S`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
