# Research: sources/base-system/bash/lib/intl/intl-compat.c
- Purpose: Compatibility stubs exporting unprefixed gettext APIs that forward to `libintl_*` implementations.
- Important symbols/config: Re-defines/undefines standard names, `DLL_EXPORTED` visibility branch, wrappers for all key APIs (`gettext`, `dgettext`, `textdomain`, etc.).
- Dependencies: `gettextP.h`, build visibility macros (`HAVE_VISIBILITY`, `BUILDING_DLL`).
- Integration role: Backward compatibility for older `AM_GNU_GETTEXT` expectations and LD_PRELOAD-style enhancement scenarios.
- Risks: Symbol interposition and dual-definition scenarios can be confusing on systems already shipping libc gettext.
- Study notes: Pure forwarding layer; no translation logic here.
