# Research: sources/base-system/btrfs-progs/inject-error

## Purpose
Developer utility script to manage and inspect `inject_error(0x...)` cookies in the source tree. It validates uniqueness of existing cookies and can generate new random cookie values.

## Important symbols/config
- Shebang: `#!/usr/bin/python3`.
- Global map: `found = {}` storing `cookie -> file:line`.
- `do_new_cookie()`:
  - Generates random hex cookie in range `[1, 2^32)`.
  - Ensures local uniqueness against currently discovered cookies.
- Source scan:
  - Executes `git grep -n 'inject_error(0x'` via `subprocess.Popen(..., shell=True)`.
  - Regex extracts file, line, and cookie literal.
  - Emits explicit error if duplicate cookie is detected.
- CLI modes:
  - No args or `new`: print fresh cookie.
  - `known`: print all discovered cookies and locations.
  - `file <regex>`: filter cookies by file/location regex.

## Dependencies
- Python stdlib: `random`, `re`, `subprocess`, `sys`.
- Runtime dependency on `git` and repository context where `git grep` works.

## Integration role
- Supports fault-injection infrastructure hygiene by keeping cookie identifiers unique and discoverable.
- Intended for contributor workflow when adding/changing `inject_error` callsites.

## Risks
- `shell=True` with fixed command is low risk in current usage, but still less strict than argv-based invocation.
- Random generator is not cryptographic; acceptable because cookies are identifiers, not secrets.
- Uniqueness check scope is current grep match set only.

## Study notes
- Cookie collisions are flagged but do not hard-stop script execution.
- Output format is tab-separated `cookie<TAB>file:line` in listing modes.
