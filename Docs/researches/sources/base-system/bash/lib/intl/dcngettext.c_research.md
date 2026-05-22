# Research: sources/base-system/bash/lib/intl/dcngettext.c
- Purpose: Wrapper implementing `dcngettext` (domain+category plural lookup).
- Important symbols/config: Delegates to `DCIGETTEXT(domain,msgid1,msgid2,1,n,category)`.
- Dependencies: `gettextP.h`, exported libintl header.
- Integration role: Public plural API endpoint feeding shared core logic.
- Risks: Minimal local risk; behavior entirely inherited from `dcigettext`.
- Study notes: Useful for tracing plural call path into common engine.
