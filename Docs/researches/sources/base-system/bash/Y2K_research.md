# Research: sources/base-system/bash/Y2K

## Purpose
Very short statement on Year-2000 safety posture for Bash.

## Important Symbols and Config
- Core claim: Bash does not manipulate date strings and is therefore Y2K-safe.
- Narrow exception scope: prompt customization may process strings produced by `ctime(3)` or `strftime(3)`.

## Dependencies
- Relies on C library date-format functions (`ctime`, `strftime`) only for prompt string handling.

## Integration Role
- Historical compliance/provenance note retained in tree.
- Provides concise rationale for why shell core logic was not considered Y2K-risky.

## Risks
- Document is extremely narrow and historical; it does not cover modern time-related correctness concerns beyond Y2K framing.

## Study Notes
- Treat as archival context, not a current comprehensive time/date correctness assessment.
