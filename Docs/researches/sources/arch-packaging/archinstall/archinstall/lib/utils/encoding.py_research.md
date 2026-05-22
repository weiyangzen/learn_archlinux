# Research: sources/arch-packaging/archinstall/archinstall/lib/utils/encoding.py

## Purpose
Provides text sanitation and Unicode-aware alignment helpers for terminal output.

## Important symbols / config
- `_VT100_ESCAPE_REGEX` and `_VT100_ESCAPE_REGEX_BYTES`: pattern for stripping common VT100/ANSI CSI escape codes.
- `clear_vt100_escape_codes(data: bytes) -> bytes`: removes matched escape sequences from byte streams.
- `clear_vt100_escape_codes_from_str(data: str) -> str`: string variant.
- `_is_wide_character(char: str) -> bool`: cached (`lru_cache(maxsize=128)`) East Asian width check (`F`/`W`).
- `_count_wchars(string: str) -> int`: counts wide characters used for visual-width compensation.
- `unicode_ljust` / `unicode_rjust`: left/right justification adjusted for wide glyph display width.

## Dependencies
- Standard library: `re`, `unicodedata`, `functools.lru_cache`.
- No intra-project imports in this file.

## Integration role
- Used by table-formatting code to keep CJK and ASCII columns aligned in TTY output.
- Escape-cleaning helpers can normalize output captured from terminal-capable subprocesses.

## Risks
- Regex targets CSI-like escapes and may miss other ANSI forms (for example OSC sequences), so sanitization is partial.
- Width compensation handles wide characters but not all grapheme complexities (combining marks, emoji sequences).
- `fillbyte` behavior relies on Python `str.ljust/rjust` constraints (must be one character).

## Study notes
- Good utility split: sanitize transport text and render-width-aware padding are kept independent.
- Caching at character granularity is appropriate for repeated table rendering.
