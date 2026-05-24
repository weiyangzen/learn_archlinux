# Research: sources/desktop/gtk/po/ar.po

Source group: `group-010627-35a8ee58e08a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/po/ar.po`

**Purpose**
- Arabic localization catalog (`gettext` PO) for GTK/GDK user-facing strings, CLI messages, accessibility labels, printing dialogs, inspector UI, input methods, and backend errors.
- Maps original `msgid` strings from many GTK source files to Arabic `msgstr`, including pluralized and context-specific UI text.

**Important symbols / configuration**
- Header metadata defines locale behavior:
  - `Language: ar`
  - `Plural-Forms: nplurals=6; ...` (Arabic 6-form plural logic)
  - `X-Project-Style: gnome`
  - Revision and translator lineage (long-term maintained translation).
- Heavy use of `msgctxt` to disambiguate identical English strings across domains (`keyboard label`, `Stock label`, `print operation status`, etc.).
- Contains plural entries via `msgid_plural` + `msgstr[0..5]`.
- Includes formatting-sensitive strings (`%s`, `%d`, `%Id`, `%Y`, time/date formats), and behavior flags encoded as text values (for example `default:RTL`, `calendar:week_start:7`, `%Id` digit shaping).
- Includes obsolete historical translations marked with `#~` and at least one `#, fuzzy` marker in current excerpt.

**Dependencies**
- Runtime dependency on GNU `gettext`/locale loading pipeline.
- Depends on GTK source message extraction (`xgettext`/POT sync) and exact placeholder compatibility with C code (`c-format` entries).
- Semantically tied to many GTK subsystems: GDK backends (X11/Wayland/Win32/Mir/Quartz), a11y, file chooser, print backends (CUPS/cloudprint/file/lpr), inspector, and UI `.ui` resources.

**Integration role**
- Central language pack for Arabic UX across toolkit components; affects applications that link GTK and use Arabic locale.
- Controls RTL defaults and localized digits/labels, influencing visual layout and keyboard/accessibility discoverability.
- Serves as a compatibility layer between low-level system/backend errors and user-comprehensible Arabic text.

**Risks / quality concerns**
- Multiple entries are untranslated (`msgstr ""`) in this snapshot, causing fallback to English in Arabic UI.
- Some key labels are intentionally left as Latin terms (`Tab`, `Ctrl`, `Alt`, etc.); this may be acceptable for keyboard conventions but can reduce localization consistency.
- Format-string risk: `%d/%Id/%s` mismatches or altered punctuation in translated strings can break rendering or runtime formatting if not validated.
- Locale-behavior strings (`calendar:*`, `default:RTL`, `%Id`) are configuration-like; incorrect edits can break UI behavior rather than just wording.
- `#, fuzzy` and obsolete `#~` blocks indicate potential merge drift from upstream POT updates.

**Study notes**
- Prioritize auditing `msgstr ""`, `#, fuzzy`, and `c-format` entries first in any QA pass.
- Verify plural correctness in real UI flows (counts 0/1/2/few/many/other) since Arabic plural rules are complex.
- Pay special attention to context-heavy domains (inspector, printing, keyboard labels) where mistranslation can harm expert workflows.
- For maintenance, track upstream POT date/version and run automated `msgfmt --check` plus manual RTL/bi-di UI smoke tests.

