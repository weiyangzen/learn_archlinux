# Research: sources/arch-packaging/aurweb/aurweb/archives/spec/users.py

## Purpose
Exports sorted usernames as a JSON list.

## Important Symbols / Config
- `ORJSON_OPTS` for stable key order/indent style.
- `Spec.__init__()` loads target repo from `git-archive.users-repo`.
- `Spec.generate()` queries `User.Username` ordered ascending and writes `users.json`.

## Dependencies
- External: `orjson`.
- Internal: `aurweb.config`, `aurweb.db`, model `User`, `.base` classes.

## Integration Role
- Publishes a compact username index repository for downstream tooling.

## Risks
- Complete username export may have privacy/policy implications depending on deployment expectations.
- Uses full materialization (`.all()`), no batching.

## Study Notes
- Symmetric implementation with other simple list specs improves operational consistency.
