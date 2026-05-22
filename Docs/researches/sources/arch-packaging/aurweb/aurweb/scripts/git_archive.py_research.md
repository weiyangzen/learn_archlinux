# Research: sources/arch-packaging/aurweb/aurweb/scripts/git_archive.py

## Purpose
Runs an archive “spec” generator, writes generated files into Git repositories, and commits changes when diffs are detected.

## Important symbols/config
- Constants:
  - `REF = "refs/heads/master"`
  - `ORJSON_OPTS` defined but unused in current file.
- `--spec` argument: module name under `aurweb.archives.spec`.
- `init_repository(git_info)`: initializes repo and writes git config keys from `git_info.config`.
- `update_repository(repo)`: stages all changes and commits with title `update - <UTC timestamp>` when status differs from `GIT_STATUS_CURRENT`.
- Config keys used:
  - `[git-archive] author`
  - `[git-archive] author-email`

## Dependencies
- External: `pygit2`, `orjson` (imported), stdlib `importlib`, `datetime`.
- Internal: `aurweb.config`.
- Expects spec module exposing `Spec` with `.generate()` yielding outputs containing `git_info`, `filename`, `data`.

## Integration role
- Core automation layer for repository-backed export artifacts produced by archive specs.

## Risks
- Hard-coded target ref `refs/heads/master` may conflict with non-master default branches.
- No locking/serialization around repo writes; concurrent runs could race.
- Writes files directly before commit; partial run interruption can leave dirty trees.

## Study notes
- Tracks repos in a dict during generation, then processes `spec.repos` for commit pass.
