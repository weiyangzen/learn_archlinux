## `sources/desktop/gnome-control-center/po/cs.po` (chunk `chunk-11ae42d9be1f-00002-of-00002`)

### Purpose
Czech (`cs`) gettext catalog entries for GNOME Control Center UI strings.  
This chunk mainly covers panel text for:
- `users`
- `universal-access`
- `wacom`
- `wellbeing`
- `wwan`
- `shell`
- `subprojects/gvc`

It maps English `msgid` values to Czech `msgstr` translations, including plural forms and UI context-specific variants.

### Important symbols / configuration
- `msgctxt`: disambiguates identical source strings by context (e.g., `"Password mode"`, `"cursor size"`, `"shortcuts dialog"`).
- `#, c-format`: entries with format placeholders (`%s`, `%d`, `%u`, `%ld`) requiring strict placeholder preservation.
- Plural handling via `msgid_plural` + `msgstr[0..2]` (Czech plural categories visible in many entries).
- `#, fuzzy`: marks translations needing review (seen in cursor-size / screen-reader-related strings).
- Translator directives in comments:
  - “Do NOT translate semicolons” for search-keyword entries in `.desktop.in`.
- Obsolete strings prefixed with `#~`: historical translations retained but inactive.

### Dependencies
- Depends on gettext/i18n extraction from source files like `.c`, `.blp`, `.desktop.in`, `.gschema.xml`.
- Bound to source-code string contracts:
  - placeholder types/order
  - context keys (`msgctxt`)
  - pluralization rules expected by gettext runtime.
- Indirectly depends on GNOME panel modules represented in file references (users, wwan, etc.).

### Integration role
- Acts as locale data consumed at runtime to render Czech UI in GNOME Settings.
- Enables discoverability/localized search through translated keyword lists in desktop metadata.
- Supports accessibility and system-critical flows (SIM unlock, password errors, account management) by localizing operational and error messages.

### Risks
- `fuzzy` entries can ship with imprecise wording if not reviewed.
- Placeholder mismatch risk in `c-format` strings (can cause runtime formatting issues or broken messages).
- Search-term lists are sensitive to delimiter formatting; semicolon mistakes can break panel search indexing.
- Some terminology consistency issues are visible (e.g., variant wording/casing across similar labels), which can reduce UX clarity.
- Obsolete `#~` blocks increase maintenance noise and can confuse diff reviews.

### Study notes
- Prioritize QA pass on:
  - all `#, fuzzy` entries
  - all `#, c-format` entries
  - pluralized Czech forms in security/account/network error paths.
- Validate keyword-string syntax in `.desktop.in` search terms (ending semicolon, separator integrity).
- For future source-string changes, track high-impact domains first: authentication, SIM/WWAN lock flows, accessibility labels, and wellbeing status/error text.
