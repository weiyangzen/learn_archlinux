## `sources/base-system/shadow/po/fr.po` (chunk `00001/00002`)

### Purpose
- French gettext catalog (`fr.po`) for `shadow` user/group/account management tooling and related manpage text.
- Maps English `msgid` strings to French `msgstr` for CLI output, errors, prompts, and help text (`passwd`, `login`, `su`, `useradd`, `usermod`, `group*`, `newgrp`, etc.).

### Important symbols/configuration
- PO header metadata is present and important for tooling:
  - `Project-Id-Version: shadow-man-pages 4.16.0`
  - `POT-Creation-Date: 2025-12-30`
  - `PO-Revision-Date: 2024-07-06`
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Uses gettext directives heavily:
  - `#, c-format` for printf-style placeholder validation.
  - `msgid_plural` + `msgstr[0]/msgstr[1]` for pluralization.
  - `#, fuzzy` entries indicating translation needs review.
  - `#~` obsolete/deprecated entries retained for history.

### Dependencies
- GNU gettext pipeline (`xgettext`/`msgmerge`/`msgfmt`) and runtime `libintl` locale loading.
- Upstream `shadow` source strings must stay placeholder-compatible (`%s`, `%ld`, `%ju`, newline/tab formatting).

### Integration role
- Build-time localization asset consumed to generate French message catalogs (`.mo`), then loaded at runtime based on locale (`LANG`/`LC_MESSAGES`).
- Affects operator-facing UX and potentially admin decision quality for security/account operations.

### Risks observed in this chunk
- Many `fuzzy` entries: likely stale or partially incorrect translations after source string updates.
- Formatting-sensitive strings (usage blocks, tabs, trailing `\n`) risk layout breakage or confusing CLI help if mismatched.
- Placeholder/type drift risk (`%d` vs `%jd`, etc.) in translated strings can cause runtime formatting errors.
- Mixed translation quality/terminology consistency issues visible (spelling/wording inconsistencies, some untranslated fragments like `**Never logged in**`).
- Large obsolete block (`#~`) increases maintenance noise and review burden.

### Study notes for next pass
- Run strict PO checks (`msgfmt --check --check-format`) and prioritize fixing `fuzzy` `c-format` entries first.
- Compare updated `%jd`/`%ju` families carefully across all fuzzy lines.
- Review security-critical prompts/errors first (`passwd`, `su`, `login`, account lock/expiry, SELinux messages).
- Since this is chunk 1/2 and ends mid-obsolete content, confirm in chunk 2 whether active (non-`#~`) entries remain and whether header/status metadata is still coherent.
