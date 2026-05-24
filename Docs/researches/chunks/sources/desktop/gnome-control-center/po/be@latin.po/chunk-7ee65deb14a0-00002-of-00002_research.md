## File: `sources/desktop/gnome-control-center/po/be@latin.po` (chunk `00002/00002`)

### Purpose
Belarusian (Latin script) gettext catalog for GNOME Control Center and bundled components.  
This chunk localizes user-facing strings for `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `gvc` audio controls.

### Important symbols/configuration
- `msgid` / `msgstr`: source-to-translation mappings.
- `msgctxt`: disambiguates identical English strings by UI context (for example password mode, cursor size, network mode).
- Plural handling via `msgid_plural` + `msgstr[0..2]` (3-form plural language behavior).
- `#, c-format`: translations must preserve printf placeholders and ordering (`%s`, `%d`, `%u`, `%ld`, `%1$u`, `%-d %B`).
- Translator directives in comments are operationally important:
  - “Do NOT translate/localize semicolons” in `.desktop` search keywords.
  - Accessibility/date formatting notes.
- High coupling to GNOME UI resource files (`*.ui`, `*.desktop.in`, `*.policy.in`, `*.gschema.xml`, C sources).

### Dependencies
- GNU gettext toolchain (`xgettext/msgfmt`) and locale runtime loading.
- GNOME Control Center panel modules and schemas referenced in `#:` comments.
- GLib/GTK formatting and plural-resolution behavior at runtime.

### Integration role
- Compiled into locale binaries (`.mo`) and loaded when locale `be@latin` is active.
- Provides all panel labels, toggles, errors, hints, and accessibility text in Settings.
- Supports search discoverability via localized `.desktop` keyword lists.

### Risks
- **Format-string mismatch risk** in `c-format` entries (placeholder type/order drift can crash or misrender).
- **Plural-form correctness risk** if indices don’t align with catalog header plural rule (header not shown in this chunk).
- **Keyword parsing risk** if semicolon structure in search terms is altered.
- **Potential string defect in chunk**:  
  `Failed to load session history file ‘%s’: %s` has translated form `‘%s: %s` (appears to miss closing quote around `%s`), worth validation against upstream/source intent.
- Similar English strings with different contexts (`Unknown error` vs `Unknown Error`) must remain context-safe.

### Study notes
- Treat this as a **partial view**; check header metadata (`Plural-Forms`, charset, language team) in chunk 1.
- Run `msgfmt --check --check-format` on the full PO before merge.
- Spot-check high-risk sections: SIM/PIN/PUK flows, password-policy hints, screen-time chart accessibility descriptions, and `.desktop` keyword tails (`...;` ending).
