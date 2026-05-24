## `sources/desktop/gnome-control-center/po/he.po` (chunk `00002/00003`)

### Purpose
- Hebrew localization catalog for GNOME Control Center, mapping English `msgid` UI strings to Hebrew `msgstr`.
- This chunk covers many panels: `users`, `universal-access`, `wacom`, `wellbeing`, `wwan`, `shell`, and `subprojects/gvc`.

### Important symbols and localization mechanics
- `#:` source references tie each string to UI/code files (`.blp`, `.c`, `.desktop.in`, `.policy.in`, `.gschema.xml`).
- `msgctxt` disambiguates same English text in different contexts (for example fingerprint state, shortcut dialog labels).
- `#, c-format` marks strings with runtime placeholders (`%s`, `%u`, `%d`) that must be preserved exactly.
- Plurals use `msgid_plural` with multiple `msgstr[n]` entries; Hebrew plural handling is active in this chunk.
- Mnemonics are encoded via `_` in translatable labels and must remain unique per dialog.
- Obsolete history entries use `#~` and include a large backlog of removed/legacy strings.

### Dependencies and integration role
- Consumed by gettext at build/runtime; depends on stable msgids emitted by GNOME Control Center modules.
- Integrates directly with UI behavior and accessibility copy (errors, hints, onboarding, warnings, device states).
- Search-term strings in `.desktop.in` entries are localization-critical for GNOME Settings panel discoverability.

### Risks observed in this chunk
- Placeholder/markup safety risk: many strings include `%` placeholders and HTML-like tags (`<b>…</b>`).
- Mnemonic collision risk: heavy use of `_` accelerators across dense dialogs.
- Terminology drift risk across panels (domain/realm/login/security terms, WWAN/network labels).
- Mixed translation completeness: some `gschema` entries remain English in `msgstr` in this chunk.
- BiDi/punctuation consistency risk due to Hebrew plus Latin tokens (`SIM`, `5G`, `PIN`, `%s`) and directional marks.
- Large `#~` obsolete section can hide regressions and increase maintenance noise.

### Study notes
- Verify header/plural rule section in chunk `00001` before editing pluralized entries.
- Run `msgfmt --check` and placeholder-format checks after changes.
- Audit accelerator uniqueness per dialog (`users`, `wwan`, `universal-access`) rather than per-file globally.
- If reducing maintenance debt, consider pruning stale `#~` entries only with project policy confirmation.
