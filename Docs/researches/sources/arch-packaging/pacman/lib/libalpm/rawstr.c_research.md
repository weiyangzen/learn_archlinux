# rawstr.c Research

## Purpose
Implements locale-independent case-insensitive string comparison helpers adapted from libcurl.

## Important Symbols And Config
- `_alpm_raw_cmp`
- `_alpm_raw_ncmp`
- Internal ASCII-focused `raw_toupper` mapping.

## Dependencies
- Minimal libc dependency via `util.h` declarations.

## Integration Role
- Utility for deterministic comparisons where locale-sensitive `strcasecmp` would be unsafe.

## Risks
- Deliberately limited to safe ASCII case folding; non-ASCII behavior is not comprehensive.

## Study Notes
- Comments document Turkish-locale case-conversion pitfalls motivating this approach.
