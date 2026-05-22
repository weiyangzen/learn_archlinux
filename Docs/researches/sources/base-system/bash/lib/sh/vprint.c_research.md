# File Research: sources/base-system/bash/lib/sh/vprint.c

## Purpose
Legacy emulation for `vfprintf`/`vsprintf` on very old BSD-style libc environments.

## Important Symbols/Config
- Enabled only by `USE_VFPRINTF_EMULATION`
- Functions: `vfprintf`, `vsprintf`
- Uses historical internals (`_doprnt`, `FILE` private fields)

## Dependencies
- Old stdio internals (`_flag`, `_ptr`, `_base`, `_cnt`, `_IOSTRG`, etc.)
- `varargs.h`

## Integration Role
Strictly a compatibility fallback for obsolete platforms.

## Risks
- Non-portable to modern libc internals; should remain gated.

## Study Notes
Treat as archival compatibility code; avoid touching unless targeting legacy systems explicitly.
