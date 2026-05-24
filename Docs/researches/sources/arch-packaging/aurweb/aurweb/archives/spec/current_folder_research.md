# Folder Research: sources/arch-packaging/aurweb/aurweb/archives/spec

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/archives/spec/__init__.py`

- Status: `OK`
- Package marker for `aurweb.archives.spec`. It establishes the module namespace for spec implementations consumed by archive tooling.
- - File content is a single module comment: `# aurweb.archives.spec`.

### `sources/arch-packaging/aurweb/aurweb/archives/spec/base.py`

- Status: `OK`
- Defines foundational types for archive spec modules: repository metadata (`GitInfo`), output payload container (`SpecOutput`), and abstract spec behavior (`SpecBase`).
- - `class GitInfo`

### `sources/arch-packaging/aurweb/aurweb/archives/spec/metadata.py`

- Status: `OK`
- Builds rich package metadata archives by querying AUR package records and emitting JSON maps keyed by package name and package base.
- - `ORJSON_OPTS = orjson.OPT_SORT_KEYS | orjson.OPT_INDENT_2` for deterministic, human-readable JSON.

### `sources/arch-packaging/aurweb/aurweb/archives/spec/pkgbases.py`

- Status: `OK`
- Exports a sorted list of package base names as a JSON artifact.
- - `ORJSON_OPTS` enables sorted, indented JSON.

### `sources/arch-packaging/aurweb/aurweb/archives/spec/pkgnames.py`

- Status: `OK`
- Exports sorted package names into a JSON list for archive/index use cases.
- - `ORJSON_OPTS` for deterministic formatting.

### `sources/arch-packaging/aurweb/aurweb/archives/spec/users.py`

- Status: `OK`
- Exports sorted usernames as a JSON list.
- - `ORJSON_OPTS` for stable key order/indent style.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
