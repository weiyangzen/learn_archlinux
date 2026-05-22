# mbutil.c Research

## Purpose
Provides multibyte and locale-sensitive character utilities used by Readline and History for cursor movement, comparison, token search, and case-insensitive matching.

## Important Symbols / Config
- Global mode flags:
  - `rl_byte_oriented`
  - `_rl_utf8locale`
- UTF-8/general helpers:
  - `_rl_utf8_mblen`, `_rl_mbstrlen`, `_rl_get_char_len`
  - `_rl_adjust_point`, `_rl_char_value`
  - `_rl_find_next_mbchar`, `_rl_find_prev_mbchar`
  - `_rl_mb_strcaseeqn`, `_rl_mb_charcasecmp`.
- Handles zero-width chars and invalid sequences defensively.

## Dependencies
- Wide-char conversion APIs (`mbrlen`, `MBRTOWC`, `towlower`, `mbstate_t`).
- Readline multibyte macros/types (`rlmbutil.h`, `rldefs.h`).

## Integration Role
- Shared utility layer used by search, history expansion, and cursor logic to avoid byte-oriented corruption in multibyte locales.
- Bridges UTF-8 fast path and generic locale path.

## Risks
- Multibyte edge cases remain complex (invalid/truncated sequences, zero-width handling).
- Behavior depends on ambient locale and `rl_byte_oriented`; testing matrix is broad.

## Study Notes
- UTF-8-specific backward scanning avoids generic state-machine costs and handles continuation-byte stepping manually.
- Invalid sequences are often treated as single-byte characters to preserve forward progress.
