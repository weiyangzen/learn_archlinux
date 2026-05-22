# Research: sources/base-system/bash/config-bot.h

## Purpose
Post-autoconf adjustment layer that derives, unsets, or constrains feature macros based on detected platform quirks and prerequisite relationships.

## Important symbols/config
- Derives convenience feature macros from lower-level probes:
  - `HAVE_RESOURCE`, `HAVE_NETWORK`, `HAVE_POSIX_REGEXP`, `HAVE_BSD_PGRP`, `USE_VFPRINTF_EMULATION`.
- Disables features when prerequisites are missing/broken:
  - `PROCESS_SUBSTITUTION`, `JOB_CONTROL`, `HAVE_STRCOLL`, `COND_REGEXP`, `USE_MKSTEMP`, `USE_MKDTEMP`.
- Cross-feature prerequisites:
  - `BANG_HISTORY` implies `HISTORY`.
  - `READLINE` implies `HISTORY`.
  - `PROGRAMMABLE_COMPLETION` requires `READLINE`.
- Multibyte/I18N capability gate:
  - defines `HANDLE_MULTIBYTE` only when full wide-char API set is present.
  - provides fallback macro wrappers when no `mbstate_t`.
  - enforces practical `MB_LEN_MAX` minimum.
- Restricted shell default name when enabled: `RESTRICTED_SHELL_NAME "rbash"`.

## Dependencies
- Consumes many `config.h` autoconf probe macros.
- Includes wide-char headers conditionally during capability derivation.

## Integration role
- Acts as normalization/fixup pass after `config.h` probe declarations and before compilation uses those macros.
- Centralizes policy decisions for degraded capability modes on problematic systems.

## Risks
- Conditional undef chains can be hard to reason about when debugging missing features.
- Feature behavior may differ significantly across builds due to this second-pass logic, even with similar configure outputs.

## Study notes
- When investigating why a feature is unexpectedly off, check this file after `config.h`.
- `HANDLE_MULTIBYTE` logic is especially important for locale/character-processing behavior.
