# Research: `sources/arch-packaging/aurweb/examples/aurweb-git-auth.sh`

## Purpose
Minimal wrapper script that runs `aurweb-git-auth` via Poetry from the aurweb app directory. It is meant for external hooks/services that cannot directly activate the project virtualenv.

## Important symbols/config
- `aurweb_dir="$HOME"`: working directory anchor before launching app command.
- `cd $aurweb_dir`: directory switch (unquoted variable expansion).
- `exec poetry run aurweb-git-auth "$@"`: replaces shell process and forwards all CLI args.

## Dependencies
- `bash`
- `poetry` available in `PATH`
- aurweb project and Poetry environment under `$HOME`
- aurweb CLI entrypoint `aurweb-git-auth`

## Integration role
Acts as an adapter layer so SSH/Git integration can invoke auth logic without manually sourcing virtualenv activation.

## Risks
- Assumes aurweb checkout is exactly at `$HOME`; fails in nonstandard deployments.
- Unquoted `cd $aurweb_dir` is safe for default home paths but fragile with spaces.
- No guard/error handling if `cd` or `poetry` fails.

## Study notes
Pattern matches companion wrappers (`serve`/`update`), suggesting operational convention: expose stable shell entrypoints while internal tooling stays Poetry-based.
