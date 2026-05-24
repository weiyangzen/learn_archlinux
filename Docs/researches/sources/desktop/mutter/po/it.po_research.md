# Research: sources/desktop/mutter/po/it.po

Source group: `group-011596-e55e2e43a476`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/ig.po`
- **Purpose:** Igbo localization catalog for legacy Metacity-era strings (window manager UI, keybindings, theme parser, session/X11/runtime errors), still present in Mutter source tree history.
- **Important symbols/config:** PO header shows old lineage (`Project-Id-Version: metacity`, old bug URL, old POT date); many `#, fuzzy` entries; several empty `msgstr`; heavy `#, c-format` usage with `%s/%d/%ld/%g`; many obsolete `#~` entries indicate churn and removals.
- **Dependencies:** GNU gettext PO toolchain; string producers across Metacity/Mutter C sources (`core`, `ui`, `x11`, theme parser), schema/keybinding XML inputs, and desktop metadata.
- **Integration role:** Supplies runtime translated UI text, CLI/help text, warnings/errors, keybinding labels, and schema descriptions when locale is `ig`.
- **Risks:** Translation is clearly stale versus modern Mutter; fuzzy/untranslated entries may fall back to English; placeholder mismatch risk in old translations; terminology inconsistency likely due long-lived migrated strings.
- **Study notes:** Treat as historical/low-maintenance locale file; validate format-string correctness and fuzzy coverage first before semantic polish.

## `sources/desktop/mutter/po/is.po`
- **Purpose:** Icelandic localization for modern Mutter (GNOME), covering navigation/window/system shortcut labels, GSettings schema docs, Wayland/Xwayland policy text, monitor/compositor runtime messages.
- **Important symbols/config:** Updated metadata (`POT-Creation-Date: 2022-09-02`), `Plural-Forms: nplurals=2`; includes long schema descriptions for experimental features and Xwayland grab rules; includes `msgctxt` monitor-name formatting strings.
- **Dependencies:** Gettext PO pipeline; source strings from `data/*.xml`, `data/*.gschema.xml.in`, and C modules in `src/backends`, `src/core`, `src/x11`, `src/wayland`.
- **Integration role:** Localizes Settings-visible descriptions and runtime compositor/WM messages in Icelandic sessions, including security-sensitive Wayland/Xwayland option explanations.
- **Risks:** Some `msgstr` are empty in schema/help entries; untranslated policy text can degrade admin usability; long technical strings are error-prone for placeholder/quote fidelity.
- **Study notes:** Prioritize completion of empty schema translations and verify consistency of technical terms around Wayland, grabs, and monitor/workspace semantics.

## `sources/desktop/mutter/po/it.po`
- **Purpose:** Italian localization for current Mutter, with broad coverage across shortcuts, schemas, Wayland/Xwayland controls, runtime monitor/compositor/core messages.
- **Important symbols/config:** Recent metadata (`POT-Creation-Date: 2024-03-02`); includes newer keys not seen in older locales (profiling, D-Bus debug control, input capture cancel, byteswapped X11 clients); strong completion level with detailed translations.
- **Dependencies:** Same gettext + Mutter data/code sources (`data/*.xml`, `*.gschema.xml.in`, core/backends/x11/wayland C files).
- **Integration role:** Likely a high-quality reference locale for current string set; good candidate baseline when comparing untranslated/fuzzy locales.
- **Risks:** Large technical paragraphs still carry maintenance risk when upstream changes keywords/options; minor typo risk in long explanatory strings; must keep sync with evolving schema options.
- **Study notes:** Use as a “modern completeness” comparator against older locale files (e.g., `ig.po`) to identify missing keys and drift.

