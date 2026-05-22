# Research: sources/base-system/bash/tests/vredir1.sub

## Purpose
Tests heredoc and indented heredoc (`<<-`) input redirection into dynamically allocated fd variables.

## Important symbols/config
- `bar` opens `exec {v}<<EOF` with three lines, prints fd, caller reads `cat <&$v`.
- Repeats with `<<-EOF` (tab-stripping heredoc).
- Uses `type bar` snapshots.

## Dependencies
- Bash `exec {var}<<...` varredir support, heredoc parsing.

## Integration role
Confirms fd-backed heredoc content is readable and varredir works across both heredoc forms.

## Risks
- Indentation-sensitive in `<<-` block; tabs/spaces changes alter behavior.

## Study notes
- Expected outputs in `vredir.right` include fd numbers and three-line payload twice.
