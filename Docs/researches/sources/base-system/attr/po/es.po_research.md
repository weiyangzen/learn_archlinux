# Research: sources/base-system/attr/po/es.po

## Purpose
Spanish localization catalog for attr command-line messaging.

## Important symbols/config
- Header: `Language: es`, `charset=utf-8`.
- Timeline: `POT-Creation-Date 2021-03-11`, `PO-Revision-Date 2007-03-16`.
- Fuzzy markers present (3), mostly around updated help blocks.
- Covers operational messages for listing/getting/setting/removing xattrs.

## Dependencies
- Source references point into `tools/*` and `libattr/*` C files.
- Managed through gettext build chain.

## Integration role
Supplies Spanish output for CLI help, usage, and error handling across attr utilities.

## Risks
- Fuzzy entries and old revision date imply partial mismatch with newer options (`--one-file-system`, `--raw`, etc.).

## Study notes
- Translation quality is generally coherent; maintenance focus should be on fuzzy sections.
