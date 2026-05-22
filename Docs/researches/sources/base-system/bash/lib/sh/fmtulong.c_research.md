# Research: sources/base-system/bash/lib/sh/fmtulong.c

## Purpose
Core base-conversion routine for unsigned/signed integer-to-string formatting (bases 2..64).

## Important symbols/config
- API: `fmtulong(UNSIGNED_LONG ui, int base, char *buf, size_t len, int flags)`.
- Flags:
  - `FL_PREFIX` (`0`, `0x`), `FL_ADDBASE` (`base#`), `FL_HEXUPPER`, `FL_UNSIGNED`.
- Supports fast paths for base 10/8/16/2 and generic path for other bases.
- On invalid base, writes localized `"invalid base"`, sets `errno=EINVAL`.

## Dependencies
- `chartypes.h`, `typemax.h`, locale text via `bashintl.h` `_()`.

## Integration role
Fundamental formatter reused by multiple modules (`itos`, `snprintf`, and macro-generated variants).

## Risks
- Comment notes missing strict buffer underflow checks.
- Writes from end of buffer; caller must provide sufficient `len`.

## Study notes
Supports unusually large radix (`64`) using custom digit alphabet.
