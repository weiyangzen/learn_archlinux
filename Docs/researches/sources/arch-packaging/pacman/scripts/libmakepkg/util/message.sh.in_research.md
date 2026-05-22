# Research: `message.sh.in`

## Purpose
Provides formatted output primitives (informational, prompt, warning, error) used throughout makepkg.

## Important Symbols / Config
- `colorize()`: initializes color/style globals (`ALL_OFF`, `BOLD`, `BLUE`, `GREEN`, `RED`, `YELLOW`) via `tput` fallback ANSI escapes, then marks them readonly.
- Output helpers:
  - `plain`, `plainerr` for indented neutral text.
  - `msg`, `msg2` for primary/secondary progress messages.
  - `ask` for prompt prefix.
  - `warning`, `error` for stderr with localized labels.
- Honors `QUIET` global by suppressing non-error informational output.

## Dependencies
- External: `tput` (optional enhancement), `gettext` for localized labels.
- No direct libmakepkg imports.

## Integration Role
Common presentation layer so all modules produce consistent, localizable terminal output.

## Risks
- Format strings are passed to `printf`; incorrect caller formatting/arguments can produce malformed output.
- ANSI fallback may render raw escapes in environments lacking proper terminal handling.

## Study Notes
- `warning` and `error` always emit regardless of `QUIET`; only non-error status messages are gated.
