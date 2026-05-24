# Research: sources/desktop/mutter/po/meson.build

Source group: `group-011600-ec1714444e8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/lv.po`

- **Purpose**: Latvian localization catalog for Mutter user-visible strings (keybindings, schema descriptions, CLI options, runtime errors, monitor labels, Wayland/X11 messaging).
- **Important symbols/configuration**:
  - PO header metadata: `Language: lv`, `Plural-Forms: nplurals=3; ...`, `POT-Creation-Date: 2024-09-03`, `PO-Revision-Date: 2024-09-11`.
  - Maps many `msgid` values from `data/*.xml`, `data/*.gschema.xml.in`, and `src/*` C sources to Latvian `msgstr`.
  - Contains `#~` obsolete entries, indicating historical strings retained for translator context.
- **Dependencies**:
  - GNU gettext PO tooling.
  - Upstream Mutter string extraction from schema XML and C sources.
  - Correct plural-form handling by gettext runtime.
- **Integration role**:
  - Installed as part of Mutter locale packs; used at runtime when locale is Latvian.
  - Directly affects Settings text, shortcut descriptions, diagnostics, and compositor option explanations.
- **Risks**:
  - Long technical strings (experimental feature list, Xwayland security options) are high-risk for drift after upstream source changes.
  - Obsolete entries may hide untranslated/new replacements if translation maintenance lags.
  - Terminology inconsistency can confuse advanced settings users.
- **Study notes**:
  - This file appears actively maintained (2024 metadata, modern Mutter/Wayland strings present).
  - Good reference for current Mutter feature surface exposed to users.

## `sources/desktop/mutter/po/mai.po`

- **Purpose**: Maithili localization catalog, but for older **Metacity-era** strings rather than current Mutter terminology/scope.
- **Important symbols/configuration**:
  - Header shows old lineage: `Project-Id-Version: metacity.gnome-2-26`, `POT-Creation-Date: 2009-03-14`.
  - References old paths like `../src/metacity.schemas.in.in.h`, `../src/core/main.c`, `../src/ui/theme-parser.c`.
  - Several `msgstr` are empty, indicating untranslated entries.
- **Dependencies**:
  - GNU gettext PO format.
  - Legacy Metacity source/msgid set (not clearly aligned with modern Mutter catalogs).
- **Integration role**:
  - Acts as historical/legacy translation asset in the tree; may be packaged only if build still includes this locale domain/messages.
  - Useful for backward compatibility archives and linguistic reuse, but not a reliable map of current Mutter UX strings.
- **Risks**:
  - Staleness: bug-report URL and msgids reflect 2009-era GNOME stack.
  - Partial translation coverage can yield English fallback in Maithili locale.
  - Mismatch with modern schema/Wayland/X11 options may mislead maintainers if treated as current.
- **Study notes**:
  - Treat as legacy debt candidate: assess whether to refresh, mark deprecated, or remove from active translation targets.
  - If modernization is planned, start from current POT and migrate valid historical translations selectively.

## `sources/desktop/mutter/po/meson.build`

- **Purpose**: Hooks PO directory into Meson i18n pipeline.
- **Important symbols/configuration**:
  - Single call: `i18n.gettext(meson.project_name(), preset: 'glib')`.
  - Uses project name as gettext domain and GLib preset defaults.
- **Dependencies**:
  - Meson `i18n` module.
  - gettext utilities during build/install.
  - GLib gettext conventions (from `preset: 'glib'`).
- **Integration role**:
  - Central build entry that enables compilation/installation of translations from this `po/` directory.
- **Risks**:
  - Minimal file, but domain naming must match runtime lookup; mismatch would break localization loading.
  - Any Meson/i18n misconfiguration here impacts all locales globally.
- **Study notes**:
  - Very low complexity; key verification point is consistency between `meson.project_name()` domain and code-side gettext domain usage.

