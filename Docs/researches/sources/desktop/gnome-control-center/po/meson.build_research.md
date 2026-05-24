# Research: sources/desktop/gnome-control-center/po/meson.build

Source group: `group-010171-1a2979c000c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/ky.po`
- **Purpose:** Kyrgyz (`ky`) gettext catalog for GNOME Control Center UI strings across many panels (background, bluetooth, color, network, power, printers, region, sound, user-accounts, etc.).
- **Important symbols/configuration:**
  - Header metadata: `Language: ky`, `Plural-Forms: nplurals=1; plural=0;`, `POT-Creation-Date: 2012-09-25`.
  - Uses `msgctxt` for disambiguation (for example background style, device kinds, proxy method, battery power context).
  - Contains pluralized entries (`msgid_plural` + `msgstr[0]`) consistent with Kyrgyz single plural form rule.
  - Includes many untranslated `msgstr ""` and several `#, fuzzy` markers.
- **Dependencies:** Consumed by GNU gettext/GLib i18n runtime; string references map to C sources, UI templates, `.desktop` metadata, and policy files.
- **Integration role:** Provides localized runtime text for Control Center panels; affects UI labels, warnings, button captions, search keywords, and accessibility text.
- **Risks:**
  - Untranslated/fuzzy entries can surface English text in Kyrgyz locale.
  - Old catalog vintage (2012) may lag source evolution and terminology consistency.
  - Keyword translations in desktop entries affect Settings search discoverability.
- **Study notes:**
  - Good file for mapping panel/domain vocabulary and spotting localization debt hotspots.
  - Context-heavy entries (`msgctxt`) are important to avoid semantic mistranslation.
  - Plural handling is simple here (`nplurals=1`), so plural QA differs from multi-form locales.

## `sources/desktop/gnome-control-center/po/mai.po`
- **Purpose:** Maithili (`mai`) translation catalog for an older GNOME Control Center structure (legacy “capplets” era).
- **Important symbols/configuration:**
  - Header metadata: `Language: mai`, `Plural-Forms: nplurals=2; plural=(n!=1);`, `POT-Creation-Date: 2009-03-14`.
  - Large coverage of legacy modules: `about-me`, `appearance`, `default-applications`, `display`, `keyboard`, `mouse`, `network`, `windows`, `typing-break`, `font-viewer`.
  - Many untranslated fingerprint/accessibility and newer-ish entries remain `msgstr ""`.
- **Dependencies:** Standard gettext pipeline; string refs target historical source paths (`../capplets/...`, `../libslab/...`, `../typing-break/...`).
- **Integration role:** Localizes legacy Control Center UI and related tools/components in Maithili.
- **Risks:**
  - Path/module mismatch with modern GNOME Control Center layout indicates potential archival/legacy status.
  - High untranslated ratio in security/accessibility flows can degrade UX consistency.
  - Mixed translated/untranslated technical terminology can confuse users.
- **Study notes:**
  - Useful for historical architecture research: shows pre-panel GNOME settings organization.
  - Compare against newer `.po` files to track module renames and feature migration.
  - Pluralization differs from `ky.po` and must be validated separately in any migration.

## `sources/desktop/gnome-control-center/po/meson.build`
- **Purpose:** Registers i18n extraction/installation for this `po` subtree in Meson.
- **Important symbols/configuration:**
  - `i18n.gettext(control_center_gettext, data_dirs: its_dir, preset: 'glib')`
  - `preset: 'glib'` selects GLib-oriented gettext behavior.
  - `data_dirs: its_dir` indicates ITS rules are used for translatable data files (e.g., XML/UI/desktop metadata handling).
- **Dependencies:** Meson `i18n` module; external variables (`control_center_gettext`, `its_dir`) must be defined by parent build scripts.
- **Integration role:** Build-time hook that turns PO catalogs into installable translation artifacts and ensures extraction rules apply consistently.
- **Risks:**
  - If `its_dir` or domain variable wiring is wrong upstream, translations may not be extracted/installed correctly.
  - Misconfigured gettext domain causes runtime lookup misses (falling back to source language).
- **Study notes:**
  - This file is intentionally minimal; most behavior is inherited from top-level Meson config and gettext domain setup.
  - For troubleshooting missing translations, trace where `control_center_gettext` and `its_dir` are defined.

