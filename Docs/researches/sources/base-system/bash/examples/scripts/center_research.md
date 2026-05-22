# Research: sources/base-system/bash/examples/scripts/center

## Purpose
`center` centers each input line within terminal width (or configured width), processing stdin or one/more files.

## Important Symbols / Config
- `width=${COLUMNS:-80}` sets target width from environment fallback to 80.
- If no args, script uses `/dev/stdin`.
- Core centering formula:
  - `printf "%*s\n" $(( (width+${#REPLY})/2 )) "$REPLY"`
  - Computes left-padding width from input length.

## Dependencies
- Bash arithmetic expansion and parameter length `${#REPLY}`.
- `printf`, `read` builtins.

## Integration Role
- Formatting helper for CLI output in scripts/docs generation pipelines.
- Demonstrates width-aware text presentation logic in pure shell.

## Risks / Caveats
- Tabs are acknowledged to skew visual centering (character count vs display width).
- Unquoted redirection target `done < $file` is whitespace-sensitive; filenames with spaces break.
- Does not truncate lines longer than `width`; long lines remain effectively uncentered.

## Study Notes
- Compact example of using dynamic field width in `printf`.
- `COLUMNS` dependency means behavior varies by environment and non-interactive contexts.
