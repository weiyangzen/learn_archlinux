# Research: `sources/base-system/bash/examples/misc/cshtobash`

## Purpose
`cshtobash` is a broader migration tool that extracts csh aliases, environment variables, and shell variables (optionally after sourcing a given file), then emits approximate Bash equivalents.

## Important Symbols and Flow
- Temp management:
  - Six temp files (`TMPFILE1`, `TMPFILEa`, `TMPFILEe`, `TMPFILEv`, `TMPFILEco`, `TMPFILEci`) created with `mktemp`.
  - `trap` cleans all temp files on exit/signals.
- Input bootstrap:
  - `SOURCE="${1:+source $1}"` conditionally sources a provided csh file.
  - Builds csh input script writing alias/env/var dumps into temp files using csh redirection (`>!`).
- Extraction phase:
  - Runs `/bin/csh -i` with a minimal login-like environment via `/usr/bin/env - ...`.
- Alias conversion phase:
  - Reuses `mkalias()` strategy similar to `aliasconv.bash` and runs with `$BASH`.
  - Applies csh var-name substitutions (`$cwd` -> `$PWD`, etc.).
- Environment variable conversion:
  - Filters internal vars (`SHLVL`, `PWD`) and rewrites `NAME=value` to `export NAME='value'` with quote escaping.
- Local variable conversion:
  - Converts tab-separated assignments to `name=value`.
  - Drops many csh internals (`argv`, `status`, `path`, etc.).
  - Renames selected vars (`prompt`->`PS1`, `history`->`HISTSIZE`, etc.).
  - Maps behavior flags to Bash options/comments (`ignoreeof`, `noclobber`, `notify`, `noglob`).
- Special conversions:
  - `cdpath` list -> `CDPATH` colon-delimited.
  - `mail` list -> `MAILPATH` and possible `MAILCHECK` extraction.

## Dependencies
- Required tools: `/bin/csh`, `/bin/bash` (via `$BASH`), `/usr/bin/env`, `mktemp`, `sed`, `grep`, `cat`.
- Assumes csh variable dump formats and tab delimiters.
- Assumes interactive csh startup semantics (`-i`) are acceptable for extraction.

## Integration Role
This is the highest-level migration helper in the folder, orchestrating live csh introspection and piping results through targeted Bash rewrites. It complements `aliasconv*` by handling full shell state, not only aliases.

## Risks and Edge Cases
- Requires csh presence and predictable csh startup behavior; user `.cshrc` side effects may affect output.
- Conversion is heuristic and lossy for complex constructs (arrays, embedded newlines, advanced csh syntax).
- Escaping remains brittle for unusual quoting or command substitutions.
- Minimal environment passed to csh may differ from real login/runtime environment.
- Output is migration scaffolding, not guaranteed drop-in compatibility.

## Study Notes
- Architecturally interesting: executes source shell, captures canonical shell dumps, then transforms text into target shell dialect.
- Shows a practical shell-porting pattern: staged extraction, type-specific rewrites, and explicit “special variable” handling.
