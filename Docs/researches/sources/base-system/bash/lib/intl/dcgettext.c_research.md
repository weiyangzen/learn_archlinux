# Research: sources/base-system/bash/lib/intl/dcgettext.c
- Purpose: Thin API wrapper implementing `dcgettext` atop internal `dcigettext` core.
- Important symbols/config: `DCGETTEXT` macro name indirection, call `DCIGETTEXT(domain,msgid,NULL,0,0,category)`.
- Dependencies: `gettextP.h` and exported header (`libintl.h`/`libgnuintl.h`).
- Integration role: Public entry point for category-specific singular lookups.
- Risks: Logic-free wrapper; main risk is ABI naming mismatch under `_LIBC` vs standalone builds.
- Study notes: Good reference for how wrapper layer delegates to one shared engine.
