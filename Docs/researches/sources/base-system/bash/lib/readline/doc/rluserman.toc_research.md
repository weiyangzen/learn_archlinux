# Research: sources/base-system/bash/lib/readline/doc/rluserman.toc

## Purpose
Generated table-of-contents index for the `rluserman` manual, encoding numbered chapter/section/subsection entries and page locations.

## Important Symbols / Config
- `@numchapentry`, `@numsecentry`, `@numsubsecentry`, `@appentry` directives.
- Maps section labels (`Commands For Completion`, `Readline vi Mode`, etc.) to final pagination.

## Dependencies
- Produced during Texinfo/TeX run from node and section declarations in source Texinfo files.

## Integration Role
Used to render the manual contents page and internal navigation structure.

## Risks
- Pagination changes produce expected churn; should not be hand-maintained.
- If stale, TOC can misrepresent structure despite correct source text.

## Study Notes
- Confirms the non-Bash-feature manual shape for this build (no programmable completion sections in TOC).
