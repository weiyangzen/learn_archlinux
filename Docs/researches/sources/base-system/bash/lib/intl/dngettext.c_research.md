# Research: sources/base-system/bash/lib/intl/dngettext.c
- Purpose: Implements `dngettext` by delegating to `dcngettext` with `LC_MESSAGES`.
- Important symbols/config: `DNGETTEXT`, `DCNGETTEXT`, plural passthrough args.
- Dependencies: `gettextP.h`, `<locale.h>`, exported libintl header.
- Integration role: Public domain-specific plural translation API.
- Risks: Very low locally; behavior inherited from `dcngettext`/`dcigettext`.
- Study notes: Germanic fallback rule is in core engine, not here.
