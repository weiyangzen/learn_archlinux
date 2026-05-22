# Research: sources/arch-packaging/aurweb/util/fix-coverage

## Purpose
`fix-coverage` is a utility script for post-processing Python `coverage.py` SQLite databases generated from a different filesystem root (notably Docker runs mounted under `/aurweb`). It copies an input `.coverage` file into the configured local `aurweb` source root, then rewrites file path entries inside the SQLite `file` table so coverage references match the local checkout.

## Important Symbols / Config
- `main()`: End-to-end workflow and exit-code control.
- `eprint(*args, **kwargs)`: stderr output helper.
- `aurweb.config.get("options", "aurwebdir")`: authoritative local path for the project root.
- `coverage_db` / `new_coverage_db`: source and destination SQLite coverage paths.
- SQL operations:
  - `SELECT * FROM file`
  - `UPDATE file SET path = ? WHERE id = ?`
- Path rewrite rule: `re.sub(r"^/aurweb", aurwebdir, old_path)`.
- Exit codes:
  - `1` usage/exception
  - `2` missing input coverage file
  - `0` success

## Dependencies
- Python stdlib: `os`, `re`, `sqlite3`, `sys`, `traceback`.
- Local package: `aurweb.config` for runtime configuration.
- Data contract: input `.coverage` must be a valid SQLite DB with a `file` table in expected `coverage.py` schema.

## Integration Role
- Intended as a developer/test utility in `aurweb/util` to normalize remote/container coverage artifacts for local analysis tools.
- Bridges CI/container test execution and local reporting (e.g., subsequent `coverage report` / `coverage html` using corrected paths).

## Risks / Edge Cases
- Assumes coverage schema and `file` table shape remain compatible (`id, path` tuple unpacking from `SELECT *`).
- Uses hard-coded source prefix `^/aurweb`; coverage generated from another root will not be rewritten.
- Overwrites destination `${aurwebdir}/.coverage` unconditionally.
- No backup/transaction retry if file copy succeeds but DB update fails.
- Sets `sqlite3.paramstyle = "format"`, then still uses `?` placeholders; this global assignment is unnecessary and may confuse maintainers.

## Study Notes
- Script is small and deterministic, optimized for one workflow: Docker path fix-up.
- Error handling is centralized in `__main__` with traceback printing, useful for CI diagnostics.
- A future-safe improvement would be explicit column selection (`SELECT id, path`) and configurable source prefix.
