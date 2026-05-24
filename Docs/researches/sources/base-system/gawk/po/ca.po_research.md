# Research: sources/base-system/gawk/po/ca.po

Source group: `group-002145-bfaf710975a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/po/ca.po`

**Purpose**
- Catalan gettext catalog for GNU `gawk` diagnostics/help/debugger strings.
- Maps English `msgid` strings from source files (`array.c`, `awkgram.y`, `io.c`, etc.) to Catalan `msgstr`.

**Important symbols/config**
- PO header fields: `Project-Id-Version: gawk 4.1.3h`, `POT-Creation-Date: 2026-01-18`, `PO-Revision-Date: 2016-12-18`.
- Encoding config: `charset=ISO-8859-1`, `Content-Transfer-Encoding: 8bit`.
- Uses standard PO constructs: `#, c-format`, `#, fuzzy`, obsolete entries prefixed by `#~`.
- Contains many format-sensitive messages with placeholders (`%s`, `%d`, `%.*s`) and escaped literals.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and gawk i18n build/install flow.
- Tight coupling to exact upstream `msgid` text from current POT.

**Integration role**
- Compiled into locale catalogs and loaded at runtime when `LANG/LC_MESSAGES` selects Catalan.
- Affects CLI errors, warnings, debugger help, extension/runtime diagnostics, and option/help output.

**Risks**
- Large age gap (`PO-Revision-Date` 2016 vs POT 2026) suggests partial drift.
- Many `fuzzy` and some empty `msgstr` entries imply untranslated or low-confidence strings.
- Visible mojibake in excerpt (`�`, broken accents) indicates encoding/handling risk during edits or rendering.
- `c-format` entries must keep placeholders aligned; mistakes can break runtime formatting.

**Study notes**
- Prioritize review of `fuzzy` and blank translations for newer features (`--csv`, namespace, persistent memory, newer debugger text).
- Validate with `msgfmt --check-format` and an encoding-safe editor preserving ISO-8859-1 (or migrate consistently to UTF-8 if project policy allows).
- Re-run `msgmerge` against current POT, then manual QA for technical terms consistency.


## `sources/base-system/gawk/po/da.po`

**Purpose**
- Danish gettext catalog for GNU `gawk` user-facing and diagnostic text.

**Important symbols/config**
- Header: `Project-Id-Version: gawk 4.1.1d`, `POT-Creation-Date: 2026-01-18`, `PO-Revision-Date: 2015-05-18`.
- Encoding: `charset=iso-8859-1`, `8bit`.
- Includes `Plural-Forms: nplurals=2; plural=(n != 1);` (important for plural message handling).
- Uses `c-format`, `fuzzy`, and many obsolete `#~` historical translations.

**Dependencies**
- Same gettext/gawk localization pipeline as other `po/*.po` catalogs.
- Depends on unchanged `msgid` identities from source extraction.

**Integration role**
- Provides Danish output for parser/runtime/debugger/help messages across gawk core and extensions.

**Risks**
- Staleness is likely (2015 revision vs 2026 POT), with many fuzzy/untranslated updates.
- Placeholder-heavy diagnostics raise format-string correctness risk if translation edits drift from `msgid`.
- Mixed old/new entries can produce inconsistent terminology or fallback-to-English behavior.

**Study notes**
- Focus QA on recently added domains: sandbox/persistent memory/CSV/namespace/debugger command docs.
- Run `msgfmt --check --check-format` and diff against POT to identify untranslated/fuzzy hotspots.
- Keep plural handling intact (`Plural-Forms`) when updating any pluralized entries.

