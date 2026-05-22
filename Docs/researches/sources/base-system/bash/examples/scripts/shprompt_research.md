# Research: sources/base-system/bash/examples/scripts/shprompt

## Purpose
`shprompt` is an interactive prompt validator that repeatedly asks for input until it satisfies a requested type, then prints normalized output and exits success.

## Important Symbols / Config
- Modes via flags `-dDfFsy`:
  - `s`: non-empty string,
  - `f`: existing file/path (relative allowed),
  - `F`: existing absolute path,
  - `d`: existing directory (relative allowed),
  - `D`: existing absolute directory,
  - `y`: yes/no answer mapped to `yes` or `no`.
- `succeed()` outputs validated value and exits `0`.
- `getopts` parses one mode; default type is `file`.
- Uses `eval fn="$ans"` to trigger tilde expansion for user input.
- Prompts are written to stderr (`1>&2`), validated answer to stdout.

## Dependencies
- Bourne-style shell + `getopts`, `read`, `test` builtins.

## Integration Role
- Reusable helper for interactive shell installers/config scripts where validated user input must be captured programmatically.

## Risks / Caveats
- `eval` on user input is code-injection prone; dangerous outside trusted local interactive usage.
- Uses `echo -n` portability assumptions.
- Infinite prompt loop by design; non-interactive contexts may hang.
- Only one prompt string argument is consumed; spacing/quoting is caller-sensitive.

## Study Notes
- Good stdout/stderr separation pattern: keep UI prompt/noise on stderr so stdout can be piped.
- Absolute-path enforcement via shell pattern `/*)` is simple and effective for UNIX-like paths.
