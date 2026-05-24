## CHUNK Research: `sources/security/gnupg/po/gl.po` (bytes 262144–319510)

**Purpose**
- This chunk is Galician localization data for GnuPG user-facing text, primarily CLI prompts/errors/help for key management, trust DB, keyserver, crypto algorithm handling, and interactive edit commands.
- It is a late-file segment dominated by **obsolete entries** (`#~`) and many **fuzzy translations** (`#, fuzzy`), indicating historical strings retained for translator reference rather than active runtime use.

**Important Symbols / Configuration**
- `msgid` / `msgstr`: source English string to Galician translation mapping.
- `#~ msgid` / `#~ msgstr`: obsolete (removed/retired upstream) translation units.
- `#, fuzzy`: translation marked uncertain/outdated and needing review.
- The content includes many option/help texts (`--pgp2`, keyserver, trustdb, signing modes, key generation prompts), suggesting broad CLI surface coverage in the catalog.

**Dependencies**
- Depends on GNU gettext PO tooling and GnuPG i18n message extraction workflow.
- Runtime dependency is locale selection + compiled message catalog usage (standard gettext behavior).

**Integration Role**
- Acts as localization resource for Galician output in GnuPG-related binaries/components.
- This chunk appears to preserve legacy compatibility text (PGP2-era behaviors, deprecated algorithms, older command wording), useful for translation continuity and upstream diffing.

**Risks**
- High obsolete/fuzzy density can hide stale terminology or inconsistent security wording if reactivated or copied into active entries.
- Security-critical prompts/errors (passphrase, key trust, revocation, keyserver failures) are present; mistranslation could affect operator decisions.
- Legacy crypto messaging (e.g., deprecated algorithms, old key-size guidance) may confuse users if surfaced in mixed-version contexts.

**Study Notes**
- Treat this chunk as mostly archival translation state, not definitive active UI strings.
- For behavior/security analysis, cross-check active non-`#~` entries and source call sites before drawing conclusions about current runtime UX.
- Prioritize review of fuzzy entries tied to trust, revocation, passphrase, and keyserver error handling.
