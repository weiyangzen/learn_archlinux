# Research: `sources/arch-packaging/aurweb/examples/aurweb-git-serve.sh`

## Purpose
Wrapper script to execute aurweb’s Git serve handler (`aurweb-git-serve`) through Poetry, enabling external Git transport hooks to call into the Python app environment.

## Important symbols/config
- `aurweb_dir="$HOME"`: deployment root assumption.
- `cd $aurweb_dir`: positions process in expected project directory.
- `exec poetry run aurweb-git-serve "$@"`: launches serve command and forwards hook arguments.

## Dependencies
- Shell runtime: `bash`
- Python environment management: `poetry`
- aurweb codebase installed in `$HOME`
- command entrypoint: `aurweb-git-serve`

## Integration role
Provides a stable shell-level executable for SSH/Git server flows while delegating actual request processing to aurweb’s Python command stack.

## Risks
- Tight coupling to `$HOME` layout; brittle for packaged/systemwide installs.
- Missing input/environment validation.
- Same comment text as other wrappers references update script, indicating copy/paste documentation drift.

## Study notes
The script is intentionally thin: process replacement via `exec` avoids extra shell process and preserves exit code semantics for upstream Git services.
