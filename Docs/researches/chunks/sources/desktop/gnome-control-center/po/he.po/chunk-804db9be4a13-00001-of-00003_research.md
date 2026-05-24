## `sources/desktop/gnome-control-center/po/he.po` (chunk `00001-of-00003`)

- **Purpose:** Hebrew localization catalog for GNOME Control Center UI strings (`msgid` → `msgstr`) across many panels (Apps, Network, Privacy, Power, Printers, etc.).
- **File type/scope:** GNU gettext `.po` file with source references (`#:`) to `.blp`, `.ui`, `.c`, `.desktop.in`, `.policy.in` files; this chunk is a **partial view** of a much larger file.

- **Important symbols/configuration:**
- Header metadata: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: he`, `X-Generator: Poedit 3.8`.
- Plural rules are explicitly configured: `Plural-Forms: nplurals=4; ...` (critical for Hebrew grammar).
- Context-aware keys appear via `msgctxt` (e.g., security/profile/rotation contexts), preventing ambiguous translations.
- Pluralized entries use `msgid_plural` + `msgstr[0..3]`.
- Format-sensitive entries use `#, c-format` with placeholders like `%s`, `%d`, `%u`, `%1$s`, requiring exact placeholder preservation.
- Mnemonic markers (`_`) are embedded in many UI labels and must remain consistent with GTK/GNOME shortcut behavior.

- **Dependencies:**
- Gettext pipeline (`xgettext/msgfmt`) and GNOME i18n loading at runtime.
- Source-string stability in referenced GNOME Control Center modules; msgids are tightly coupled to upstream source.
- Runtime UI frameworks consuming these strings (GTK/Libadwaita definitions in `.blp`/`.ui`).

- **Integration role:**
- Provides user-visible Hebrew text for virtually all core settings surfaces.
- Impacts accessibility and usability directly (labels, toggles, errors, confirmation dialogs, security/policy messaging).
- Also localizes `.desktop` keyword strings, affecting Settings search discoverability.

- **Risks observed in this chunk:**
- **Placeholder/date format risk:** `"%b %e, %Y"` appears translated as `"%e ב%b, 2013"` (hardcoded year), likely incorrect and potentially user-visible.
- **Semantic inconsistency risk:** some entries appear mistranslated (example: display rotation `Left` rendered as `ימין`).
- **Numeric mismatch risk:** example `1Mb/sec` appears translated as `10 מ״ב/שנייה`.
- **Terminology/typo quality risk:** multiple likely typos or awkward forms (e.g., “קביצם”, “קריעת”, “גיש לקבצים”), which can reduce UX clarity.
- **Chunk truncation risk:** ends mid-entry (`ms`), so validation of catalog completeness cannot be done from this chunk alone.

- **Study notes (next pass focus):**
- Validate all `c-format` placeholders and positional args.
- Run consistency checks for directional/system-critical terms (Left/Right, On/Off, security states).
- Audit mnemonic collisions (`_`) in high-density dialogs.
- Re-review pluralized Hebrew forms for counts 1/2/10+ edge cases.
- Continue with chunks `00002` and `00003` before drawing completeness conclusions.
