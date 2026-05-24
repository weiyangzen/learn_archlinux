## `sources/desktop/gnome-control-center/po/zh_CN.po` (chunk `c605fe0923a1-00002-of-00002`)

**Purpose**
- Chinese (`zh_CN`) gettext catalog for GNOME Control Center UI text.
- This chunk covers active translations for multiple panels (Universal Access, Wacom, Wellbeing, WWAN, shell, gvc) plus a very large obsolete-history tail (`#~` entries).

**Important symbols/configuration**
- Core gettext entries: `msgid`/`msgstr`.
- Context disambiguation: `msgctxt` (e.g., cursor size labels, shortcut dialog labels).
- Plurals: `msgid_plural` with `msgstr[0]` (Chinese singular-form usage).
- Format-sensitive strings: `#, c-format` with placeholders like `%s`, `%d`, `%u`, `%<PRIX64>`.
- Translator constraints in comments, notably search-keyword strings requiring literal semicolon-separated format and trailing semicolon.
- UI accelerator markers (`_`) and localized mnemonic suffixes like `(_M)`.

**Dependencies**
- Depends on gettext tooling/runtime (`msgfmt`/libintl) and GNOME panel source references (`.c`, `.blp`, `.desktop.in`, `.gschema.xml`).
- Tied to source-string stability in upstream GNOME Control Center; any `msgid` changes invalidate matches.

**Integration role**
- Built into compiled locale resources used at runtime by GNOME Settings.
- Provides end-user text for accessibility, input/stylus, mobile network, wellbeing, and shell navigation/search metadata.

**Risks**
- Placeholder drift risk (`%` specifiers/order/count mismatch) can break runtime formatting.
- Mnemonic conflicts or broken accelerators from `_`/`(_X)` handling.
- Search keyword lines are brittle; malformed semicolon lists can degrade Settings search discoverability.
- Obsolete `#~` block is huge; tooling that doesn’t filter obsolete entries may produce noisy QA metrics.
- Terminology consistency risk across related panels (e.g., SIM/PIN/PUK, accessibility terms) due to long-lived historical entries.

**Study notes**
- This is the trailing half of the file (chunk starts mid-entry), so context is partial by design.
- For validation focus: `msgfmt --check --check-format` and targeted review of `c-format`, `msgctxt`, and `.desktop` search-term entries.
- Treat `#~` strings as historical reference only; prioritize non-obsolete entries for current behavior.
