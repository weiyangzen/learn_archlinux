# Research: sources/desktop/gnome-shell/po/el.po

Source group: `group-010258-fc46391cbe20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/el.po`

- **Purpose**
  - Greek (`el`) gettext catalog for GNOME Shell UI/CLI strings.
  - Localizes core shell UX, GSettings schema descriptions, login/session dialogs, quick settings, network/auth prompts, screenshot/screencast UI, accessibility, extensions app/tooling, and related subprojects (`extensions-app`, `extensions-tool`, `gvc`).

- **Important symbols/configuration**
  - Header metadata defines catalog behavior and provenance:
    - `Language: el`, `Plural-Forms: nplurals=2; plural=(n != 1);`
    - `POT-Creation-Date`, `PO-Revision-Date`, translator/team fields.
    - `X-DamnedLies-Scope: partial` indicates incomplete coverage scope.
  - Uses standard gettext constructs:
    - `msgid`/`msgstr` pairs for singular strings.
    - `msgid_plural` + `msgstr[0..]` for plural handling.
    - `msgctxt` for disambiguation (e.g., search-result/title/button contexts).
    - Format flags like `#, javascript-format`, `#, c-format`, `#, no-c-format`.
  - Contains many source references (`#:`) mapping strings to XML schemas, JS UI modules, C sources, and subproject files.

- **Dependencies**
  - Runtime localization pipeline: gettext/libintl + GNOME Shell i18n loading.
  - Strong coupling to upstream msgids in:
    - `data/org.gnome.shell.gschema.xml.in` (settings descriptions),
    - `js/ui/*`, `js/gdm/*`, `js/misc/*`,
    - `src/*.c`,
    - `subprojects/extensions-*`, `subprojects/gvc/*`.
  - Placeholder correctness depends on source format specifiers (`%s`, `%d`, `%H:%M`, etc.).

- **Integration role**
  - Serves as the Greek translation source consumed during build/install of locale catalogs (compiled `.mo`).
  - Impacts both desktop-visible UX and command-line output from extension tooling.
  - Central for consistency across shell core and bundled subcomponents.

- **Risks**
  - **Format-string mismatch risk**: any altered/omitted `%` token can break runtime formatting.
  - **Terminology/UI consistency drift** across modules (e.g., capitalization/style varies in Greek strings).
  - **Staleness risk**: large obsolete block (`#~`) and partial scope imply ongoing churn vs upstream template.
  - **Quality nits visible in snippet**: occasional typos/grammar artifacts (e.g., “οθονό”, awkward phrasing) may reduce polish.

- **Study notes**
  - Prioritize QA on entries with format flags and plurals first.
  - Cross-check high-impact flows: login/auth, power/session actions, network prompts, screenshot/recording notifications.
  - Review `#~` obsolete entries as historical context only; ensure active strings are current with latest POT.
  - For maintenance, track msgid changes in referenced source files and revalidate Greek terminology consistency after merges.

