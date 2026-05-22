# Research: sources/base-system/bash/lib/intl/dgettext.c
- Purpose: Implements `dgettext` by delegating to `dcgettext` with `LC_MESSAGES`.
- Important symbols/config: `DGETTEXT`, `DCGETTEXT`, fixed category `LC_MESSAGES`.
- Dependencies: `gettextP.h`, `<locale.h>`, exported libintl header.
- Integration role: Public domain-specific singular translation API.
- Risks: Very low; correctness depends on downstream `dcgettext`/`dcigettext`.
- Study notes: Mirrors `dngettext`/`gettext` thin-wrapper pattern.
