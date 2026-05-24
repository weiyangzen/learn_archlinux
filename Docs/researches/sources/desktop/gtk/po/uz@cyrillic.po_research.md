# Research: sources/desktop/gtk/po/uz@cyrillic.po

Source group: `group-010708-3767c4b90e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/uz@cyrillic.po`

### Purpose
GNU gettext PO catalog for GTK/GDK Uzbek (Cyrillic) localization. It maps English UI/runtime strings (`msgid`) to Uzbek Cyrillic translations (`msgstr`) across core toolkit surfaces: dialogs, file chooser, printing stack, input methods, icon/theme errors, and accessibility labels.

### Important symbols / configuration
- PO header metadata defines locale and tooling:
  - `Language: uz@cyrillic`
  - `Content-Type: text/plain; charset=UTF-8`
  - `POT-Creation-Date: 2010-10-01`
  - `PO-Revision-Date: 2008-12-28` (older than template date)
- Uses gettext features:
  - `msgctxt` for disambiguation (`keyboard label`, `Stock label`, `paper size`, etc.).
  - plural handling via `msgid_plural` + indexed `msgstr[n]`.
  - `#, fuzzy` marks uncertain/needs-review translations.
- Large domain coverage from source references:
  - `gdk/*`, `gtk/*`, `modules/printbackends/*`, `modules/input/*`, `tests/*`.
- Contains many untranslated entries (`msgstr ""`) and several legacy obsolete entries (`#~ msgid`).

### Dependencies
- Runtime dependency on gettext/libintl loading correct locale catalog.
- Tied to GTK/GDK source string keys; exact `msgid` stability matters.
- Depends on locale/plural-rule configuration for correct plural form selection.
- Interacts with platform-specific backends (X11/Win32/CUPS/LPR/PAPI) through translated status/error strings.

### Integration role
Acts as the Uzbek Cyrillic language layer for GTK applications. Any app using GTK stock/UI/system messages in this locale will surface strings from this file, including:
- command-line help/options,
- file chooser and recent files UX,
- printing dialogs and printer-state messages,
- keyboard accelerator and key-name labels,
- color/font/theme/input-method UI text.

### Risks
- Stale catalog vs newer POT can cause fallback to English for missing keys.
- `fuzzy` entries may ship incorrect semantics.
- Empty plural translations risk broken grammar or runtime fallback.
- Inconsistent translation style (some terms untranslated in English, some Cyrillicized) may reduce UX consistency.
- Critical dialog strings (auth, print errors, file operations) with missing translations can impact usability.

### Study notes
- Prioritize review of `#, fuzzy`, empty `msgstr`, and plural blocks first.
- Validate plural rules for Uzbek in Cyrillic locale to ensure `msgstr[n]` indexing is correct.
- Compare high-impact flows: file chooser, authentication, print pipeline, and error handling.
- Normalize terminology for recurring UI concepts (`Printer`, `Orientation`, `Authentication`, `Invalid`, etc.).
- Obsolete (`#~`) entries are useful for historical context but not active at runtime.

