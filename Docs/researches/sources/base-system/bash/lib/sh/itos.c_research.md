# Research: sources/base-system/bash/lib/sh/itos.c

## Purpose
Convenience wrappers converting integer types to decimal strings.

## Important symbols/config
- `inttostr`, `uinttostr`: caller-supplied buffer conversion.
- Allocating variants:
  - `itos` / `uitos` -> `savestring`
  - `mitos` -> `strdup` (nullable on allocation failure)
- Uses `fmtumax` with `FL_UNSIGNED` for unsigned path.

## Dependencies
- `fmtumax`, `INT_STRLEN_BOUND`, shell memory helpers.

## Integration role
Common utility used across shell code for error messages, formatting, and temporary textual numeric representation.

## Risks
- `mitos` allocation semantics differ from `itos` (`strdup` vs shell allocator policy).

## Study notes
Small adapter layer around `fmtumax`; no novel formatting policy.
