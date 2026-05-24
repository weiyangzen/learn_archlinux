# Research: sources/input/fcitx5/po/ru.po

Source group: `group-022555-a17928225112`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/po/ko.po`

- **Purpose:** Korean gettext catalog for `fcitx5`, localizing UI/config/diagnostic strings across core, frontends, modules, desktop entries, and helper scripts.
- **Important symbols/configuration:** Standard PO header fields (`Project-Id-Version`, `POT-Creation-Date`, `Language: ko`, `Plural-Forms: nplurals=1; plural=0;`). Uses `msgctxt` (notably key names), and format flags like `c++-format`, `sh-format`, `sh-printf-format`.
- **Dependencies:** Depends on gettext PO→MO tooling and exact source msgids from many components (`src/lib/fcitx`, `src/ui/classic`, `src/modules/*`, `data/*.desktop.in.in`, `data/fcitx5-diagnose.sh`).
- **Integration role:** Runtime localization layer for Korean users; strings here are consumed by config UIs, tray/menu text, notifications, Wayland/X11 diagnostics, and CLI/script output.
- **Risks:** Several entries are still untranslated (`msgstr ""`, e.g. “Candidates per page”, “Activate input method by default”, parts of XKB/Wayland guidance), causing mixed-language UX. Placeholder-bearing strings (`{0}`, `${1}`, `%`-style) are high-risk if edited incorrectly. Some translated text appears stylistically inconsistent (loanwords/terminology variance).
- **Study notes:** High-churn domains are Wayland diagnostics and configuration help text; these should be reviewed first during sync with new POT. Verify all format placeholders and shell variables survive unchanged. Confirm PO metadata consistency (revision timestamp vs translator update history).

## `sources/input/fcitx5/po/ru.po`

- **Purpose:** Russian gettext catalog for `fcitx5`, covering the same broad surface: IM engine UI, classic/kimpanel UI, module config, diagnostics, and launcher/desktop metadata.
- **Important symbols/configuration:** Header sets Russian plural logic (`nplurals=4; plural=...`), which is critical for correct grammar in pluralized entries. Also uses `msgctxt`, `c++-format`, `sh-format`, and shell placeholder patterns.
- **Dependencies:** Same gettext pipeline and msgid stability as upstream sources; strong coupling to fcitx module names, diagnostic script messages, and desktop metadata templates.
- **Integration role:** Primary RU localization source used at runtime for user-facing text in input switching, candidate UI, Wayland setup warnings, addon checks, and troubleshooting output.
- **Risks:** Some strings remain effectively English or mixed (e.g., directional labels like “Top Left”, several key names/terms), which may be intentional but reduces localization completeness. Terminology consistency is uneven (“метод ввода”, “интерфейс”, transliterated technical words). Placeholder integrity remains critical (`{0}`, `${1}`, `%` patterns).
- **Study notes:** Because this file is large and cross-module, prioritize QA by category: key names, diagnostics, and Wayland recommendations. Validate that translated shell-script lines preserve variable tokens exactly. Recheck potentially awkward machine-like phrases before release QA.

