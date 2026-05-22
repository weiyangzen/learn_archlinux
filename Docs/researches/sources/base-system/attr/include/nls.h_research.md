# Research: sources/base-system/attr/include/nls.h

## Purpose
Localization shim header that conditionally enables gettext translation macros while providing no-op fallbacks when NLS support is disabled.

## Important Symbols / Config
- Includes `misc.h`, then conditionally includes `<libintl.h>` if `ENABLE_NLS` is set.
- Macro behavior:
  - NLS enabled: `_(x)` -> `gettext(x)`.
  - NLS disabled:
    - `_(x)` passthrough,
    - `textdomain(d)` no-op,
    - `bindtextdomain(d, dir)` no-op.
- Always includes `<locale.h>`.

## Dependencies
- Build-time definition of `ENABLE_NLS` controls translation linkage path.
- Depends on utilities/types potentially exposed through `misc.h` include chain.

## Integration Role
Centralizes translation abstraction so callers can use `_()` and domain setup uniformly regardless of localization support in the build.

## Risks
- Include of `misc.h` from `nls.h` can create broader-than-expected transitive coupling for translation consumers.
- If callers assume `textdomain` has runtime effect in all builds, disabled-NLS behavior may silently diverge.
- Macro-based i18n abstraction can conflict with external frameworks defining `_`.

## Study Notes
- This header is intentionally thin and policy-focused; runtime translation quality depends on catalog/domain initialization in callers.
- No-op domain macros preserve compile compatibility without forcing libintl dependency.
