# Research: sources/base-system/bash/lib/readline/doc/rluserman.cps

## Purpose
Sorted concept index for the Readline user manual, grouped by initial letter.

## Important Symbols / Config
- `\initial {X}` groups entries alphabetically.
- `\entry{term}{page}` provides sorted lookup targets.

## Dependencies
- Generated from unsorted concept index input (`rluserman.cp`) by Texinfo index sorting stage.

## Integration Role
Feeds final formatted concept index section for readable alphabetical lookup.

## Risks
- Build-tool sort rules (locale/collation) can alter order across environments.
- As generated output, manual maintenance is inappropriate.

## Study Notes
- Mirrors `.cp` terms exactly but optimized for reader navigation.
