# Research: `source.sh.in`

## Purpose
Parses PKGBUILD `source` entries and resolves URL/protocol/filename/path/query metadata plus configured download agent.

## Important Symbols / Config
- Parsing helpers:
  - `get_url(entry)`: strips optional `filename::` prefix.
  - `get_protocol(entry)`: returns scheme (`local` for non-URL paths), with special handling for `lp:` variants.
  - `get_filename(entry)`: derives local filename from explicit prefix or protocol-specific URL conventions (VCS handling for `git`, `bzr`, `fossil`, etc.).
  - `get_uri_fragment(entry)` and `get_uri_query(entry)` parse `#fragment` / `?query` components.
- File resolution:
  - `get_filepath(entry)` searches `startdir` then `SRCDEST`; distinguishes VCS dirs vs regular files.
- Agent resolution:
  - `get_downloadclient(proto)` maps protocol via `DLAGENTS` (`proto::command`), validates executable exists, otherwise errors and exits.

## Dependencies
- Sources `util/message.sh` (`error`, `plainerr`).
- Requires global config/context: `DLAGENTS`, `startdir`, `SRCDEST`.
- External command availability check via `[[ -x <program> ]]`.

## Integration Role
Normalizes heterogeneous source declarations for download and source-management subsystems.

## Risks
- Exits with generic `1` on config/program errors (comment notes missing specific error constants), reducing diagnostic granularity.
- Protocol/filename heuristics for VCS URLs may mis-handle uncommon URL forms.

## Study Notes
- Source entry model supports both `filename::URL` and plain `URL/path`; explicit filename always wins.
- Query/fragment parsing is intentionally minimal string splitting, not full URI parsing.
