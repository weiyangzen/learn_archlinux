# Research: sources/desktop/mutter/po/hi.po

Source group: `group-011593-712840e4b76d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/he.po`

**Purpose**
- Hebrew localization catalog for Mutter UI, keybinding labels, GSettings descriptions, CLI/help strings, MDK UI text, runtime notifications, and X11/Wayland diagnostics.

**Important symbols/configuration**
- PO header metadata is current for this branch (`POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-09`).
- `Plural-Forms` is Hebrew-specific (`nplurals=4`), critical for correct plural selection.
- Uses `msgctxt` and `#, c-format` entries (format placeholders must be preserved).
- Contains many `#~` obsolete historical strings (Metacity-era backlog retained in file).

**Dependencies**
- GNU gettext toolchain/runtime (`msgid`/`msgstr` resolution by locale).
- Source string producers referenced in comments: keybinding XMLs, GSettings schemas, Mutter core/Wayland/X11 C sources, MDK `.ui` files.
- Translator tooling metadata suggests Poedit-based updates.

**Integration role**
- Loaded when locale is `he` to present Hebrew text across compositor settings/help/shortcuts/errors.
- Bridges multiple subsystems (desktop keybindings, schema docs, CLI options, monitor/pad/status messages).

**Risks**
- Several active entries remain untranslated (English copied into `msgstr`), causing mixed-language UX.
- Placeholder integrity risk in `c-format` strings if edited incorrectly.
- Large obsolete tail increases maintenance noise and review difficulty.
- Rapidly changing schema/feature text (experimental/Xwayland options) can drift from upstream intent.

**Study notes**
- Prioritize untranslated live entries (not `#~`) before stylistic cleanup.
- Validate with `msgfmt --check` and placeholder-focused review.
- Treat long security/feature descriptions in schema strings as high-impact consistency targets.

---

## FILE: `sources/desktop/mutter/po/hi.po`

**Purpose**
- Hindi localization catalog for Mutter’s user-visible strings: navigation/window actions, GSettings docs, Wayland/Xwayland policy text, and backend/runtime messages.

**Important symbols/configuration**
- Header is older snapshot (`POT-Creation-Date: 2024-09-20`, `PO-Revision-Date: 2024-09-24`).
- `Plural-Forms: nplurals=2; plural=(n != 1);` (Hindi plural handling).
- Includes `msgctxt`/`c-format` entries and long schema description blocks.
- Compared to `he.po`, this catalog appears tied to an older source template (different line refs/options set).

**Dependencies**
- gettext runtime and PO validation tooling.
- Same source families: `data/*.xml`, `org.gnome.mutter*.gschema.xml.in`, `src/*` C modules.
- Translator workflow indicates Gtranslator/Weblate-era edits.

**Integration role**
- Provides Hindi UI/diagnostic text for Mutter at runtime under `hi` locale.
- Covers both UX-facing commands and technical admin/developer-facing strings (e.g., compositor startup flags, Xwayland controls).

**Risks**
- Template age mismatch vs newer Mutter can leave missing/new strings untranslated in current builds.
- Technical Hindi phrasing is sometimes literal/awkward, risking comprehension for complex settings.
- `c-format` and tokenized entries still require strict placeholder preservation.

**Study notes**
- Rebase/sync against latest POT first, then fill newly introduced strings.
- Run validation (`msgfmt --check`) and spot-check long explanatory entries for clarity.
- Prioritize high-visibility paths: keybindings, window actions, and critical error messages.

