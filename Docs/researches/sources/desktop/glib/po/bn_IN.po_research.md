# Research: sources/desktop/glib/po/bn_IN.po

Source group: `group-009921-850848e0767e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/po/bn_IN.po`

**Purpose**
- Bengali (India) gettext catalog for GLib/GIO user-facing strings (CLI help, runtime errors, date/time names, filesystem/network/socket/D-Bus diagnostics).
- Maps upstream English `msgid` to Bengali `msgstr` so GLib-based tools/apps localize output under locale `bn_IN`.

**Important symbols/configuration**
- PO header metadata defines localization behavior:
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
  - `POT-Creation-Date` / `PO-Revision-Date` both 2014-09-23 in this snapshot.
- Uses gettext constructs heavily:
  - `msgid` / `msgstr`
  - pluralized `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - contextual keys via `msgctxt` (notably `GDateTime` month/day/AM/PM variants)
  - `#, c-format` entries requiring strict placeholder preservation.
- Contains obsolete/fuzzy history blocks (`#~`, `#, fuzzy`) at tail, indicating aging or partially reviewed translations.

**Dependencies**
- Consumed by gettext/msgfmt toolchain during GLib localization packaging.
- Coupled to GLib/GIO source string extraction (`xgettext`) from many modules (`gio/*`, `glib/*` references embedded as comments).
- Runtime dependency is locale selection (`LANG/LC_MESSAGES`) in applications using GLib translation domains.

**Integration role**
- Central language pack input for Bengali-India in this repository’s GLib source mirror.
- Affects UX across multiple binaries (`gapplication-tool`, `gdbus-tool`, `gsettings-tool`, `glib-compile-*`) and core library error paths.

**Risks / quality concerns observed**
- High format-safety risk area: many `%s/%d/%lu` and plural entries; any placeholder drift can break runtime formatting.
- Some translations appear semantically inconsistent (example: English “Print version” translated as “ঠিকানা মুদ্রণ” = “print address”).
- At least one obvious unit-string anomaly: `%.1f PiB` mapped to `%.1f °C`, likely incorrect and user-visible.
- File age (2014 revision) suggests potential mismatch with newer upstream msgids and untranslated deltas.

**Study notes**
- Prioritize QA on:
  - `c-format` entries and plural pairs.
  - CLI help text consistency (`gapplication`, `gdbus`, `gsettings`, `gresource`).
  - `GDateTime` context variants (with/without day) and abbreviated month/day forms.
- For maintenance, compare against current upstream POT and run `msgfmt --check --check-format` plus linguistic review for obvious semantic errors.

