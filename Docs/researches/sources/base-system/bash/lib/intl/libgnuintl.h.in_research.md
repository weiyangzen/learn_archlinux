# Research: sources/base-system/bash/lib/intl/libgnuintl.h.in
- Purpose: Older/generated-template public header redirecting gettext-family APIs to `libintl_*` symbols.
- Important symbols/config: `_INTL_REDIRECT_*` strategy selection (asm/inline/macros), declarations for gettext/domain/plural APIs, `libintl_set_relocation_prefix`.
- Dependencies: `<locale.h>`, configure-time substitutions and sed generation in `Makefile.in`.
- Integration role: Produces consumable `libintl.h`/`libgnuintl.h` variants for linking against bundled libintl.
- Risks: Redirection strategy differences across compilers can affect symbol references and C++ interactions.
- Study notes: Documents rationale for avoiding conflicts with libc-provided gettext implementations.
