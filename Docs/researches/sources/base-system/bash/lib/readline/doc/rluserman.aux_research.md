# Research: sources/base-system/bash/lib/readline/doc/rluserman.aux

## Purpose
Generated Texinfo cross-reference map (`@xrdef` entries) for the built `rluserman` manual. It records node titles, section numbering strings, and final page numbers.

## Important Symbols / Config
- `@xrdef{<node>-title}{...}`: printable titles.
- `@xrdef{<node>-snt}{...}`: section/chapter numbering text.
- `@xrdef{<node>-pg}{...}`: resolved page numbers.

## Dependencies
- Produced from `rluserman.texi` + `rluser.texi` by Texinfo/TeX processing.
- Consumed in subsequent passes for stable cross-references.

## Integration Role
Build artifact that stabilizes internal links and reference text across multi-pass documentation generation.

## Risks
- Manual edits would be overwritten and may desynchronize references.
- Page-number drift across toolchain/version changes can make diffs noisy.

## Study Notes
- Confirms manual structure in final output: chapter 1 sections, then appendix A (GNU FDL).
- Useful for verifying TOC and xref integrity without reading full DVI/PDF.
