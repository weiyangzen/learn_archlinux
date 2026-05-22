# Research: sources/arch-packaging/packages/glibc/0002-resolv-Remove-incorrect-parts-of-TSIG-handling-from-.patch

## Purpose
Security hardening in resolver text formatting: removes incorrect TSIG parsing/printing logic from deprecated `ns_sprintrrf` (CVE-2026-5435, bug 34033).

## Important symbols/config
- File touched: `resolv/ns_print.c` in `case ns_t_tsig`.
- Deletes manual parsing of TSIG time/signature/id fields and related `sprintf` formatting.
- Retains only owner-name parsing (`addname`) for TSIG output.

## Dependencies
- Resolver parser utilities (`addname`, `ns_get16`) and DNS RR type handling.

## Integration role
- Eliminates unsafe/incomplete logic rather than extending obsolete interface behavior.

## Risks
- Output becomes less detailed for TSIG records; diagnostic consumers may lose fields.
- Better safety but reduced observability from this legacy API.

## Study notes
- Patch is `[2/4]` in the April 2026 resolver fix series.
