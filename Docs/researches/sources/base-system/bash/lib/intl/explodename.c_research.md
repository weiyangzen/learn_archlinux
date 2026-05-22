# Research: sources/base-system/bash/lib/intl/explodename.c
- Purpose: Parses locale names into language/territory/codeset/modifier components.
- Important symbols/config: `_nl_explode_name`; bitmask outputs `XPG_TERRITORY`, `XPG_CODESET`, `XPG_NORM_CODESET`, `XPG_MODIFIER`; AIX script-code special handling.
- Dependencies: `loadinfo.h`, `_nl_normalize_codeset`.
- Integration role: Input normalization front-end for domain file candidate generation in `finddomain`/`l10nflist`.
- Risks: Destructive parsing (in-place NUL insertions) requires mutable input buffers; alias and script handling complexity can miss unusual locale forms.
- Study notes: Returns `-1` only on allocation failure during codeset normalization.
