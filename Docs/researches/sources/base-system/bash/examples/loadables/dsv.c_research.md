# Research: sources/base-system/bash/examples/loadables/dsv.c

## Purpose
Generalized delimiter-separated parser (`dsv`) for one record into indexed array, with optional shell-style quote behavior.

## Important Symbols/Config
- Options: `-a ARRAY`, `-d DELIMS(first char used)`, `-S` shell quote semantics, `-g` greedy delimiters, `-p` preserve quotes.
- Flags: `F_SHELLQUOTE`, `F_GREEDY`, `F_PRESERVE`.
- `dsvsplit` supports CSV-style doubled quotes by default and alternative shell escaping.

## Dependencies
- `ARRAY_VARS` plus Bash array/variable APIs and quote metadata (`slashify_in_quotes`).

## Integration Role
More flexible successor to `csv` for delimiter-based ingestion tasks.

## Risks
- Documentation notes multi-character delimiter strings are unsupported and may behave unexpectedly.
- Still single-record parser; no streaming record engine in this file.

## Study Notes
Best reference in directory for custom tokenization logic with configurable quote policies.
