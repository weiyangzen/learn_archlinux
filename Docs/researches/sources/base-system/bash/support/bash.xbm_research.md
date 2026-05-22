# Research: sources/base-system/bash/support/bash.xbm

## Purpose
Legacy X11 bitmap asset (`64x48`) for bash terminal/window icon usage.

## Important symbols/config
- Metadata/constants:
  - `#define bash_width 64`
  - `#define bash_height 48`
  - `static char bash_bits[] = {...}` raw bitmap data.
- Includes original author mail context and twm configuration guidance.

## Dependencies
- Consumer-side dependency on XBM-compatible window manager/tooling.
- No compile-time coupling to bash runtime code.

## Integration role
Pure static resource in support directory; historical branding asset rather than build/runtime logic.

## Risks
- Minimal technical risk; mostly obsolete UX context.
- Embedded mailing details and old setup instructions may be stale, but harmless.

## Study notes
- Keep as provenance artifact.
- If modernizing UI assets, this file can be ignored without affecting shell behavior.
