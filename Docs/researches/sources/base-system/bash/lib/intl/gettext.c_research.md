# Research: sources/base-system/bash/lib/intl/gettext.c
- Purpose: Implements plain `gettext` lookup in current default domain and `LC_MESSAGES`.
- Important symbols/config: `GETTEXT` wrapper invokes `DCGETTEXT(NULL,msgid,LC_MESSAGES)`.
- Dependencies: `gettextP.h`, exported header, locale category constant.
- Integration role: Canonical top-level API most callers use for singular translations.
- Risks: No local logic risk; depends on core engine semantics and state (`_nl_current_default_domain`).
- Study notes: Smallest entry point; useful for call-graph orientation.
