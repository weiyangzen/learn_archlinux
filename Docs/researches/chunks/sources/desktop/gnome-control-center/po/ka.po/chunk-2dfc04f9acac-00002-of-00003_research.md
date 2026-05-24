## `sources/desktop/gnome-control-center/po/ka.po` (chunk `2dfc04f9acac-00002-of-00003`)

**Purpose**
This chunk is a Georgian (`ka`) gettext catalog segment for GNOME Control Center (Settings), mapping English UI/source strings (`msgid`) to Georgian translations (`msgstr`) across many settings panels.

**Important symbols / configuration seen**
- `msgid` / `msgstr`: core translation pairs.
- `msgctxt`: context-disambiguated translations (for identical English strings with different meanings).
- `msgid_plural` + `msgstr[0]`, `msgstr[1]`: plural forms for Georgian.
- `#, c-format`: format-string entries requiring placeholder preservation (`%s`, `%d`, `%u`, etc.).
- Translator comments with strict rules (notably search keyword entries requiring semicolon-separated lists ending in `;`).
- Obsolete translations marked with `#~`, indicating legacy/deprecated strings retained for history.

**Dependencies**
- GNU gettext toolchain/runtime (`po` processing, `msgfmt` validation).
- String extraction inputs from GNOME Control Center sources: `.blp`, `.c`, `.desktop.in`, `.gschema.xml`, policy files.
- UI behavior dependencies on correct markup/escaping (`<b>…</b>`, `&amp;`), accelerator markers (`_`), and format placeholders.

**Integration role**
This file localizes major GNOME Settings areas visible in this chunk: privacy, search, sharing, sound, system/about/datetime/region/remote desktop/SSH/users, accessibility, Wacom, wellbeing, WWAN, and shell/app metadata. It directly affects end-user UI text, search discoverability keywords, dialogs, errors, and command/help strings.

**Risks in this chunk**
- Placeholder corruption risk in `c-format` strings if `%` tokens diverge from source.
- Search keyword entries can break discoverability if semicolon rules are violated.
- Accelerator conflicts (`_`) may create duplicate/awkward shortcuts in Georgian UI.
- Markup/escaping mistakes can break rendering or produce literal tags/entities.
- Consistency risk across repeated terms (e.g., “Unknown”, network/security terms, panel names).
- Possible semantic mistranslations/inversions in some weekday/label entries should be reviewed.
- Large `#~` obsolete block increases maintenance noise and can hide regressions during updates.

**Study notes**
- This is a middle chunk; header metadata (including `Plural-Forms`) is not visible here and should be verified in chunk 1/full file.
- Run strict checks: `msgfmt --check --check-format` and keyword-specific review for `.desktop` search-term strings.
- Prioritize QA on high-impact/security/account flows (users, passwords, remote desktop, SIM unlock, privacy permissions) and on strings with markup/placeholders.
