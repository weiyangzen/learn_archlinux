# Research: sources/arch-packaging/packages/gnupg/0024-gpg-Do-not-use-a-default-when-asking-for-another-out.patch

## Purpose
Avoid suggesting embedded (unsigned) filename as default output prompt value unless explicitly enabled via compatibility flag.

## Important Symbols/Config
- Adds `COMPAT_SUGGEST_EMBEDDED_NAME` in `g10/options.h`.
- Adds `suggest-embedded-name` compatibility flag in `g10/gpg.c`.
- `g10/openfile.c:ask_outfile_name` now defaults to no suggested name unless compat flag set.

## Dependencies
- Interactive prompt path for output filename conflicts.
- Compatibility flag parser.

## Integration Role
Hardens UX against social-engineering/trick filename suggestions from embedded metadata.

## Risks
- Users accustomed to previous convenience prompt lose default suggestion behavior.

## Study Notes
- Security-oriented upstream patch dated Oct 2025.
