# Research: `sources/arch-packaging/aurweb/examples/aurweb-git-update.sh`

## Purpose
External wrapper for running `aurweb-git-update` inside the aurweb Poetry environment; likely used by repository update hooks.

## Important symbols/config
- `aurweb_dir="$HOME"`
- `cd $aurweb_dir`
- `exec poetry run aurweb-git-update "$@"`

## Dependencies
- `bash`
- `poetry`
- aurweb project in `$HOME`
- entrypoint command `aurweb-git-update`

## Integration role
Bridges system-level hook execution (e.g., Git post-receive/update) to application-level update logic managed by aurweb.

## Risks
- Hardcoded deployment convention (`$HOME`) may break in containerized or distro-managed paths.
- No fallback/logging if environment is misconfigured.
- `cd` variable expansion not quoted.

## Study notes
This completes a triad (`auth`, `serve`, `update`) representing the full Git-over-SSH control path: authenticate, serve repository actions, then sync/update backend state.
