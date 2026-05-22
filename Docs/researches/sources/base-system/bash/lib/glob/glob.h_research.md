# Research: sources/base-system/bash/lib/glob/glob.h

## Purpose
`glob.h` declares the internal globbing interface and control flags used by Bash’s glob expansion subsystem.

## Important symbols/config
- Public/internal mode flags:
- User-facing-ish: `GX_MARKDIRS`, `GX_NOCASE`, `GX_MATCHDOT`, `GX_MATCHDIRS`, `GX_ALLDIRS`, `GX_GLOBSTAR`.
- Internal control: `GX_NULLDIR`, `GX_ADDCURDIR`, `GX_RECURSE`, `GX_SYMLINK`, `GX_NEGATE`.
- API prototypes:
- `glob_pattern_p`, `glob_vector`, `glob_filename`, `extglob_pattern_p`.
- Globals:
- `glob_error_return`, `noglob_dot_filenames`, `glob_ignore_case`.

## Dependencies
- Includes `stdc.h` for portability macros/prototypes.
- Coupled with `strmatch.h` semantics through downstream callers.

## Integration role
- Contract header for interactions among `glob.c`, `gmisc.c`, and matcher components.
- Encodes behavior switches that propagate through recursive glob expansion and matching decisions.

## Risks
- Flag namespace mixes public behavior and internal state (`GX_*`), so misuse by new call sites is possible.
- Some flags are subtle (`GX_NULLDIR`, `GX_NEGATE`) and only meaningful in specific recursion contexts.

## Study notes
- Read alongside `glob.c` call sites to understand exact flag lifecycle.
- `GX_NOCASE` exists but actual case-fold behavior is realized by `glob_ignore_case` + `FNM_CASEFOLD` propagation.
