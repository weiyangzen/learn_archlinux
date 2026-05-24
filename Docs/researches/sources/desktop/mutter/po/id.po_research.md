# Research: sources/desktop/mutter/po/id.po

Source group: `group-011595-3f76ebf99191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/hy.po`
- **Purpose:** Armenian (`hy`) gettext catalog for legacy Metacity-era strings (window manager UI, errors, keybindings, theme parser diagnostics, GConf schema text).
- **Important symbols/configuration:** Old header metadata (`Project-Id-Version: metacity.HEAD.hy`, 2005 POT/revision dates), many `c-format` entries (`%s`, `%d`, `%g`), accelerator markers (`_`), and large schema/help text blocks from `metacity.schemas.in.h`.
- **Dependencies:** GNU gettext PO pipeline; source string IDs from Metacity/Mutter C files and schema/templates; runtime locale loading in WM/UI components.
- **Integration role:** Provides localized strings for window operations, keyboard navigation, configuration descriptions, theme parser/runtime errors, and developer tools (theme viewer).
- **Risks:**
  - Significant incompleteness: many trailing entries have empty `msgstr`.
  - Mixed-quality/stale translation: some awkward/incorrect Armenian phrasing; some untranslated English retained.
  - Format/accelerator risk: `c-format` placeholders and mnemonic underscores must match source exactly.
  - Legacy config domain references (GConf/Metacity) may be obsolete in modern Mutter paths.
- **Study notes:** Treat as historical/low-fidelity locale data; prioritize validation with `msgfmt --check` and coverage review before relying on it in current Mutter localization quality analysis.

### `sources/desktop/mutter/po/ia.po`
- **Purpose:** Interlingua (`ia`) translation catalog for modern Mutter (GNOME main branch), covering shortcuts, schema descriptions, X11/Wayland diagnostics, and MDK UI.
- **Important symbols/configuration:** Modern metadata (`Report-Msgid-Bugs-To` GitLab, `Plural-Forms: nplurals=2; plural=(n > 1);`, Damned Lies `X-DL-*` fields), many schema/help long-form strings in `org.gnome.mutter*.gschema.xml.in`.
- **Dependencies:** gettext tooling + GNOME localization workflow; strings sourced from XML keybinding specs, GSettings schema templates, C sources under `src/`, and MDK UI files.
- **Integration role:** User-facing localization for keyboard shortcut names/categories, settings descriptions, compositor/runtime messages, and development-kit UI text.
- **Risks:**
  - Partial translation coverage: many new entries are still empty (`msgstr ""`), especially monitor movement, window management extras, schema docs, and MDK/Xwayland strings.
  - Mixed UX language due to fallback to English for untranslated keys.
  - `c-format` correctness still needs validation on translated entries.
- **Study notes:** This file appears mid-translation (“Translating” state); compare against a more complete locale (e.g., `id.po`) to identify untranslated clusters by subsystem.

### `sources/desktop/mutter/po/id.po`
- **Purpose:** Indonesian (`id`) translation catalog for Mutter (GNOME 49-era strings), broadly covering navigation, windows/system shortcuts, schemas, Wayland/Xwayland policy text, MDK UI, and runtime diagnostics.
- **Important symbols/configuration:** Up-to-date header (`POT-Creation-Date: 2025-12-03`, `PO-Revision-Date: 2026-01-23`), `Plural-Forms: nplurals=1; plural=0;`, extensive translated long descriptions and `c-format` messages.
- **Dependencies:** Same gettext/GNOME i18n pipeline; tied to schema XML, C source diagnostics, and UI `.ui` files (including newer MDK launcher editor strings).
- **Integration role:** Likely high-coverage production locale for Indonesian users across compositor UI, settings descriptions, and error/reporting surfaces.
- **Risks:**
  - Minor terminology/typo consistency issues (e.g., occasional spelling artifacts) can affect polish.
  - Placeholder/quote style must remain exact for `c-format` and smart-quote strings.
  - Long technical policy strings (Xwayland/security) are high-risk for drift when upstream source changes.
- **Study notes:** Use `id.po` as a “near-complete modern baseline” for comparing translation completeness and subsystem evolution versus less complete locales (e.g., `ia.po`, legacy `hy.po`).

