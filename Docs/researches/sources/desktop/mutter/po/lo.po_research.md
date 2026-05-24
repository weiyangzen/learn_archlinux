# Research: sources/desktop/mutter/po/lo.po

Source group: `group-011599-e48fdacf7851`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/ku.po`

- **Purpose:** Legacy Kurdish (`ku`) gettext catalog for Metacity-era Mutter strings (window management UI, errors, theme parser, keybindings, schemas).
- **Important symbols/config:** PO header is old (2007, KBabel/Rosetta metadata); many `#, fuzzy` entries; many empty `msgstr ""`; extensive `c-format` strings with `%s/%d` and positional formats (`%1$s`).
- **Dependencies:** GNU gettext toolchain; string sources referenced from legacy `../src/...` C files and schema headers (`metacity.schemas.in.h`).
- **Integration role:** Provides localized runtime text for menus/dialogs/logging and configuration descriptions when Kurdish locale is active; untranslated entries fall back to source English.
- **Risks:** High staleness and partial coverage; fuzzy/untranslated text; format-placeholder mismatch risk in translated `c-format` entries; mixed-quality terminology can cause inconsistent UX.
- **Study notes:** Run `msgfmt --check --check-format`; inventory empty/fuzzy entries; diff against current Mutter POT to identify dead vs. still-used strings before investing in updates.

## `sources/desktop/mutter/po/la.po`

- **Purpose:** Latin (`la`) translation catalog from Metacity transition period (2008), covering core/ui strings, keybindings, schemas, and theme parser messages.
- **Important symbols/config:** Very sparse translation coverage (many empty `msgstr`); includes `c-format` entries and translator guidance comments; contains a suspicious translation (`"CAESAR ADSUM IAM FORTE"`) for a keybinding description.
- **Dependencies:** Gettext; old Metacity source layout (`src/core`, `src/ui`, `*.schemas.in.in.h`), GConf-era settings text.
- **Integration role:** Locale pack for Latin users; practically behaves as mostly-English fallback due to missing translations.
- **Risks:** Quality-control issues (placeholder integrity + anomalous translation content); outdated terminology relative to modern Mutter; potential translator trust issues if shipped as-is.
- **Study notes:** Treat as low-completeness locale; prioritize linting (`msgfmt`), remove/repair anomalous translations, and decide whether to keep as partial locale or mark as needing active maintainership.

## `sources/desktop/mutter/po/lo.po`

- **Purpose:** Modern Lao (`lo`) translation for Mutter (2025), covering navigation/system/window shortcuts, GSettings schema docs, Wayland/Xwayland security options, and MDK UI.
- **Important symbols/config:** Header targets Mutter main and GNOME GitLab bugs URL; contains long schema descriptions with feature keywords (`scale-monitor-framebuffer`, `kms-modifiers`, etc.); includes template token `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`; `msgctxt` used for monitor naming formats.
- **Dependencies:** Gettext + GNOME data/xml schema sources (`data/*.xml`, `org.gnome.mutter*.gschema.xml.in`) and runtime code strings (`src/...`, `mdk/...`).
- **Integration role:** User-facing Lao localization across compositor controls, workspace/window actions, diagnostics, and development-kit UI.
- **Risks:** Long technical strings increase risk of punctuation/placeholder breakage; metadata still has `Last-Translator: FULL NAME`; schema keyword mistranslation could mislead advanced configuration.
- **Study notes:** Verify placeholder/token fidelity and quote style; run format checks; review terminology consistency for Wayland/Xwayland/security wording with Lao GNOME glossary.

## `sources/desktop/mutter/po/lt.po`

- **Purpose:** Current Lithuanian (`lt`) Mutter localization (2026) with broad coverage of modern Wayland/X11, schemas, monitor/workspace actions, and MDK UI.
- **Important symbols/config:** Well-maintained header (plural rule for Lithuanian, Poedit metadata); many active translations plus large `#~` obsolete block preserving historical strings; includes modern keys like Xwayland scaling factor.
- **Dependencies:** Gettext; GNOME Mutter schema/data files and runtime source messages across backends/core/wayland/x11/mdk.
- **Integration role:** Primary high-quality locale for Lithuanian users, including command-line options, accessibility/system feedback, and settings documentation.
- **Risks:** Obsolete-entry bulk can hinder review readability; occasional wording/typo quality issues may remain; divergence between active and obsolete phrasing can confuse contributors.
- **Study notes:** Keep automated PO QA in CI (`msgfmt --check`), periodically prune or audit obsolete entries, and focus review on high-impact schema/help strings and format-specifier correctness.

