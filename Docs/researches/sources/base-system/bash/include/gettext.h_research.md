# Research: sources/base-system/bash/include/gettext.h

## Purpose
Conditional internationalization wrapper: either import GNU `libintl` APIs when NLS is enabled or provide no-op translation macros when disabled.

## Important Symbols / Config
- Include guard: `_LIBGETTEXT_H`.
- Feature gate: `ENABLE_NLS`.
- NLS enabled: includes `<libintl.h>`.
- NLS disabled macros: `gettext`, `dgettext`, `dcgettext`, `ngettext`, `dngettext`, `dcngettext`, `textdomain`, `bindtextdomain`, `bind_textdomain_codeset`.
- Extraction marker: `gettext_noop(String)`.

## Dependencies
- Optional `<libintl.h>`.
- On Solaris-specific path: includes `<locale.h>` to avoid macro/include conflicts.

## Integration Role
Allows call sites to always use gettext-style APIs without scattering build-flag conditionals.

## Risks
- With NLS disabled, untranslated strings are returned directly; behavior depends entirely on compile-time config.
- Macro form (vs function) may affect debugging and type diagnostics in edge cases.

## Study Notes
- The no-op macros cast to `const char *` to preserve useful compile-time warnings.
