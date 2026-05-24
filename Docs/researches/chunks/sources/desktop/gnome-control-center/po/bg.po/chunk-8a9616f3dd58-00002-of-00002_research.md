### `sources/desktop/gnome-control-center/po/bg.po` (CHUNK `...00002-of-00002`)

**Purpose**
- Bulgarian (`bg`) localization catalog for GNOME Control Center UI text.
- This chunk covers strings for many panels: Sound, System (About/DateTime/Region/Remote Desktop/SSH/Users), Universal Access, Wacom, Wellbeing, WWAN, and shell/app metadata.

**Important symbols/configuration**
- Standard gettext entries: `msgid`, `msgstr`, plus `msgctxt` for disambiguation (for example volume/windowing/fingerprint states).
- Uses `#, c-format` and plural pairs (`msgid_plural` + indexed `msgstr[n]`) for runtime-formatted strings.
- Source mapping via `#:` comments ties each string to concrete `.c`, `.blp`, `.desktop.in`, `.policy.in`, `.gschema.xml` files.
- Translator constraints embedded in comments:
  - Search-keyword lists must keep semicolon delimiters and trailing `;`.
  - Placeholder and markup preservation (`%s`, `%u`, `%d`, `%B`, `%R`, `<b>…</b>`, accelerator `_` markers).

**Dependencies**
- GNU gettext pipeline (PO compilation to MO at build/install).
- GNOME Control Center panel code and UI blueprints (`.c`, `.blp`) that call translation lookups.
- Desktop metadata/polkit/schema consumers (`.desktop`, `.policy`, `.gschema`) that load translated text at runtime.

**Integration role**
- Provides localized UX text, action labels, errors, hints, and search aliases across core settings panels.
- Also localizes CLI/help and shell-level strings (`cc-application`, shortcuts dialog, appdata), so it impacts both GUI and command usage surfaces.

**Risks observed in this chunk**
- Placeholder/format drift risk: incorrect `%` tokens or reordered format assumptions can break runtime formatting.
- Markup/accelerator risk: malformed HTML-like tags or conflicting `_` mnemonics can cause UI glitches/accessibility issues.
- Search discoverability risk: keyword lists are long and mixed-language; missing separators or noisy terms reduce panel search quality.
- Potential translation quality issue spotted: `"_Locate Pointer"` appears translated as “Откриване на принтер” (“locate printer”), likely semantic mismatch.

**Study notes**
- This is a partial view (second byte range), so header-level PO metadata (e.g., plural-form definition) is not visible here.
- For behavior tracing, prioritize referenced source files around high-risk strings:
  - formatted/date-time strings in `panels/system/datetime/*.c`
  - auth/error flows in `panels/system/users/*.c` and `panels/wwan/*.c`
  - search terms in `gnome-*-panel.desktop.in` files.
