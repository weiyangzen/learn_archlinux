# Research: sources/desktop/gtk/po/az_IR.po

Source group: `group-010630-e23e4dbec48b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/az_IR.po`

- **Purpose**: GNU gettext PO catalog for GTK UI strings in `az_IR` (Iranian Azerbaijani). It localizes runtime text across GDK/GTK core, file chooser, print dialogs, input methods, stock labels, errors, and accessibility labels.
- **Important symbols/configuration**:
  - Header metadata indicates an old base: `Project-Id-Version: gtk+ gtk-2-4`, `POT-Creation-Date: 2010-10-01`.
  - `Language: az_IR`, UTF-8 encoding.
  - `Plural-Forms: nplurals=1; plural=0;` (single plural form behavior).
  - Locale behavior overrides exist, e.g. `calendar:week_start:6` and `default:RTL`.
  - Measurement default is set to `default:mm`.
  - Uses `msgctxt` heavily (`keyboard label`, `Stock label`, `paper size`, etc.) to disambiguate identical English msgids.
- **Dependencies**:
  - Consumed by gettext/libintl at runtime.
  - Tied to GTK/GDK source message keys (references like `gtk/gtkprintunixdialog.c`, `gdk/gdk.c`).
  - Quality depends on msgid/msgctxt stability from the GTK source template (`.pot`).
- **Integration role**:
  - Acts as a localization asset in GTK’s i18n pipeline; compiled into `.mo` and loaded based on locale.
  - Affects UX text in many subsystems (file, print, calendar, input, theme/icon errors, etc.), so broad surface impact.
- **Risks / quality observations**:
  - Large portion of entries are untranslated (`msgstr ""`), so users will see fallback English frequently.
  - Several entries are marked `#, fuzzy`, signaling uncertain/outdated mappings.
  - Some fuzzy translations appear semantically wrong/reused (e.g., `_Color`-like value reused for unrelated labels), raising UI accuracy risk.
  - Old revision date (`2004-09-27`) vs newer template date suggests drift and missing maintenance.
  - Control tokens (`default:RTL`, `calendar:*`, format strings like `%d`, `%s`, `%H:%M`) are sensitive; incorrect translation can break behavior.
- **Study notes**:
  - Prioritize non-empty/fuzzy audit first, especially control-token entries and formatted strings.
  - Validate plural/config correctness against current Azerbaijani locale expectations.
  - Run `msgfmt --check` and gettext QA checks to catch placeholder/token mismatches.
  - For modernization, compare against newer upstream GTK `az`/related catalogs to backfill untranslated strings safely.

