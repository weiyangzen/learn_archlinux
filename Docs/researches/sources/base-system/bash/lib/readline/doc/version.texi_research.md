# Research: sources/base-system/bash/lib/readline/doc/version.texi

## Purpose
Centralized Texinfo version metadata include for Readline user documentation.

## Important Symbols / Config
- `@set EDITION 8.3`
- `@set VERSION 8.3`
- `@set UPDATED 30 December 2024`
- `@set UPDATED-MONTH December 2024`
- `@set LASTCHANGE Mon Dec 30 11:27:03 EST 2024`

## Dependencies
- Included by `rluserman.texi` to populate title/copying/version fields.
- Consumed by Texinfo macro expansion (`@value{...}`).

## Integration Role
Single source of truth for manual edition/version/date strings across rendered outputs.

## Risks
- If not updated alongside code releases, docs can advertise wrong version/date.
- Time zone embedded in `LASTCHANGE` may create non-essential diff churn.

## Study Notes
- Small but release-critical file; should be part of release checklist automation.
